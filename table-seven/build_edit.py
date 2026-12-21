"""Build the Table Seven edit from the 10 Veo clips (local, free).

Outputs:
  assets/clips/body.mp4  trimmed + concatenated picture, 1080x1920, 30 fps, silent
  assets/mix.wav         voices (speech-to-speech, one fixed voice per character) + rain bed + door bells, -14 LUFS
  words.js               one-word caption cues (from the STT word timings of the converted voices)
  timeline.json          video-director beat timeline

Run: python3 build_edit.py   (needs ffmpeg, numpy, soundfile)
"""
import json
import subprocess
from pathlib import Path

import numpy as np
import soundfile as sf

HERE = Path(__file__).parent
A = HERE / "assets"
SFX = HERE.parent / "sfx" / "elevenlabs"
SR = 48000

# shot: (in, out, speaker, line)
EDIT = [
    (0.00, 4.00, "Victor", "Sir. One tea... for three hours?"),
    (0.00, 4.00, "Walter", "It's very good tea."),
    (0.00, 4.00, "Victor", "A food critic comes at two. I need this table."),
    (0.30, 4.00, "Mia", "On me. It's freezing out there."),
    (0.20, 4.00, "Walter", "You'll get in trouble, dear."),
    (0.00, 3.40, "Victor", "Out. Now."),
    (0.00, 4.00, "Walter", "Thank you for the soup, Mia."),
    (0.00, 4.00, "Victor", "He's here. Everyone, smile."),
    (0.00, 4.00, "Walter", "Table seven, please. I'm the critic."),
    (0.00, 4.00, "Victor", "You're the... critic? What—"),
]
FPS = 30
# snap every trim to the 30 fps output grid so cuts land exactly on frames
EDIT = [(round(a * FPS) / FPS, round(b * FPS) / FPS, *rest) for a, b, *rest in EDIT]
XF = 0.6   # dissolve from shot 7 into shot 8 (time skip to 2:00); shot 8 starts XF earlier
starts, t = [], 0.0
for i, (a, b, *_) in enumerate(EDIT, 1):
    if i == 8:
        t -= XF
    starts.append(round(t, 3))
    t += b - a
DUR = round(t, 3)


def ff(*args):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *args], check=True)




def picture():
    parts = []
    for i, (a, b, *_) in enumerate(EDIT, 1):
        parts.append(f"[{i-1}:v]fps={FPS},trim=start_frame={round(a*FPS)}:end_frame={round(b*FPS)},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,setsar=1[v{i}]")
    d7 = EDIT[6][1] - EDIT[6][0]
    chain = (";".join(parts) + ";" + "".join(f"[v{i}]" for i in range(1, 8)) + "concat=n=7:v=1:a=0[pa];"
             + "".join(f"[v{i}]" for i in range(8, 11)) + "concat=n=3:v=1:a=0[pb];"
             + f"[pa][pb]xfade=transition=fade:duration={XF}:offset={round(starts[6] + d7 - XF, 3)}[out]")
    ins = []
    for i in range(1, 11):
        ins += ["-i", str(A / "clips" / f"raw{i:02d}.mp4")]
    ff(*ins, "-filter_complex", chain, "-map", "[out]", "-c:v", "libx264", "-crf", "18", "-preset", "slow",
       "-pix_fmt", "yuv420p", "-g", "15", "-an", "-movflags", "+faststart", str(A / "clips" / "body.mp4"))


def load(path):
    tmp = A / "audio" / "_tmp.wav"
    ff("-i", str(path), "-ac", "1", "-ar", str(SR), str(tmp))
    x, _ = sf.read(tmp, dtype="float32")
    tmp.unlink()
    return x


def db(x):
    return 10 ** (x / 20)


def mix():
    n = int(round(DUR * SR)) + SR  # padded; trimmed to DUR at the end
    voice = np.zeros(n, np.float32)
    for i, (a, b, *_) in enumerate(EDIT, 1):
        x = load(A / "audio" / "sts" / f"v{i:02d}.mp3")[int(a * SR):int(b * SR)]
        fade = int(0.01 * SR)
        x[:fade] *= np.linspace(0, 1, fade)
        x[-fade:] *= np.linspace(1, 0, fade)
        s = int(starts[i - 1] * SR)
        voice[s:s + len(x)] += x
    # rain bed: loop the 6 s take with 0.5 s crossfades, -20 dB under the voice
    rain1 = load(SFX / "ts_cafe_rain2.wav")
    xf = int(0.5 * SR)
    bed = rain1.copy()
    while len(bed) < n:
        ramp = np.linspace(0, 1, xf, dtype=np.float32)
        bed[-xf:] = bed[-xf:] * (1 - ramp) + rain1[:xf] * ramp
        bed = np.concatenate([bed, rain1[xf:]])
    bed = bed[:n] * db(-20)
    # louder rain while the door is open in shot 7
    s7, e7 = int((starts[6] + 2.3) * SR), int((starts[7]) * SR)
    env = np.ones(n, np.float32)
    env[s7:e7] = np.linspace(1, db(8), e7 - s7)
    bed *= env
    # door bells: Walter opens the door (shot 7), the door opens at 2:00 (start of shot 8)
    bell = load(SFX / "ts_door_bell.wav") * db(-8)
    for at in (starts[6] + 2.35, starts[7] + 0.02):
        s = int(at * SR)
        bed[s:s + len(bell)] += bell[: n - s]
    out = (voice + bed)[: int(round(DUR * SR))]
    out[-int(0.03 * SR):] *= np.linspace(1, 0, int(0.03 * SR))
    raw = A / "audio" / "_mix_raw.wav"
    sf.write(raw, np.stack([out, out], 1), SR)
    # two-pass loudnorm to -14 LUFS, true peak -1.5
    meas = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(raw), "-af",
                           "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                          capture_output=True, text=True).stderr
    j = json.loads(meas[meas.rindex("{"):meas.rindex("}") + 1])
    ff("-i", str(raw), "-af",
       f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:"
       f"measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",
       "-ar", str(SR), str(A / "mix.wav"))
    raw.unlink()


