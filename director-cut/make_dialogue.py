"""Voice every line of script.json with ElevenLabs (Will, eleven_v4, word timings) and place each one on the
reference's measured slot: line i starts at reference segment i's start and is time-fitted (pitch-preserving
atempo, clamped 0.85-1.30) to that segment's length. Writes assets/dialogue.wav, assets/lines.json and lines.js.
Takes are cached by speaker+text (only changed lines are voiced); fitted copies are cached by tempo.

usage: python make_dialogue.py
"""
import hashlib, json, re, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools/make_voiceover_timed.py"
VOICE = {"will": ("bIHbv24MWmeRgasZH58o", 1.2)}
DUR = 120.0                       # the reference's last cut is at 119.83 s (its TikTok end card is not part of the film)
TMIN, TMAX = 0.85, 1.30
lines = json.loads((HERE / "script.json").read_text())
REF = json.loads((HERE / "reference/words.json").read_text())
assert len(lines) == len(REF)
SR, out, prev_end = 48000, [], -1.0
mix = np.zeros((int(DUR * SR), 2))
for i, (entry, ref) in enumerate(zip(lines, REF)):
    who, text = entry[0], entry[1]
    key = hashlib.sha1(f"{who}|{text}".encode()).hexdigest()[:12]
    wav, words = HERE / f"assets/lines/{key}.wav", HERE / f"assets/lines/{key}.json"
    if not wav.exists():
        (HERE / "assets/lines/tmp.txt").write_text(text)
        subprocess.run([sys.executable, str(TOOL), str(HERE / "assets/lines/tmp.txt"), str(wav), str(words), VOICE[who][0], str(VOICE[who][1])], check=True)
    a, sr = sf.read(wav, always_2d=True); assert sr == SR
    w = json.loads(words.read_text())
    env = np.convolve(np.abs(a.mean(1)), np.ones(960) / 960, "same")
    on = np.where(env > env.max() * 0.10)[0]; v0 = on[0] / SR
    v1 = max(on[-1] / SR + 0.04, w[-1]["e"] + 0.02)                    # keep breathy last words (e.g. "whoosh") the envelope gate misses
    natural, slot = v1 - v0, ref["e"] - ref["s"]
    tempo = float(np.clip(natural / max(0.2, slot), TMIN, TMAX))
    nxt = REF[i + 1]["s"] if i + 1 < len(REF) else DUR
    room = nxt - 0.06 - ref["s"]                                  # never run into the next slot: speed up to 1.5 only when needed
    tempo = round(min(max(tempo, natural / room), 1.5), 3)
    fit = wav.with_name(wav.stem + f"_fit{tempo}.wav")
    if not fit.exists():
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wav), "-af", f"atrim=start={v0:.3f}:end={v1:.3f},asetpts=N/SR/TB,atempo={tempo}", "-ar", str(SR), str(fit)], check=True)
    b, _ = sf.read(fit, always_2d=True)
    if b.shape[1] == 1: b = np.repeat(b, 2, axis=1)
    t0 = round(max(ref["s"], prev_end + 0.05), 3)   # only shifts when a fitted line still overruns its slot
    i0 = int(t0 * SR); j = min(len(mix), i0 + len(b)); mix[i0:j] += b[: j - i0, :2]
    ws = [{"w": x["w"], "s": round(t0 + (x["s"] - v0) / tempo, 3), "e": round(t0 + (x["e"] - v0) / tempo, 3)} for x in w]
    ws[0]["s"] = max(ws[0]["s"], round(t0, 3)); ws[-1]["e"] = min(ws[-1]["e"], round(t0 + len(b) / SR, 3))
    out.append({"who": who, "text": re.sub(r"\[[^\]]*\]\s*", "", text).strip(), "s": round(t0, 3), "e": ws[-1]["e"], "tempo": tempo,
                "slot": [ref["s"], ref["e"]], "words": ws})
    prev_end = out[-1]["e"]
sf.write(HERE / "assets/dialogue.wav", mix, SR, subtype="PCM_16")
(HERE / "assets/lines.json").write_text(json.dumps(out))
(HERE / "lines.js").write_text("window.LINES = " + json.dumps(out) + ";\nwindow.DUR = " + str(DUR) + ";\n")
late = [(i, round(l["e"] - l["slot"][1], 2)) for i, l in enumerate(out) if abs(l["e"] - l["slot"][1]) > 0.15]
print(f"{len(out)} lines, {DUR}s; tempo range {min(l['tempo'] for l in out)}-{max(l['tempo'] for l in out)}")
starts = [(i, round(l["s"] - l["slot"][0], 2)) for i, l in enumerate(out) if l["s"] - l["slot"][0] > 0.005]
print("line starts moved off their slot:", starts, "| slot-end misses > 0.15 s:", late)
