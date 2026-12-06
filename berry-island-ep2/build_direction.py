"""Direction for "Berry Island, episode 2" (~35 s): shots, visual cues and sound cues keyed to the voiced word timings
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
shots = [[0.0, "island"], [r(S(1) - 0.06), "plea"], [r(S(2) - 0.06), "flower"], [r(S(3) - 0.06), "swell"], [r(S(4) - 0.06), "count"],
         [r(S(5) - 0.06), "shock"], [r(S(6) - 0.06), "hollow"], [r(S(7) - 0.06), "exit"], [r(W(7, "next") - 0.15), "raft"]]
cues = {
    "launched": r(W(0, "launched")), "hot": r(W(0, "raspberry")),
    "small": r(W(1, "small")), "red": r(W(1, "red")), "juicy": r(W(1, "juicy")), "pleaB": r(W(1, "berry")),
    "one": r(W(2, "one")), "ovary": r(W(2, "ovary")), "dozens": r(W(2, "dozens")),
    "swell": r(W(3, "swells")), "drupelet": r(W(3, "drupelet")), "seed": r(W(3, "seed")),
    "hundred": r(W(4, "hundred")), "together": r(W(4, "together")),
    "group": r(W(5, "group")), "notBerry": r(W(5, "project")),
    "picked": r(W(6, "picked")), "core": r(W(6, "core")), "hollow": r(W(6, "hollow")),
    "out": r(W(7, "out")), "newcomer": r(W(7, "newcomer")), "secretly": r(W(7, "secretly")), "guess": r(W(7, "guess")),
}
sfx = [["foley_sub_impact", 0.0, -9], ["sparkle", 0.25, -16], ["ot_water_splash", r(cues["launched"] + 0.1), -18]]
for a, n in shots[1:]:
    sfx.append(["foley_whoosh" if n in ("flower", "count", "raft") else "bts_soft_whoosh", r(a + 0.08), -13])
sfx += [["foley_ui_pop", cues["hot"], -13],
        ["gm_boing", r(cues["small"] - 0.05), -16], ["gm_boing", r(cues["red"] - 0.05), -16], ["gm_boing", r(cues["juicy"] - 0.05), -15],
        ["sk_tactile_pop", cues["one"], -13], ["sk_tactile_pop", cues["dozens"], -12],
        ["gm_bubble_pop", cues["swell"], -12], ["gm_bubble_pop", r(cues["swell"] + 0.4), -13], ["foley_ui_pop", cues["drupelet"], -12], ["sk_tactile_pop", cues["seed"], -12],
        ["sk_scroll_ticks", r(cues["hundred"] - 0.2), -16], ["sk_chime", r(cues["together"]), -15],
        ["sting", cues["group"], -14], ["gm_stamp", cues["notBerry"], -7], ["foley_sub_impact", cues["notBerry"], -10],
        ["gm_boing", cues["picked"], -12], ["sk_error_thud", cues["hollow"], -13],
        ["gm_bubble_pop", cues["out"], -6], ["gm_bubble_pop", r(cues["out"] + 0.15), -9], ["foley_sub_impact", cues["out"], -9],
        ["ot_water_splash", r(cues["newcomer"] - 0.3), -15], ["sk_pops_up", cues["newcomer"], -12], ["sk_tactile_pop", cues["guess"], -12]]
sfx.sort(key=lambda x: x[1])
out = {"DUR": DUR, "shots": shots, "cues": cues, "sfx": sfx}
(HERE / "direction.json").write_text(json.dumps(out, indent=1))
(HERE / "direction.js").write_text("window.D = " + json.dumps(out) + ";\n")

ends = [s[0] for s in shots[1:]] + [DUR]
tl = {"meta": {"w": 1080, "h": 1920, "fps": 30, "dur": DUR, "clock": "voice", "register": "playful", "loop": False, "grid": "none",
               "hookWaiver": "Series episode with a twist: the comment CTA closes it and sets up episode 3; the hook text is on screen from 0.4 s.",
               "vo": {"status": "RENDERED", "file": "assets/dialogue.wav", "rateWps": None}},
      "vo": [{"id": f"L{i + 1}", "text": l["text"], "from": l["s"], "to": l["e"], "words": [{"w": w["w"], "t": w["s"]} for w in l["words"]]} for i, l in enumerate(L)],
      "scenes": [{"id": n, "start": a, "end": b, "beats": {}, "reads": [{"what": l["text"], "from": l["s"], "to": max(l["e"], l["s"] + 0.6)} for l in L if a <= l["s"] < b],
                  "transitionOut": {"type": "whip-pan / scale push into the next shot", "dur": 0.3, "why": "next beat of the elimination"}} for (a, n), b in zip(shots, ends)],
      "cuts": [s[0] for s in shots[1:]],
      "hero": {"t": cues["out"], "what": "Raspberry bursts into ~100 drupelets on its podium"},
      "silences": [{"from": r(E(5) + 0.05), "to": r(S(6) - 0.05), "why": "the beat after 'group project'"}],
      "captions": [{"from": l["s"], "to": l["e"], "text": l["text"], "src": f"vo:L{i + 1}"} for i, l in enumerate(L)],
      "texts": [{"id": "hook", "text": "Is a raspberry a berry?", "from": 0.4, "to": r(S(1) - 0.1), "role": "hook", "px": 96, "box": [178, 338, 724, 204]},
                {"id": "rule", "text": "A berry: one ovary. This flower: dozens", "from": r(cues["ovary"] + 0.2), "to": r(S(3) - 0.1), "role": "label", "px": 46, "box": [164, 288, 752, 204]},
                {"id": "drupelet", "text": "Drupelet: its own seed inside", "from": r(cues["drupelet"] - 0.7), "to": r(S(4) - 0.1), "role": "term", "px": 48, "box": [226, 391, 629, 58]},
                {"id": "count", "text": "about 100 mini fruits", "from": r(cues["hundred"] + 0.1), "to": r(cues["notBerry"] - 0.1), "role": "label", "px": 64, "box": [191, 268, 698, 64]},
                {"id": "notBerry", "text": "Not a berry", "from": r(cues["notBerry"] + 0.3), "to": r(cues["core"] - 0.1), "role": "term", "px": 72, "box": [287, 503, 506, 113]},
                {"id": "out", "text": "Raspberry: voted off", "from": r(cues["out"] + 0.3), "to": r(DUR - 0.1), "role": "term", "px": 56, "box": [235, 271, 610, 58]},
                {"id": "cta", "text": "Who's the newcomer?", "from": r(cues["newcomer"] + 0.3), "to": r(DUR - 0.1), "role": "cta", "px": 54, "box": [154, 443, 772, 155]}],
      "terms": ["berry", "raspberry", "drupelet"]}
(HERE / "timeline.json").write_text(json.dumps(tl, indent=1))
print("shots", shots); print("cues", cues); print(len(sfx), "sfx")
