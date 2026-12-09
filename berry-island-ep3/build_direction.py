"""Direction for "Berry Island, episode 3" (~35 s): shots, visual cues and sound cues keyed to the voiced word timings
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
shots = [[0.0, "island"], [r(S(1) - 0.06), "reveal"], [r(S(2) - 0.06), "doubt"], [r(S(3) - 0.06), "flower"], [r(S(4) - 0.06), "ovary"],
         [r(S(5) - 0.06), "pepo"], [r(S(6) - 0.06), "told"], [r(S(7) - 0.06), "safe"], [r(W(8, "next") - 0.15), "raft"]]
cues = {
    "pieces": r(W(0, "pieces")), "newcomer": r(W(0, "newcomer")), "washes": r(W(0, "washes")),
    "hello": r(W(1, "hello")), "pumpkin": r(W(1, "pumpkin")), "pberry": r(W(1, "berry", 1)),
    "huge": r(W(2, "huge")), "shell": r(W(2, "shell")),
    "size": r(W(3, "size")), "flower": r(W(3, "flower")), "ovary": r(W(3, "ovary")), "seeds": r(W(3, "seeds")),
    "tiny": r(W(4, "tiny")), "underneath": r(W(4, "underneath")), "ovary2": r(W(4, "ovary")), "swells": r(W(4, "swells")),
    "inside": r(W(5, "inside")), "seeds2": r(W(5, "seeds")), "pepo": r(W(5, "pepo")), "rind": r(W(5, "rind")),
    "told": r(W(6, "told")),
    "safe": r(W(7, "safe")), "biggest": r(W(7, "biggest")), "fourteen": r(W(7, "fourteen")), "kilos": r(W(7, "kilos")),
    "next": r(W(8, "next")), "seed": r(W(8, "seed")), "berryQ": r(W(8, "berry")), "comment": r(W(8, "comment")),
}
sfx = [["foley_sub_impact", 0.0, -9], ["sparkle", 0.25, -16], ["ot_water_splash", r(cues["washes"]), -16]]
for a, n in shots[1:]:
    sfx.append(["foley_whoosh" if n in ("flower", "pepo", "raft") else "bts_soft_whoosh", r(a + 0.08), -13])
sfx += [["foley_whoosh", r(cues["pumpkin"] - 0.15), -11], ["sk_pops_up", cues["pumpkin"], -12],
        ["foley_sub_impact", cues["huge"], -10], ["sk_error_thud", cues["shell"], -14],
        ["sk_tactile_pop", cues["flower"], -13], ["sk_tactile_pop", cues["seeds"], -13],
        ["foley_ui_pop", cues["tiny"], -12], ["gm_bubble_pop", cues["swells"], -12], ["gm_bubble_pop", r(cues["swells"] + 0.35), -13], ["sk_chime", cues["ovary2"], -15],
        ["ot_veg_slice", r(cues["inside"] - 0.12), -10], ["sk_chime", cues["seeds2"], -15], ["foley_ui_pop", cues["pepo"], -12],
        ["gm_boing", cues["told"], -14],
        ["gm_stamp", cues["safe"], -7], ["foley_sub_impact", cues["safe"], -10], ["sk_chime", r(cues["safe"] + 0.05), -12], ["sparkle", r(cues["safe"] + 0.15), -14],
        ["sk_scroll_ticks", r(cues["fourteen"] - 0.2), -16], ["ding", cues["kilos"], -15],
        ["ot_water_splash", r(cues["next"] - 0.2), -15], ["sk_pops_up", cues["seed"], -12], ["sk_tactile_pop", cues["comment"], -12]]
sfx.sort(key=lambda x: x[1])
out = {"DUR": DUR, "shots": shots, "cues": cues, "sfx": sfx}
(HERE / "direction.json").write_text(json.dumps(out, indent=1))
(HERE / "direction.js").write_text("window.D = " + json.dumps(out) + ";\n")

ends = [s[0] for s in shots[1:]] + [DUR]
tl = {"meta": {"w": 1080, "h": 1920, "fps": 30, "dur": DUR, "clock": "voice", "register": "playful", "loop": False, "grid": "none",
               "hookWaiver": "Series episode: the comment CTA closes it and sets up episode 4; the hook text is on screen from 0.4 s.",
               "vo": {"status": "RENDERED", "file": "assets/dialogue.wav", "rateWps": None}},
      "vo": [{"id": f"L{i + 1}", "text": l["text"], "from": l["s"], "to": l["e"], "words": [{"w": w["w"], "t": w["s"]} for w in l["words"]]} for i, l in enumerate(L)],
      "scenes": [{"id": n, "start": a, "end": b, "beats": {}, "reads": [{"what": l["text"], "from": l["s"], "to": max(l["e"], l["s"] + 0.6)} for l in L if a <= l["s"] < b],
                  "transitionOut": {"type": "whip-pan / scale push into the next shot", "dur": 0.3, "why": "next beat of the verdict"}} for (a, n), b in zip(shots, ends)],
      "cuts": [s[0] for s in shots[1:]],
      "hero": {"t": cues["safe"], "what": "Green SAFE stamp: Pumpkin is the first contestant kept"},
      "silences": [{"from": r(E(6) + 0.05), "to": r(S(7) - 0.05), "why": "the beat after 'Told you!'"}],
      "captions": [{"from": l["s"], "to": l["e"], "text": l["text"], "src": f"vo:L{i + 1}"} for i, l in enumerate(L)],
      "texts": [{"id": "hook", "text": "Is a pumpkin a berry?", "from": 0.4, "to": r(S(1) - 0.1), "role": "hook", "px": 96, "box": [214, 338, 653, 204]},
                {"id": "rule", "text": "The berry rule: one flower, one ovary. Seeds inside", "from": r(cues["seeds"] + 0.2), "to": r(S(6) - 0.1), "role": "label", "px": 46, "box": [164, 286, 752, 208]},
                {"id": "ovary", "text": "Ovary", "from": r(cues["ovary2"] + 0.1), "to": r(S(5) - 0.1), "role": "term", "px": 52, "box": [449, 1087, 182, 66]},
                {"id": "pepo", "text": "Pepo: a berry with a hard rind", "from": r(cues["pepo"] + 0.1), "to": r(S(7) - 0.1), "role": "term", "px": 52, "box": [148, 1197, 785, 76]},
                {"id": "safe", "text": "Safe", "from": r(cues["safe"] + 0.3), "to": r(S(8) - 0.1), "role": "term", "px": 72, "box": [390, 549, 300, 101]},
                {"id": "record", "text": "Heaviest ever: 1,431 kg", "from": r(cues["biggest"] + 0.2), "to": r(W(8, "next") - 0.25), "role": "label", "px": 64, "box": [141, 268, 799, 64]},
                {"id": "cta", "text": "Berry or not?", "from": r(cues["berryQ"] + 0.3), "to": r(DUR - 0.1), "role": "cta", "px": 54, "box": [154, 441, 772, 159]}],
      "terms": ["berry", "pumpkin", "ovary", "pepo"]}
(HERE / "timeline.json").write_text(json.dumps(tl, indent=1))
print("shots", shots); print("cues", cues); print(len(sfx), "sfx")
