"""Voice the manifest's captions and generate its sound-effect stems with ElevenLabs, one take each.

Existing takes are never regenerated: lines are cached by voice+text in stems/takes/, effects by file name.
Every paid call is logged with its exact cost in stems/credits.json, and the run stops before passing --max-credits.
Afterwards the per-beat dialogue stems are rebuilt and the manifest's caption times are set from the real word timings.

usage: python3 scripts/make_stems.py --dry-run | --voice | --sfx | --all  [--max-credits 1600]
"""
import argparse, hashlib, json, re, subprocess, sys, tempfile
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parent.parent
STEMS, TAKES = HERE / "stems", HERE / "stems/takes"
MAN, LEDGER = HERE / "manifest.json", STEMS / "credits.json"
API, KEY, SR = "https://api.elevenlabs.io/v1", "xi-api-key: proxy-injected", 48000
MAX_TEMPO = 1.3
ap = argparse.ArgumentParser()
for f in ("--dry-run", "--voice", "--sfx", "--all"): ap.add_argument(f, action="store_true")
ap.add_argument("--max-credits", type=int, default=1600)
A = ap.parse_args()
M = json.loads(MAN.read_text(encoding="utf-8"))
ledger = json.loads(LEDGER.read_text()) if LEDGER.exists() else []
cast = {c["id"]: c["voice"] for c in M["cast"]}
spent = 0


