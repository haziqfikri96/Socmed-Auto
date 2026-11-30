"""Scores the rendered film against the reference's measured timing grid (beat-for-beat structural match).
usage: python score_match.py <review.mp4> <qa_dir_with_report.json>
"""
import json, statistics, subprocess, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
mp4, qa = sys.argv[1], Path(sys.argv[2])
refc = json.loads((HERE / "reference/picture.json").read_text())
refw = json.loads((HERE / "reference/words.json").read_text())
refs = json.loads((HERE / "reference/sound.json").read_text())
L = json.loads((HERE / "assets/lines.json").read_text())
# our cuts: same detector as for the reference (histogram + mean diff), full frame
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", mp4, "-vf", "scale=260:-1,format=gray", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
W = 260; H = int(1920 * 260 / 1080); fr = np.frombuffer(raw, np.uint8); n = fr.size // (W * H); fr = fr[: n * W * H].reshape(n, H, W).astype(np.float32)
d = np.abs(np.diff(fr, axis=0)).mean((1, 2)); hist = np.array([np.histogram(f, bins=32, range=(0, 256))[0] / f.size for f in fr]); hd = np.abs(np.diff(hist, axis=0)).sum(1)
ours = []; med = np.median(d)
for i in range(n - 1):
    if hd[i] > 0.5 and d[i] > max(18, 4 * med):
        c = (i + 1) / 30
        if not ours or c - ours[-1] > 0.05: ours.append(round(c, 3))
ref = refc["cuts"]
err = [min(abs(c - o) for o in ours) * 30 for c in ref] if ours else [999]
hit = sum(e <= 1.0 for e in err)
starts = [abs(l["s"] - r["s"]) for l, r in zip(L, refw)]
print(f"cuts: reference {len(ref)}, ours {len(ours)}; matched within 1 frame {hit}/{len(ref)}; median error {statistics.median(err):.2f} f, max {max(err):.2f} f")
print(f"line starts: median {statistics.median(starts):.3f} s, max {max(starts):.3f} s")
print(f"motion: ours {float(d.mean()):.2f} (full frame) vs reference {refc['motion_mean']:.2f} (screen region)")
miss = [round(c, 2) for c, e in zip(ref, err) if e > 1.0]
print("reference cuts we miss by > 1 frame:", miss)
json.dump({"ours": ours, "err_frames": err, "matched": hit, "line_start_err": starts}, open(qa / "match.json", "w"))
