"""Direction for "I made this chewing gum video with Claude" (director-cut, v2 visual rebuild).
Scenes follow the user's scene map, cued to the measured word timings of the cached Will takes (assets/lines.json).
Writes direction.json (make_audio.py), direction.js (window.D) and timeline.json (video-director format).

usage: python build_direction.py   (after make_dialogue.py; never re-voices: takes are cached by hash)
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


# scenes: [start, name, transition-in]
scenes = [
    [0.0, "hook", "none"], [4.0, "trap", "scale"], [r(S(5) - 0.1), "bento", "whip"], [r(S(12) - 0.2), "unslop", "whip"],
    [r(S(13) - 0.1), "director", "scale"], [r(S(16) - 0.1), "hyperframes", "whip"], [r(S(20) - 0.1), "opensource", "scale"],
    [r(S(23) - 0.1), "checklist", "whip"], [r(S(33) - 0.2), "drafts", "scale"], [r(S(37) - 0.1), "split", "whip"],
    [r(S(42) - 0.1), "cta", "scale"],
]
roles = [w for w in L[27]["words"] + L[28]["words"] if w["w"].lower().strip(".,") not in ("and", "the", "measure")]
cues = {
    "q1": S(1), "wrong": S(2), "alone": r(W(2, "alone")), "type": r(S(3) + 0.1), "typeEnd": r(W(3, "and") - 0.1), "slop": r(W(3, "slop")), "fix": S(4),
    "four": S(5), "tiles": [r(S(6) + i * 1.0) for i in range(4)], "loaded": S(7), "same": S(8), "pip": S(9), "free": r(W(11, "skills")),
    "stars": S(12), "starsEnd": r(S(12) + 1.7), "guide": S(14), "open": S(15),
    "code": r(S(16) + 0.2), "render": r(W(17, "none")), "never": S(18),
    "repos": r(W(21, "open")), "rules": S(22),
    "check": S(24), "kb": S(25), "crew": r(W(26, "crew")), "items": [r(w["s"]) for w in roles], "spec": S(29),
    "notShow": S(30), "notes": S(31), "draft": r(W(32, "draft")), "chk": r(W(32, "check")), "redo": r(W(32, "redo")),
    "renders": r(W(33, "three")), "n1": S(34), "n2": S(35), "n3": S(36),
    "notesIn": S(37), "system": S(38), "most": S(39), "you": S(40), "topic": r(W(41, "topic")), "eye": r(W(41, "eye")), "feedback": r(W(41, "feedback")),
    "authors": S(42), "c1": S(43), "c1word": r(W(43, "director")), "c2": S(44), "c2word": r(W(44, "tutorial")), "desc": S(45),
}
assert len(cues["items"]) == 8, [w["w"] for w in roles]
# sound: whoosh on every scene change, clean UI pops on the beats that land (existing v3 Foley; nothing new generated)
sfx = [["foley_sub_impact", 0.0, -6]]
for a, n, tr in scenes[1:]:
    sfx.append(["foley_whoosh" if tr == "whip" else "bts_soft_whoosh", r(a + 0.08), -14])
sfx += [["sk_tactile_pop", cues["q1"], -12], ["gm_stamp", cues["wrong"], -9], ["key_typing", cues["type"], -16], ["sk_pops_up", r(cues["slop"] - 0.35), -12],
        ["gm_stamp", cues["slop"], -8], ["sk_error_thud", r(cues["slop"] + 0.5), -14], ["ds_clapper", cues["four"], -7]]
sfx += [["foley_ui_pop", c, -13] for c in cues["tiles"]] + [["sk_chime", cues["free"], -15], ["sk_scroll_ticks", r(cues["stars"] + 0.1), -17], ["sk_tactile_pop", cues["starsEnd"], -12],
        ["sk_tactile_pop", cues["guide"], -13], ["key_typing", cues["code"], -17], ["scan_sweep", cues["render"], -16], ["foley_ui_pop", cues["repos"], -13], ["foley_ui_pop", cues["rules"], -13]]
sfx += [["foley_ui_pop", c, -12] for c in cues["items"]] + [["sk_chime", cues["spec"], -13],
        ["sk_tactile_pop", cues["draft"], -12], ["sk_tactile_pop", cues["chk"], -12], ["sk_tactile_pop", cues["redo"], -12],
        ["gm_stamp", cues["n1"], -11], ["gm_stamp", cues["n2"], -11], ["gm_stamp", cues["n3"], -11],
        ["qs_servo", cues["notesIn"], -14], ["foley_sub_impact", cues["you"], -7], ["sparkle", cues["topic"], -16],
        ["key_typing", r(cues["c1word"] - 0.1), -16], ["sk_tactile_pop", r(cues["c1word"] + 0.75), -11], ["key_typing", r(cues["c2word"] - 0.1), -16], ["sk_tactile_pop", r(cues["c2word"] + 0.75), -11]]
sfx.sort(key=lambda x: x[1])
out = {"DUR": DUR, "scenes": scenes, "cues": cues, "sfx": sfx}
(HERE / "direction.json").write_text(json.dumps(out, indent=1))
(HERE / "direction.js").write_text("window.D = " + json.dumps(out) + ";\n")

ends = [s[0] for s in scenes[1:]] + [DUR]
tl = {"meta": {"w": 1080, "h": 1920, "fps": 30, "dur": DUR, "clock": "voice", "register": "editorial", "loop": False, "grid": "none",
               "hookWaiver": "The CTA is the closing comment box (111.4 s), as in the user's scene map; the hook text is on screen from frame 0.",
               "vo": {"status": "RENDERED", "file": "assets/dialogue.wav", "rateWps": None}},
      "vo": [{"id": f"L{i + 1}", "text": l["text"], "from": l["s"], "to": l["e"], "words": [{"w": w["w"], "t": w["s"]} for w in l["words"]]} for i, l in enumerate(L)],
      "scenes": [{"id": n, "start": a, "end": b, "beats": {}, "reads": [{"what": l["text"], "from": l["s"], "to": max(l["e"], l["s"] + 0.6)} for l in L if a <= l["s"] < b],
                  "transitionOut": {"type": "scale-morph/whip into the next scene", "dur": 0.3, "why": "next beat of the story"}} for (a, n, _), b in zip(scenes, ends)],
      "cuts": [s[0] for s in scenes[1:]],
      "hero": {"t": cues["you"], "what": "the split card: 4 skill files vs your eye and feedback"},
      "silences": [],
      "captions": [{"from": l["s"], "to": l["e"], "text": l["text"], "src": f"vo:L{i + 1}"} for i, l in enumerate(L)],
      "texts": [{"id": "hook", "text": "Stop asking for the prompt", "from": 0.2, "to": 3.8, "role": "hook", "px": 88, "box": [150, 350, 780, 192]},
                {"id": "slop", "text": "AI slop", "from": r(cues["slop"] + 0.3), "to": r(scenes[2][0] - 0.05), "role": "term", "px": 64, "box": [588, 858, 264, 76]},
                {"id": "cta", "text": "Comment \"DIRECTOR\"", "from": r(S(43) + 0.4), "to": DUR - 0.3, "role": "cta", "px": 56, "box": [142, 266, 610, 68]}],
      "terms": ["slop", "director", "skill"]}
(HERE / "timeline.json").write_text(json.dumps(tl, indent=1))
print(len(scenes), "scenes;", len(sfx), "sfx; items at", cues["items"])
