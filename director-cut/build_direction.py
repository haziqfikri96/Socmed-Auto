"""Direction for "Director's Cut" (beat-for-beat structural match of a measured reference, our own content).
Shots start on the reference's measured cuts (reference/picture.json); hits sit on its loudest onsets and planned
silences on its silences (reference/sound.json) where our voice is quiet. Writes direction.json (make_audio.py),
direction.js (window.D) and timeline.json (video-director format: cuts = the reference's cuts).

usage: python build_direction.py   (after make_dialogue.py)
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
L = json.loads((HERE / "assets/lines.json").read_text())
DUR = float((HERE / "lines.js").read_text().split("window.DUR = ")[1].split(";")[0])
REFC = json.loads((HERE / "reference/picture.json").read_text())["cuts"]
REFS = json.loads((HERE / "reference/sound.json").read_text())
r = lambda x: round(x, 3)
S = lambda i: L[i]["s"]


def W(i, word):
    return next(w for w in L[i]["words"] if w["w"].lower().strip(".,?!:'\"").startswith(word.lower()))["s"]


# ---- shot list: [start, type, params]; every reference cut starts a new shot ----
# flash = a 3-4 frame accent/white frame between shots (the reference's cut clusters)
T = {c: None for c in REFC}
plan = {
    0.1: ["flash", "white"], 0.3: ["gum", "punch"], 0.4: ["flash", "cyan"], 0.53: ["gum", "hold"],
    2.7: ["slam", "wonder"], 6.87: ["flash", "white"], 6.97: ["flash", "cyan"], 7.1: ["slam", "wrong"],
    7.87: ["flash", "white"], 7.97: ["stage", "alone"], 10.97: ["monitor", "terminal"],
    13.3: ["flash", "magenta"], 13.43: ["slop", "full"], 15.1: ["slam", "fix"], 16.1: ["stage", "quill"],
    17.2: ["stage", "cards"], 18.7: ["stage", "cardsClose"], 20.3: ["stage", "zap"], 24.53: ["flash", "white"],
    24.73: ["monitor", "recursion"], 28.4: ["stage", "orbit"], 32.13: ["flash", "cyan"], 32.37: ["flash", "white"],
    32.47: ["counter", "stars"], 35.57: ["slam", "guide"], 37.8: ["flash", "white"], 37.9: ["flash", "cyan"],
    38.0: ["title", "open"], 39.73: ["flash", "white"], 39.87: ["flash", "cyan"], 39.97: ["slam", "first"],
    40.67: ["flash", "white"], 40.9: ["stage", "dive"], 42.9: ["flash", "white"], 43.0: ["gum", "inside"],
    49.43: ["monitor", "repos"], 55.5: ["flash", "white"], 55.67: ["pages", "rules"], 58.57: ["flash", "cyan"],
    58.7: ["stage", "crew"], 76.97: ["slam", "specialists"], 80.5: ["flash", "white"], 80.67: ["stage", "dark"],
    82.43: ["notes", "board"], 85.33: ["flash", "white"], 85.43: ["notes", "draft"], 86.87: ["flash", "cyan"],
    86.97: ["notes", "check"], 87.87: ["flash", "white"], 87.97: ["notes", "redo"], 88.87: ["renders", "three"],
    96.27: ["flash", "cyan"], 96.4: ["stage", "frame"], 108.53: ["stage", "cta"], 119.83: ["end", "black"],
}
plan = {min(REFC, key=lambda c: abs(c - k)): v for k, v in plan.items()}   # keys written at 2 decimals; snap to the measured 3-decimal cuts
assert set(plan) == set(REFC), set(REFC) ^ set(plan)
shots = [[0.0, "gum", "hook"]] + [[c, *plan[c]] for c in REFC]

cues = {
    "slop": r(W(3, "slop")), "fixQ": S(4), "four": S(5), "loaded": S(7), "same": S(8),
    "stars": S(12), "starsEnd": r(S(12) + 1.6), "open": S(15), "never": S(19), "github": r(W(21, "github")),
    "instr": S(23), "check": S(24), "kb": S(25), "roles1": S(27), "roles2": S(28), "spec": S(29),
    "n1": S(34), "n2": S(35), "n3": S(36), "renders": r(W(33, "three")),
    "notesIn": S(37), "system": S(38), "most": S(39), "you": S(40), "topic": S(41), "authors": S(42),
    "c1": S(43), "c1word": r(W(43, "director")), "c2": S(44), "c2word": r(W(44, "tutorial")), "desc": S(45),
}
# ---- sound: hits on the reference's loudest onsets, accents on our shots ----
HITS = [6.28, 13.75, 15.28, 28.31, 54.82, 57.76, 60.61, 64.02, 83.67, 84.53, 101.12, 115.19]
sfx = [["foley_sub_impact", 0.0, -5], ["foley_sub_impact", 6.28, -6], ["gm_stamp", 13.75, -7], ["ds_clapper", 15.28, -6],
       ["qs_laser_zap", 28.31, -9], ["foley_ui_pop", 54.82, -10], ["sk_tactile_pop", 57.76, -10], ["foley_sub_impact", 60.61, -6],
       ["sk_chime", 64.02, -12], ["gm_stamp", 83.67, -9], ["sk_tactile_pop", 84.53, -10], ["foley_sub_impact", 101.12, -6], ["sk_tactile_pop", 115.19, -9]]
for c in REFC:
    kind = plan[c][0]
    if kind == "flash": sfx.append(["foley_whoosh", r(c + 0.05), -15])
    elif kind in ("stage", "monitor", "notes"): sfx.append(["ob_key_click", r(c), -16])
sfx += [["key_typing", 11.0, -17], ["key_typing", r(cues["c1word"] - 0.1), -16], ["key_typing", r(cues["c2word"] - 0.1), -16],
        ["gm_stamp", r(cues["n1"]), -11], ["gm_stamp", r(cues["n2"]), -11], ["gm_stamp", r(cues["n3"]), -11],
        ["qs_servo", r(cues["notesIn"]), -14], ["sparkle", r(cues["you"]), -15]]
sfx.sort(key=lambda x: x[1])
# planned silences: the reference's quiet gaps that also fall between our lines
def voiced(a, b): return any(l["s"] < b and l["e"] > a for l in L)
sil = [{"from": a, "to": b} for a, b in REFS["silences"] if b - a >= 0.4 and not voiced(a - 0.02, b + 0.02) and b < DUR - 0.2]
out = {"DUR": DUR, "shots": shots, "cues": cues, "sfx": sfx, "silences": sil}
(HERE / "direction.json").write_text(json.dumps(out, indent=1))
(HERE / "direction.js").write_text("window.D = " + json.dumps(out) + ";\n")

# ---- timeline.json ----
scen = []
CH = [(0, 15.1, "A-hook"), (15.1, 40.9, "B-directors"), (40.9, 58.7, "C-no-magic-prompt"), (58.7, 76.97, "D-crew"), (76.97, 96.4, "E-notes"), (96.4, 108.53, "F-framework"), (108.53, DUR, "G-cta")]
for a, b, n in CH:
    scen.append({"id": n, "start": a, "end": b, "beats": {f"cut{k}": c for k, c in enumerate(REFC) if a <= c < b},
                 "reads": [{"what": l["text"], "from": l["s"], "to": max(l["e"], l["s"] + 0.6)} for l in L if a <= l["s"] < b],
                 "transitionOut": {"type": "cut on the reference cut", "dur": 0, "why": "beat-for-beat structural match"}})
tl = {"meta": {"w": 1080, "h": 1920, "fps": 30, "dur": DUR, "clock": "voice", "register": "kinetic", "loop": False, "grid": "none",
               "hookWaiver": "Structural match: the CTA follows the reference's slot (111.4 s); the hook text is on screen from frame 0.",
               "vo": {"status": "RENDERED", "file": "assets/dialogue.wav", "rateWps": None}},
      "vo": [{"id": f"L{i + 1}", "text": l["text"], "from": l["s"], "to": l["e"], "words": [{"w": w["w"], "t": w["s"]} for w in l["words"]]} for i, l in enumerate(L)],
      "scenes": scen, "cuts": REFC, "hero": {"t": 101.12, "what": "the four files lock into a frame around the Dev"}, "silences": sil,
      "captions": [{"from": l["s"], "to": l["e"], "text": l["text"], "src": f"vo:L{i + 1}"} for i, l in enumerate(L)],
      "texts": [{"id": "hook", "text": "Stop asking for the prompt", "from": 0.55, "to": 2.6, "role": "hook", "px": 88, "box": [150, 350, 780, 192]},
                {"id": "slop", "text": "AI slop", "from": round(cues["slop"] + 0.3, 3), "to": 15.05, "role": "term", "px": 120, "box": [330, 470, 420, 140]},
                {"id": "cta", "text": "Comment \"DIRECTOR\"", "from": round(S(43) + 0.4, 3), "to": DUR - 0.3, "role": "cta", "px": 56, "box": [142, 266, 610, 68]}],
      "terms": ["slop", "director", "skill"]}
(HERE / "timeline.json").write_text(json.dumps(tl, indent=1))
print(len(shots), "shots;", len(sfx), "sfx;", len(sil), "silences")