def ff(*args): return subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-nostdin", "-y", *map(str, args)], capture_output=True, text=True, check=True).stderr
def read(p):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(b, "<f4").reshape(-1, 2).astype(np.float64)
def write(p, a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-", "-c:a", "pcm_s16le", str(p)], input=a.astype("<f4").tobytes(), check=True)


def book(kind, name, cost, estimate):
    global spent
    spent += cost if cost is not None else estimate
    ledger.append({"kind": kind, "file": name, "credits": cost, "estimate": estimate})
    LEDGER.write_text(json.dumps(ledger, indent=1) + "\n")
    print(f"  {kind} {name}: {cost if cost is not None else 'cost unknown'} credits")


def guard(estimate):
    if spent + estimate > A.max_credits: sys.exit(f"stopped: next call needs about {estimate}, {spent} of {A.max_credits} used in this run")


def spoken(c): return f"{c['voiceTag']} {c['text']}" if c.get("voiceTag") else c["text"]
def take(c):
    v = cast[c["speaker"]]
    return TAKES / (c["id"] + "_" + hashlib.sha1(f"{v['id']}|{v['speed']}|{spoken(c)}".encode()).hexdigest()[:10] + ".wav")


lines = [c for c in M["captions"] if c["speaker"]]
todo_v = [c for c in lines if not take(c).exists()]
todo_s = [(f, p) for f, p in M["stemPrompts"].items() if not (HERE / f).exists()]
print(f"to generate: {len(todo_v)} lines, {sum(len(spoken(c)) for c in todo_v)} characters; {len(todo_s)} effects, {sum(p['seconds'] for _, p in todo_s):.1f} s")
if A.dry_run or not (A.voice or A.sfx or A.all): sys.exit()

if A.voice or A.all:
    TAKES.mkdir(parents=True, exist_ok=True)
    for c in todo_v:
        guard(len(spoken(c)))
        wav, v = take(c), cast[c["speaker"]]
        with tempfile.NamedTemporaryFile("w", suffix=".txt") as t:
            t.write(spoken(c)); t.flush()
            r = subprocess.run([sys.executable, str(ROOT / "tools/make_voiceover_timed.py"), t.name, str(wav), str(wav.with_suffix(".json")), v["id"], str(v["speed"])], capture_output=True, text=True)
        if r.returncode: sys.exit(f"{c['id']}: {r.stdout}{r.stderr}")
        m = re.search(r"credits (\d+)", r.stdout)
        book("voice", wav.name, int(m[1]) if m else None, len(spoken(c)))

if A.sfx or A.all:
    for f, p in todo_s:       # parameters follow .claude/skills/sfx-foley
        est = round(p["seconds"] * 40); guard(est)
        with tempfile.TemporaryDirectory() as d:
            mp3, hdr = Path(d) / "a.mp3", Path(d) / "h.txt"
            body = json.dumps({"text": p["prompt"], "duration_seconds": p["seconds"], "prompt_influence": 0.7, "model_id": "eleven_text_to_sound_v3"})
            code = subprocess.run(["curl", "-sS", "-m", "180", "-X", "POST", f"{API}/sound-generation", "-H", KEY, "-H", "Content-Type: application/json",
                                   "-d", body, "-D", str(hdr), "-o", str(mp3), "-w", "%{http_code}"], capture_output=True, text=True).stdout.strip()
            if code != "200": sys.exit(f"{f}: HTTP {code} {mp3.read_bytes()[:300] if mp3.exists() else ''}")
            m = re.search(r"(?im)^character-cost:\s*(\d+)", hdr.read_text())
            book("sfx", f, int(m[1]) if m else None, est)
            trim = "" if p.get("loop") else "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0,"
            log = ff("-i", mp3, "-af", f"{trim}loudnorm=I=-16:TP=-1:LRA=7:print_format=json", "-f", "null", "-")
            j = json.loads(log[log.rindex("{"):log.rindex("}") + 1])
            ff("-i", mp3, "-af", f"{trim}loudnorm=I=-16:TP=-1:LRA=7:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:"
               f"measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true", "-ar", SR, "-ac", "2", Path(d) / "a.wav")
            a = read(Path(d) / "a.wav")
        if p.get("loop"):     # crossfade the short take up to the beat's length
            sc = next(s for s in M["scenes"] if any(x["file"] == f for x in s["stems"]))
            n, xf = round(sc["duration"] * SR), SR // 2
            out, pos = np.zeros((n + len(a), 2)), 0
            r = np.sin(np.linspace(0, np.pi / 2, xf))[:, None]
            while pos < n:
                s = a.copy(); s[-xf:] *= r[::-1]
                if pos: s[:xf] *= r
                out[pos:pos + len(s)] += s; pos += len(s) - xf
            a = out[:n]
        k = min(len(a), SR // 100); a[-k:] *= np.linspace(1, 0, k)[:, None]
        write(HERE / f, a)

# ---- dialogue stems and caption times from the takes
if all(take(c).exists() for c in lines):
    M["vo"] = []
    for sc in M["scenes"]:
        mine = [c for c in lines if c["scene"] == sc["id"]]
        buf = np.zeros((round(sc["duration"] * SR), 2))
        for c in mine:
            slot = c.setdefault("slot", [c["from"], c["to"]])       # the planned window; the voice is fitted into it
            a, w = read(take(c)), json.loads(take(c).with_suffix(".json").read_text())
            env = np.convolve(np.abs(a.mean(1)), np.ones(960) / 960, "same"); on = np.where(env > env.max() * 0.06)[0]
            v0, v1 = max(0, on[0] / SR - 0.02), min(len(a) / SR, on[-1] / SR + 0.06)
            tempo = round(min(MAX_TEMPO, max(1.0, (v1 - v0) / (slot[1] - slot[0]))), 3)
            with tempfile.TemporaryDirectory() as d:
                ff("-i", take(c), "-af", f"atrim=start={v0:.3f}:end={v1:.3f},asetpts=N/SR/TB,atempo={tempo},afade=t=in:d=0.005,areverse,afade=t=in:d=0.02,areverse", "-ar", SR, Path(d) / "f.wav")
                b = read(Path(d) / "f.wav")
            b *= 0.7 / max(1e-6, np.abs(b).max())
            i = round((slot[0] - sc["start"]) * SR); end = slot[0] + len(b) / SR
            if i + len(b) > len(buf): sys.exit(f"{c['id']} runs past the end of {sc['id']}")
            buf[i:i + len(b)] += b
            c["from"], c["to"] = slot[0], round(max(slot[1] if end <= slot[1] else end, slot[0] + 1.0), 2)
            print(f"  {c['id']} {c['speaker']:10} slot {slot[0]}-{slot[1]}  voice ends {end:.2f}  tempo {tempo}{'  OVER' if end > slot[1] + 0.01 else ''}")
            M["vo"].append({"id": c["id"], "text": c["text"], "from": slot[0], "to": round(end, 3),
                            "words": [{"w": x["w"], "t": round(slot[0] + max(0, x["s"] - v0) / tempo, 3)} for x in w]})
        write(STEMS / f"{sc['id']}_dialogue.wav", buf)
    M["meta"]["vo"]["status"] = "RENDERED"
    s = json.dumps(M, ensure_ascii=False, indent=1)
    s = re.sub(r"\[\s+(-?[\d.]+(?:,\s+-?[\d.]+)*)\s+\]", lambda m: "[" + re.sub(r"\s+", " ", m[1]) + "]", s)
    MAN.write_text(s + "\n", encoding="utf-8")
    who = {c["id"]: c["speaker"] for c in lines}      # the drawn scenes read the same word timings for lip movement
    vo = [{"who": who[v["id"]], "from": v["from"], "to": v["to"], "w": [w["t"] for w in v["words"]]} for v in M["vo"]]
    (ROOT / "crossover-scenes/vo.js").write_text("// real word timings, written by projects/crossover-parody-01/scripts/make_stems.py\nconst VO = " + json.dumps(vo) + ";\n")
print(f"credits this run: {spent}; ledger total: {sum(x['credits'] or 0 for x in ledger)}")
