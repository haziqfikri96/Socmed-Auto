"""Direction for "Berry Island, episode 4" (~44 s): shots, visual cues and sound cues keyed to the voiced word timings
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
shots = [[0.0, "island"], [r(S(1) - 0.06), "reveal"], [r(S(2) - 0.06), "doubt"], [r(W(2, "peaches") - 0.12), "peach"], [r(S(4) - 0.06), "avo"],
         [r(W(5, "soft") + 0.25), "halves"], [r(S(7) - 0.06), "quip"], [r(S(8) - 0.06), "safe"], [r(S(9) - 0.06), "finale"]]
cues = {
    "pumpkin": r(W(0, "pumpkin")), "newcomer": r(W(0, "newcomer")), "giant": r(W(0, "giant")), "seed0": r(W(0, "seed")),
    "hello": r(W(1, "hello")), "avocado": r(W(1, "avocado")), "aberry": r(W(1, "berry")),
    "bigseed": r(W(2, "big")), "pit": r(W(2, "pit")), "peaches": r(W(2, "peaches")), "notb": r(W(2, "not")),
    "seedp": r(W(3, "seed")), "locked": r(W(3, "locked")), "stone": r(W(3, "stone")), "drupe": r(W(3, "drupe")),
    "open": r(W(4, "open")), "nostone": r(W(5, "no")), "thin": r(W(5, "paper")), "soft": r(W(5, "soft")),
    "botanists": r(W(6, "botanists")), "single": r(W(6, "single")), "sberry": r(W(6, "berry")),
    "never": r(W(7, "never")),
    "safe": r(W(8, "safe")), "ripen": r(W(8, "ripen")), "tree": r(W(8, "tree")), "picked": r(W(8, "picked")),
    "finale": r(W(9, "finale")), "straw": r(W(9, "strawberry")), "notb2": r(W(9, "not")), "pump2": r(W(9, "pumpkin")), "berries": r(W(9, "berries", 1)), "which": r(W(9, "which")), "comment": r(W(9, "comment")),
}
SHOT = lambda n: dict((b, a) for a, b in shots)[n]
sfx = [["foley_sub_impact", 0.0, -9], ["sparkle", 0.25, -16], ["ot_water_splash", r(cues["newcomer"]), -16]]
for a, n in shots[1:]:
    sfx.append(["foley_whoosh" if n in ("peach", "avo", "halves", "finale") else "bts_soft_whoosh", r(a + 0.08), -13])
sfx += [["foley_whoosh", r(cues["avocado"] - 0.15), -11], ["sk_pops_up", cues["avocado"], -12],
        ["sk_error_thud", cues["pit"], -13], ["sk_tactile_pop", r(cues["pit"] + 0.25), -13],
        ["ot_veg_slice", r(cues["locked"] - 0.1), -12], ["bts_ice_snap", r(SHOT("peach") + 4.2), -14], ["foley_sub_impact", cues["stone"], -14], ["foley_ui_pop", cues["drupe"], -12],
        ["ot_veg_slice", r(cues["open"] + 0.1), -11], ["ot_veg_slice", r(SHOT("halves") + 0.15), -12],
        ["sk_tactile_pop", cues["nostone"], -12], ["sk_chime", cues["soft"], -15], ["foley_ui_pop", cues["single"], -12],
        ["gm_boing", cues["never"], -14],
        ["gm_stamp", cues["safe"], -7], ["foley_sub_impact", cues["safe"], -10], ["sk_chime", r(cues["safe"] + 0.05), -12], ["sparkle", r(cues["safe"] + 0.15), -14],
        ["foley_ui_pop", cues["tree"], -13], ["ding", cues["picked"], -15],
        ["sparkle", r(cues["finale"]), -15], ["sk_error_thud", cues["notb2"], -15], ["sk_chime", cues["berries"], -14], ["sk_pops_up", cues["which"], -12], ["sk_tactile_pop", cues["comment"], -12]]
sfx.sort(key=lambda x: x[1])
PEACH_MS, AVO_MS = 1.0, 2.45   # where each AI clip starts (seconds into the source)
clips = {"peach": {"start": SHOT("peach"), "dur": r(SHOT("open") if False else S(4) - 0.06 - SHOT("peach")), "ms": PEACH_MS},
         "avo": {"start": SHOT("avo"), "dur": r(SHOT("halves") - SHOT("avo")), "ms": AVO_MS}}
assert clips["peach"]["ms"] + clips["peach"]["dur"] <= 8 and clips["avo"]["ms"] + clips["avo"]["dur"] <= 8, clips
out = {"DUR": DUR, "shots": shots, "cues": cues, "sfx": sfx, "clips": clips}
(HERE / "direction.json").write_text(json.dumps(out, indent=1))
(HERE / "direction.js").write_text("window.D = " + json.dumps(out) + ";\n")

ends = [s[0] for s in shots[1:]] + [DUR]
SH_end = lambda n: dict(zip([x[1] for x in shots], ends))[n]
tl = {"meta": {"w": 1080, "h": 1920, "fps": 30, "dur": DUR, "clock": "voice", "register": "playful", "loop": False, "grid": "none",
               "hookWaiver": "Series episode: season finale: a recap card and a comment CTA close the series; the hook text is on screen from 0.4 s.",
               "vo": {"status": "RENDERED", "file": "assets/dialogue.wav", "rateWps": None}},
      "vo": [{"id": f"L{i + 1}", "text": l["text"], "from": l["s"], "to": l["e"], "words": [{"w": w["w"], "t": w["s"]} for w in l["words"]]} for i, l in enumerate(L)],
      "scenes": [{"id": n, "start": a, "end": b, "beats": {}, "reads": [{"what": l["text"], "from": l["s"], "to": max(l["e"], l["s"] + 0.6)} for l in L if a <= l["s"] < b],
                  "transitionOut": {"type": "whip-pan / scale push into the next shot", "dur": 0.3, "why": "next beat of the verdict"}} for (a, n), b in zip(shots, ends)],
      "cuts": [s[0] for s in shots[1:]],
      "hero": {"t": cues["safe"], "what": "Green SAFE stamp: Avocado is a berry"},
      "silences": [{"from": r(E(7) + 0.05), "to": r(S(8) - 0.05), "why": "the beat after the quip"}],
      "captions": [{"from": l["s"], "to": l["e"], "text": l["text"], "src": f"vo:L{i + 1}"} for i, l in enumerate(L)],
      "texts": [{"id": "hook", "text": "One giant seed. Berry or pit?", "from": 0.4, "to": r(S(1) - 0.1), "role": "hook", "px": 96, "box": [143, 338, 795, 204]},
                {"id": "q1", "text": "Seed in a hard stone?", "from": r(cues["bigseed"] + 0.15), "to": r(SH_end("doubt") - 0.1), "role": "label", "px": 52, "box": [249, 1147, 582, 66]},
                {"id": "drupe", "text": "Stone around the seed: drupe", "from": r(cues["locked"] + 0.55), "to": r(S(4) - 0.1), "role": "term", "px": 52, "box": [143, 1147, 795, 66]},
                {"id": "nost", "text": "No stone, soft flesh", "from": r(cues["nostone"] + 0.35), "to": r(SH_end("avo") - 0.1), "role": "term", "px": 52, "box": [274, 1147, 533, 66]},
                {"id": "ssb", "text": "Single-seeded berry", "from": r(cues["botanists"] + 0.25), "to": r(S(7) - 0.1), "role": "term", "px": 64, "box": [204, 1193, 673, 54]},
                {"id": "safe", "text": "Safe", "from": r(cues["safe"] + 0.3), "to": r(S(9) - 0.1), "role": "term", "px": 84, "box": [390, 549, 300, 101]},
                {"id": "ripe", "text": "Ripens only after picking", "from": r(cues["ripen"] + 0.3), "to": r(S(9) - 0.25), "role": "label", "px": 56, "box": [174, 271, 733, 58]},
                {"id": "recap", "text": "Not berries: Strawberry, Raspberry. Berries: Pumpkin, Avocado", "from": r(cues["pump2"] + 0.2), "to": r(DUR - 0.1), "role": "label", "px": 46, "box": [124, 301, 832, 198]},
                {"id": "cta", "text": "Which one surprised you?", "from": r(cues["which"] + 0.3), "to": r(DUR - 0.1), "role": "cta", "px": 54, "box": [114, 581, 852, 159]}],
      "terms": ["berry", "avocado", "drupe", "stone", "seed"]}
(HERE / "timeline.json").write_text(json.dumps(tl, indent=1))
print("shots", shots); print("cues", cues); print(len(sfx), "sfx")