def captions():
    cues, beats = [], []
    for i, (a, b, who, line) in enumerate(EDIT, 1):
        words = [w for w in json.load(open(A / "audio" / "stt" / f"v{i:02d}.json"))["words"] if w["type"] == "word"]
        shown = line.replace("...", "").replace("—", "").split()
        for k, w in enumerate(words):
            ws, we = max(w["start"], a), min(w["end"], b)
            if we <= a or ws >= b:
                continue
            text = shown[k] if k < len(shown) else w["text"]
            s = starts[i - 1] + ws - a
            nxt = words[k + 1]["start"] if k + 1 < len(words) else b
            e = starts[i - 1] + min(max(we, min(nxt, we + 0.35)), b) - a
            cues.append({"t": round(s, 3), "e": round(e, 3), "w": text, "who": who})
        beats.append({"id": f"shot{i:02d}", "start": starts[i - 1], "end": round(starts[i - 1] + b - a, 3),
                      "kind": "dialogue", "speaker": who, "line": line,
                      "reads": "hook: rude manager vs calm old man" if i == 1 else ""})
    (HERE / "words.js").write_text("window.WORDS = " + json.dumps(cues) + ";\nwindow.STARTS = " + json.dumps(starts)
                                   + ";\nwindow.DUR = " + json.dumps(DUR) + ";\n")
    return cues, beats


if __name__ == "__main__":
    import sys
    if "--timeline-only" not in sys.argv:
        picture()
        mix()
    cues, beats = captions()
    vo, scenes, caps = [], [], []
    for i, (a, b, who, line) in enumerate(EDIT, 1):
        ws = [c for c in cues if starts[i - 1] <= c["t"] < starts[i - 1] + b - a]
        end = round(starts[i - 1] + b - a, 3)
        frm, to = (ws[0]["t"], ws[-1]["e"]) if ws else (starts[i - 1], end)
        vo.append({"id": f"L{i}", "speaker": who, "text": line, "from": frm, "to": to,
                   "words": [{"w": c["w"], "t": c["t"]} for c in ws]})
        caps.append({"from": frm, "to": to, "text": line, "src": f"vo:L{i}"})
        scenes.append({"id": f"shot{i:02d}", "start": starts[i - 1], "end": end, "beats": {},
                       "reads": [{"what": f"{who}: {line}", "from": frm, "to": to}],
                       "transitionOut": ({"type": "dissolve", "dur": XF, "why": "time skip: Walter leaves, the clock reaches 2:00"} if i == 7
                                         else {"type": "hard cut", "dur": 0, "why": "dialogue cut on the line, drama-short rhythm"})})
    tl = {"meta": {"w": 1080, "h": 1920, "fps": 30, "dur": DUR, "clock": "voice", "register": "dramatic",
                   "loop": False, "grid": "none",
                   "hookWaiver": "Drama short: the hook is the first spoken line (the manager's insult) over a two-shot from frame 1; one-word dialogue captions, no title text, matching the reference format.",
                   "vo": {"status": "RENDERED", "file": "assets/mix.wav", "rateWps": None}},
          "vo": vo, "scenes": scenes, "cuts": [s for k, s in enumerate(starts[1:], 2) if k != 8],
          "hero": {"t": starts[8] + 2.0, "what": "Walter: I'm the critic (the reveal)"},
          "silences": [], "captions": caps, "texts": [], "terms": [],
          "sfx": [{"t": round(starts[6] + 2.35, 3), "name": "ts_door_bell", "beat": "shot07"},
                  {"t": round(starts[7] + 0.02, 3), "name": "ts_door_bell", "beat": "shot08"}]}
    (HERE / "timeline.json").write_text(json.dumps(tl, indent=1) + "\n")
    print("duration", DUR, "starts", starts, "cues", len(cues))
