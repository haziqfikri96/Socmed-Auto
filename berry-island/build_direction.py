"""Direction for "Berry Island" (~35 s): shots, visual cues and sound cues keyed to the voiced word timings
(assets/lines.json). Writes direction.json (make_audio.py), direction.js (window.D) and timeline.json (video-director).

usage: python build_direction.py   (after make_dialogue.py; never re-voices)
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
L = json.loads((HERE / "assets/lines.json").read_text())
DUR = float((HERE / "lines.js").read_text().split("window.DUR = ")[1].split(";")[0])
r = lambda x: round(x, 3)
S = lambda i: L[i]["s"]
E = lambda i: L[i]["e"]


def W(i, word, nth=0):
    hits = [w for w in L[i]["words"] if w["w"].lower().strip(".,?!:'\"").startswith(word.lower())]
    return hits[nth]["s"]


# shots: [start, name]
shots = [[0.0, "island"], [r(S(1) - 0.06), "rule"], [r(S(2) - 0.06), "lineup"], [r(S(3) - 0.06), "brag"],
         [r(S(4) - 0.06), "reveal"], [r(S(5) - 0.06), "dots"], [r(S(6) - 0.06), "shock"], [r(E(6) + 0.12), "launch"],
         [r(W(7, "raspberry") - 0.2), "exit"]]
cues = {
    "seeds": r(W(1, "seeds")), "ovary1": r(W(1, "ovary")),
    "grape": r(W(2, "grape")), "v1": r(W(2, "berry", 0)), "tomato": r(W(2, "tomato")), "v2": r(W(2, "berry", 1)),
    "banana": r(W(2, "banana")), "v3": r(W(2, "berry", 2)),
    "shades": r(W(3, "literally")), "name": r(W(3, "berry")),
    "ovary": r(W(4, "ovary")), "base": r(W(4, "swollen")),
    "seed": r(W(5, "seed")), "fruit": r(W(5, "fruit")),
    "wait": r(W(6, "wait")), "notBerry": r(W(6, "berry")),
    "launch": r(W(7, "pack")), "splash": r(W(7, "pack") + 0.65),
    "rasp": r(W(7, "raspberry")), "comment": r(W(7, "comment")),
}
# [file, time, dB relative to the voice peak]; whoosh/whip files are aligned by their peak (make_audio.py)
sfx = [["foley_sub_impact", 0.0, -9], ["sparkle", 0.25, -16]]
for a, n in shots[1:]:
    if n not in ("launch",):
        sfx.append(["foley_whoosh" if n in ("lineup", "reveal", "exit") else "bts_soft_whoosh", r(a + 0.08), -13])
sfx += [["sk_tactile_pop", cues["seeds"], -13], ["foley_ui_pop", cues["ovary1"], -14],
        ["bts_air_whip", r(cues["tomato"] - 0.12), -14], ["bts_air_whip", r(cues["banana"] - 0.12), -14],
        ["gm_stamp", cues["v1"], -9], ["gm_stamp", cues["v2"], -9], ["gm_stamp", cues["v3"], -9],
        ["gm_boing", r(cues["shades"] - 0.1), -14], ["sk_chime", cues["name"], -17],
        ["sk_error_thud", cues["ovary"], -14], ["sk_tactile_pop", cues["base"], -12],
        ["gm_bubble_pop", cues["seed"], -12], ["gm_bubble_pop", r(cues["seed"] + 0.35), -14], ["foley_ui_pop", cues["fruit"], -12],
        ["sting", cues["wait"], -14], ["gm_stamp", cues["notBerry"], -7], ["foley_sub_impact", cues["notBerry"], -10],
        ["gm_boing", cues["launch"], -9], ["falling_wind", r(cues["launch"] + 0.1), -16], ["ot_water_splash", cues["splash"], -8],
        ["sk_tactile_pop", cues["rasp"], -13], ["sk_pops_up", cues["comment"], -12]]
sfx.sort(key=lambda x: x[1])
out = {"DUR": DUR, "shots": shots, "cues": cues, "sfx": sfx}
(HERE / "direction.json").write_text(json.dumps(out, indent=1))
(HERE / "direction.js").write_text("window.D = " + json.dumps(out) + ";\n")

ends = [s[0] for s in shots[1:]] + [DUR]
tl = {"meta": {"w": 1080, "h": 1920, "fps": 30, "dur": DUR, "clock": "voice", "register": "playful", "loop": False, "grid": "none",
               "hookWaiver": "A story with a twist: the comment CTA closes the episode (series format); the hook text is on screen from 0.1 s.",
               "vo": {"status": "RENDERED", "file": "assets/dialogue.wav", "rateWps": None}},
      "vo": [{"id": f"L{i + 1}", "text": l["text"], "from": l["s"], "to": l["e"], "words": [{"w": w["w"], "t": w["s"]} for w in l["words"]]} for i, l in enumerate(L)],
      "scenes": [{"id": n, "start": a, "end": b, "beats": {}, "reads": [{"what": l["text"], "from": l["s"], "to": max(l["e"], l["s"] + 0.6)} for l in L if a <= l["s"] < b],
                  "transitionOut": {"type": "whip-pan / scale push into the next shot", "dur": 0.3, "why": "next beat of the elimination"}} for (a, n), b in zip(shots, ends)],
      "cuts": [s[0] for s in shots[1:]],
      "hero": {"t": cues["launch"], "what": "Strawberry is launched off its podium into the sea"},
      "silences": [{"from": r(E(6) + 0.05), "to": r(S(7) - 0.05), "why": "the beat before the launch lands"}],
      "captions": [{"from": l["s"], "to": l["e"], "text": l["text"], "src": f"vo:L{i + 1}"} for i, l in enumerate(L)],
      "texts": [{"id": "hook", "text": "Only real berries stay", "from": 0.4, "to": r(S(1) - 0.1), "role": "hook", "px": 96, "box": [236, 336, 609, 196]},
                {"id": "rule", "text": "A berry grows from one flower's ovary, seeds inside", "from": r(S(1) + 0.3), "to": r(S(2) - 0.1), "role": "label", "px": 44, "box": [140, 300, 800, 200]},
                {"id": "v1", "text": "Berry", "from": r(cues["v1"] + 0.3), "to": r(S(3) - 0.15), "role": "term", "px": 64, "box": [416, 248, 247, 79]},
                {"id": "notBerry", "text": "Not a berry", "from": r(cues["notBerry"] + 0.3), "to": r(cues["splash"] + 0.2), "role": "term", "px": 72, "box": [303, 509, 474, 101]},
                {"id": "out", "text": "Strawberry: voted off", "from": r(cues["splash"] + 0.1), "to": r(cues["comment"] - 0.15), "role": "term", "px": 56, "box": [215, 262, 651, 76]},
                {"id": "cta", "text": "Who gets voted off next?", "from": r(cues["comment"] + 0.3), "to": r(DUR - 0.1), "role": "cta", "px": 54, "box": [268, 414, 652, 213]}],
      "terms": ["berry", "strawberry"]}
(HERE / "timeline.json").write_text(json.dumps(tl, indent=1))
print("shots", shots); print("cues", cues); print(len(sfx), "sfx")
