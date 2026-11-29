"""Direction for the chewing-gum behind-the-scenes short (18 s). The 3D comes from the gum-myth project's scene, driven
by a source-time map (BTS time -> gum scene time); HUD overlays sit on the full-screen 3D. Writes direction.js
(window.D), direction.json (make_audio.py) and bars.js (voice envelope for the timeline HUD).

usage: python build_direction.py   (after make_dialogue.py)
"""
import json
from pathlib import Path
import numpy as np, soundfile as sf

HERE = Path(__file__).resolve().parent
L = json.loads((HERE / "assets/lines.json").read_text())
DUR = float((HERE / "lines.js").read_text().split("window.DUR = ")[1].split(";")[0])
S = lambda i: L[i]["s"]
r = lambda x: round(x, 3)


def W(i, word):
    return next(w for w in L[i]["words"] if w["w"].lower().strip(".,?!:").startswith(word.lower()))["s"]


shots = [[0, "hook"], [r(S(1) - 0.03), "shader"], [r(S(2) - 0.03), "timeline"], [r(S(3) - 0.03), "render"]]
cues = {
    "splash": 0.39,                           # gum hits the acid (gum scene 0.95 s mapped through srcTime)
    "fizz": r(W(1, "dissolving")),            # sugar crystals start fizzing off
    "cta": 10.5,                              # early call to action (brief)
    "squeeze": 11.48,                         # a muscle wave shoves the gum (gum scene pulse 9.55 s through srcTime)
    "termOff": 15.5,                          # terminal pill snaps off
    "loop": r(DUR - 0.25),                    # 0.25 s whip back into frame 1 ...
    "cut": r(DUR - 0.125),                    # ... the cut sits in the middle of the smear
}
# [file, time, dB relative to the voice peak]; reuses existing clean v3 Foley (no new generations)
sfx = [["foley_sub_impact", 0.0, -6], ["gm_acid_splash", cues["splash"], -8],
       ["foley_whoosh", r(shots[1][0] + 0.1), -10], ["gm_fizz", cues["fizz"], -11],
       ["foley_ui_pop", r(W(2, "hyperframes")), -12], ["foley_ui_pop", cues["cta"], -11], ["gm_squeeze", cues["squeeze"], -10],
       ["ob_key_click", r(shots[3][0] + 0.05), -10], ["bts_air_whip", cues["cut"], -10]]
out = {"DUR": DUR, "shots": shots, "cues": cues, "sfx": sfx}
(HERE / "direction.json").write_text(json.dumps(out, indent=1))
(HERE / "direction.js").write_text("window.D = " + json.dumps(out) + ";\n")
# timeline panel: a 96-bar envelope of the real gum-myth narration
a, sr = sf.read(HERE.parent / "gum-myth/assets/dialogue.wav", always_2d=True)
env = np.abs(a.mean(1)); n = 96; step = len(env) // n
bars = [float(env[i * step:(i + 1) * step].max()) for i in range(n)]
(HERE / "bars.js").write_text("window.BARS = " + json.dumps([round(b / max(bars), 2) for b in bars]) + ";\n")
print("shots", shots); print("cues", cues)
