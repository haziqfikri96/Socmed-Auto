"""Free animatic for the Table Seven re-edit (no credits): the reference's shot grammar
(tight singles, intercuts inside a line, inserts, an exterior), built by re-framing the
10 existing Veo clips. Shots that would need new generations are placeholder cards.

Output: animatic.mp4 (gitignored). Run: python3 build_animatic.py
"""
import subprocess
import tempfile
from pathlib import Path

import numpy as np
import soundfile as sf

HERE = Path(__file__).parent
A = HERE / "assets"
SFX = HERE.parent / "sfx" / "elevenlabs"
FONT = "/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf"
SR, FPS = 48000, 30

# (kind, src clip or None, in, out, crop (x, y, w) in 720x1280 source px or None, label)
SHOTS = [
    ("new", None, 0, 2.0, None, "NEW  EXT wide: the café front in the rain, warm windows"),
    ("new", None, 0, 1.5, None, "NEW  insert: teacup and the brass 7 on the table"),
    ("clip", 1, 0.0, 1.3, None, "two-shot (existing clip 1)"),
    ("clip", 1, 1.3, 2.9, (310, 240, 360), "MCU Victor, re-framed from clip 1"),
    ("clip", 2, 0.0, 3.2, (60, 260, 540), "CU Walter, re-framed from clip 2"),
    ("clip", 3, 0.0, 3.8, (90, 60, 540), "MCU Victor + watch, re-framed from clip 3"),
    ("new", None, 0, 2.0, None, "NEW  CU Mia at the counter, watching, worried"),
    ("clip", 4, 0.6, 3.9, (260, 360, 432), "MS Mia serves the soup, re-framed from clip 4"),
    ("clip", 5, 0.3, 3.6, (60, 300, 540), "CU Walter, re-framed from clip 5"),
    ("clip", 6, 0.0, 2.2, (0, 300, 432), "MS Victor points, re-framed from clip 6"),
    ("clip", 6, 2.2, 3.4, (420, 420, 230), "OTS past Victor onto Mia, re-framed from clip 6"),
    ("clip", 7, 0.0, 3.8, None, "WIDE Walter leaves (existing clip 7)"),
    ("new", None, 0, 2.0, None, "NEW  EXT: Walter walks away in the rain"),
    ("new", None, 0, 1.2, None, "NEW  insert: the door bell jingles"),
    ("clip", 8, 0.0, 1.2, (465, 370, 180), "insert clock 2:00, re-framed from clip 8 (soft)"),
    ("clip", 8, 1.2, 3.3, (210, 380, 320), "MCU Victor, re-framed from clip 8"),
    ("clip", 9, 0.0, 3.7, (150, 200, 540), "MCU Walter + notebook, re-framed from clip 9"),
    ("clip", 10, 0.0, 3.45, None, "CU Victor shock (existing clip 10)"),
]


def ff(*a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)


def esc(s):
    return s.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\u2019")


def wrap(text, width=40):
    lines, cur = [], ""
    for w in text.split():
        if len(cur) + len(w) + 1 > width:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    return lines + [cur]


def label(n, text):
    return (f",drawbox=x=24:y=24:w=1032:h=76:color=black@0.55:t=fill,"
            f"drawtext=fontfile={FONT % 'Bold'}:text='{n:02d}  {esc(text)}':x=44:y=46:fontsize=32:fontcolor=white")


def segment(n, kind, src, a, b, crop, text, out):
    if kind == "clip":
        vf = f"fps={FPS},trim=start_frame={round(a*FPS)}:end_frame={round(b*FPS)},setpts=PTS-STARTPTS"
        if crop:
            x, y, w = crop
            vf += f",crop={w}:{round(w*16/9)}:{x}:{y}"
        vf += ",scale=1080:1920:flags=lanczos,setsar=1" + label(n, text)
        ff("-i", str(A / "clips" / f"raw{src:02d}.mp4"), "-vf", vf, "-an", "-c:v", "libx264", "-crf", "20",
           "-pix_fmt", "yuv420p", str(out))
    else:
        title, rest = text.split("  ", 1)
        vf = ("scale=1080:1920,boxblur=24:2,eq=brightness=-0.18,setsar=1"
              f",drawbox=x=90:y=820:w=900:h=280:color=0x1a1612@0.82:t=fill"
              f",drawtext=fontfile={FONT % 'Bold'}:text='{title}':x=130:y=860:fontsize=40:fontcolor=0xE8C27A"
              + "".join(f",drawtext=fontfile={FONT % 'Regular'}:text='{esc(ln)}':x=130:y={930 + 55 * k}:fontsize=38:fontcolor=white"
                        for k, ln in enumerate(wrap(rest)))
              + label(n, "placeholder, needs a new generation"))
        ff("-loop", "1", "-t", str(b - a), "-i", str(A / "frames" / "cafe.jpg"), "-vf", vf, "-r", str(FPS),
           "-an", "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", str(out))


def load(path):
    with tempfile.TemporaryDirectory() as d:
        t = Path(d) / "x.wav"
        ff("-i", str(path), "-ac", "1", "-ar", str(SR), str(t))
        return sf.read(t, dtype="float32")[0]


def main():
    tmp = Path(tempfile.mkdtemp())
    starts, t = [], 0.0
    for i, (kind, src, a, b, crop, text) in enumerate(SHOTS, 1):
        a, b = round(a * FPS) / FPS, round(b * FPS) / FPS
        starts.append(t)
        segment(i, kind, src, a, b, crop, text, tmp / f"s{i:02d}.mp4")
        t += b - a
    dur = t
    (tmp / "list.txt").write_text("".join(f"file 's{i:02d}.mp4'\n" for i in range(1, len(SHOTS) + 1)))
    ff("-f", "concat", "-safe", "0", "-i", str(tmp / "list.txt"), "-c", "copy", str(tmp / "pic.mp4"))

    n = int(dur * SR) + SR
    mix = np.zeros(n, np.float32)
    voices = {}
    for i, (kind, src, a, b, crop, text) in enumerate(SHOTS):
        if kind != "clip":
            continue
        v = voices.setdefault(src, load(A / "audio" / "sts" / f"v{src:02d}.mp3"))
        x = v[int(a * SR):int(b * SR)].copy()
        s = int(starts[i] * SR)
        mix[s:s + len(x)] += x
    rain = load(SFX / "ts_cafe_rain2.wav")
    bed = np.tile(rain, int(n / len(rain)) + 2)[:n] * 10 ** (-20 / 20)
    for k in (0, 12):                                   # exteriors: rain louder
        s, e = int(starts[k] * SR), int((starts[k] + SHOTS[k][3]) * SR)
        bed[s:e] *= 10 ** (8 / 20)
    bell = load(SFX / "ts_door_bell.wav") * 10 ** (-8 / 20)
    for at in (starts[11] + 2.35, starts[13] + 0.05):
        s = int(at * SR)
        bed[s:s + len(bell)] += bell
    out = (mix + bed)[: int(dur * SR)]
    sf.write(tmp / "mix.wav", np.stack([out, out], 1), SR)
    ff("-i", str(tmp / "pic.mp4"), "-i", str(tmp / "mix.wav"), "-af", "loudnorm=I=-14:TP=-1.5",
       "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", str(HERE / "animatic.mp4"))
    print(f"animatic.mp4  {dur:.2f} s  {len(SHOTS)} shots "
          f"({sum(s[0] == 'new' for s in SHOTS)} placeholders)")


if __name__ == "__main__":
    main()
