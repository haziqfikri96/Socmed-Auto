"""Direction for "Stop asking for the prompt" (director-skills). Every cue derives from the measured word timings
(assets/lines.json). Writes direction.json (make_audio.py), direction.js (window.D) and timeline.json
(video-director's format, checked by check_timeline.py and qa_video.py).

usage: python build_direction.py   (after make_dialogue.py)
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
L = json.loads((HERE / "assets/lines.json").read_text())
DUR = float((HERE / "lines.js").read_text().split("window.DUR = ")[1].split(";")[0])
S = lambda i: L[i]["s"]
E = lambda i: L[i]["e"]
r = lambda x: round(x, 3)


def W(i, word, nth=0):
    hits = [w for w in L[i]["words"] if w["w"].lower().strip(".,?!:'\"").startswith(word.lower())]
    return hits[nth]["s"]


cues = {
    # hook: the Dev types the prompt, enter, and the monitor fills with slop
    "typeA": 0.2, "typeB": 2.3, "enter": r(W(1, "prompt")), "slop": r(W(1, "this")), "glow": r(W(1, "glowing")),
    "badges": r(W(1, "emoji")), "slopTerm": r(W(1, "ai")), "freeze": r(E(1)),
    # turn: Quill, the director, drops in with a clapperboard
    "quillIn": 11.0, "clap": r(W(2, "director")),
    # four skill cards, each fixes one layer of the monitor
    "c1": r(S(3)), "grid": r(W(3, "plans")), "beat": r(W(3, "beat")), "facts": r(W(3, "fact")),
    "c2": r(S(4)), "strip": r(W(4, "strips")), "clean": r(W(4, "label")),
    "c3": r(S(5)), "code": r(W(5, "code")), "frames": r(W(5, "real")),
    "c4": r(S(6)), "checks": r(W(6, "checks")), "ck1": r(W(6, "checks") + 0.3), "ck2": r(W(6, "render")), "ck3": r(W(6, "before")),
    # Quill zaps each card into the monitor once its name has been read (>= 0.9 s on screen); the monitor's fix follows the zap
    "z1": None, "z2": None, "z3": None, "z4": None,
    # payoff: silence, then the real gum footage fills the phone
    "monVideo": r(E(6) - 0.2), "zoomA": r(E(6) + 0.05), "hit": r(S(7) - 0.17), "full": r(S(7) - 0.17),
    # ending: back at the desk, same prompt, our result, CTA
    "back": r(S(8)), "cta": r(W(8, "director")), "free": r(W(8, "free")),
}
for k, c, cue in (("z1", "c1", "grid"), ("z2", "c2", "strip"), ("z3", "c3", "code"), ("z4", "c4", "checks")):
    cues[k] = r(max(cues[cue] - 0.12, cues[c] + 0.95)) if k != "z3" else r(cues[c] + 0.95)
    if k != "z3": cues[cue] = r(max(cues[cue], cues[k] + 0.12))
cues["ck1"] = r(max(cues["ck1"], cues["checks"] + 0.3))
shots = [[0, "hook"], [r(S(2) - 0.1), "turn"], [cues["c1"], "skills"], [cues["full"], "hero"], [cues["back"], "end"]]
SLOT = 0.45   # a card flies for 0.45 s before it clicks into Quill
# [file, time, dB relative to the voice peak]; clean v3 Foley, about 10 dB under the voice; the payoff hit sits at voice level
sfx = [["key_typing", 0.15, -17], ["ob_key_click", cues["enter"], -12],
       ["sk_pops_up", cues["slop"], -12], ["sparkle", cues["badges"], -16], ["sk_error_thud", cues["freeze"], -12],
       ["qs_jet_whoosh", cues["quillIn"], -15], ["ds_clapper", cues["clap"], -6],
       ["qs_laser_zap", cues["z1"], -13], ["sk_scroll_ticks", cues["grid"], -17], ["foley_ui_pop", cues["facts"], -14],
       ["qs_laser_zap", cues["z2"], -13], ["foley_whoosh", r(cues["strip"] + 0.15), -14],
       ["qs_laser_zap", cues["z3"], -13], ["scan_sweep", cues["code"], -17],
       ["qs_laser_zap", cues["z4"], -13], ["foley_ui_pop", cues["ck1"], -14], ["foley_ui_pop", cues["ck2"], -14], ["foley_ui_pop", cues["ck3"], -13],
       ["foley_sub_impact", cues["hit"], -2],
       ["bts_soft_whoosh", r(cues["back"] + 0.1), -14], ["key_typing", r(cues["cta"] - 0.05), -16], ["sk_tactile_pop", r(cues["cta"] + 0.75), -11]]
out = {"DUR": DUR, "shots": shots, "cues": cues, "SLOT": SLOT, "sfx": sfx}
(HERE / "direction.json").write_text(json.dumps(out, indent=1))
(HERE / "direction.js").write_text("window.D = " + json.dumps(out) + ";\n")

# ---- timeline.json (video-director format) ----
C = cues
tl = {
    "meta": {"w": 1080, "h": 1920, "fps": 30, "dur": DUR, "clock": "voice", "register": "editorial", "loop": False,
             "grid": "none", "hookWaiver": "The user asked for a clean hook banner with no CTA in 0-4 s; the CTA is the closing comment-box card (31-35.5 s).", "vo": {"status": "RENDERED", "file": "assets/dialogue.wav", "rateWps": None}},
    "objects": [{"id": "monitor", "role": "constant", "what": "9:16 studio monitor in the centre of the stage"},
                {"id": "quill", "role": "hero", "what": "Quill, the director bot with a clapperboard"},
                {"id": "dev", "role": "prop", "what": "the Dev at the desk keyboard"},
                {"id": "cards", "role": "bridge", "what": "four skill cards: video-director, unslop, hyperframes, motionmaxxing"}],
    "vo": [{"id": f"L{i + 1}", "text": l["text"], "from": l["s"], "to": l["e"], "words": [{"w": w["w"], "t": w["s"]} for w in l["words"]]} for i, l in enumerate(L)],
    "scenes": [
        {"id": "hook", "start": 0, "end": shots[1][0], "beats": {k: C[k] for k in ["enter", "slop", "glow", "badges", "slopTerm", "freeze"]},
         "cueRef": {"enter": "L2.prompt", "slop": "L2.this", "badges": "L2.emoji", "slopTerm": "L2.AI"},
         "reads": [{"what": "hook banner", "from": 0, "to": 3.0}, {"what": "slop on the monitor", "from": C["slop"], "to": C["freeze"]}],
         "transitionOut": {"type": "freeze + push", "dur": 0.4, "why": "the slop freezes as the director arrives", "bridge": "monitor"}},
        {"id": "turn", "start": shots[1][0], "end": C["c1"], "beats": {"quillIn": C["quillIn"], "clap": C["clap"]},
         "cueRef": {"clap": "L3.director"}, "reads": [{"what": "Quill + clapper", "from": C["quillIn"], "to": C["c1"]}],
         "transitionOut": {"type": "continuous", "dur": 0, "why": "the first card flies straight from the clap", "bridge": "quill"}},
        {"id": "skills", "start": C["c1"], "end": C["full"], "beats": {k: C[k] for k in ["grid", "facts", "strip", "clean", "code", "frames", "checks", "ck3"]},
         "cueRef": {"grid": "L4.plans", "strip": "L5.strips", "code": "L6.code", "checks": "L7.checks"},
         "reads": [{"what": "video-director card + grid", "from": C["c1"], "to": C["c2"]}, {"what": "unslop card + clean frame", "from": C["c2"], "to": C["c3"]},
                   {"what": "hyperframes card + 3D", "from": C["c3"], "to": C["c4"]}, {"what": "motionmaxxing card + checks", "from": C["c4"], "to": C["zoomA"]}],
         "transitionOut": {"type": "monitor scales to full screen", "dur": round(C["full"] - C["zoomA"], 3), "why": "the fixed frame becomes the real video", "bridge": "monitor"}},
        {"id": "hero", "start": C["full"], "end": C["back"], "beats": {"hit": C["hit"]}, "cueRef": {"hit": "pause before L8"},
         "reads": [{"what": "real gum footage", "from": C["full"], "to": C["back"]}],
         "transitionOut": {"type": "pull back", "dur": 0.6, "why": "the gum shrinks back into the monitor as the camera pulls out to the closing stage", "bridge": "monitor"}},
        {"id": "end", "start": C["back"], "end": DUR, "beats": {"cta": C["cta"], "free": C["free"]}, "cueRef": {"cta": "L9.DIRECTOR"},
         "reads": [{"what": "CTA pill", "from": C["cta"], "to": DUR}]},
    ],
    "cuts": [],
    "hero": {"t": C["hit"], "what": "the monitor opens into the real gum footage"},
    "silences": [{"from": round(E(6) + 0.03, 3), "to": round(C["hit"] - 0.02, 3)}],
    "captions": [{"from": l["s"], "to": l["e"], "text": l["text"], "src": f"vo:L{i + 1}"} for i, l in enumerate(L)],
    "texts": [
        {"id": "hook", "text": "Stop asking for the prompt", "from": 0.0, "to": shots[1][0] - 0.3, "role": "hook", "px": 88, "box": [108, 322, 864, 196]},
        {"id": "slopTerm", "text": "AI slop", "from": C["slopTerm"], "to": C["freeze"] + 1.2, "role": "term", "px": 56, "box": [434, 1276, 212, 66]},
        {"id": "director", "text": "director", "from": C["clap"], "to": C["c1"] + 1.3, "role": "term", "px": 52, "box": [420, 1272, 240, 62]},
        {"id": "cta", "text": "Comment \"DIRECTOR\"", "from": round(C["back"] + 0.9, 3), "to": DUR, "role": "cta", "px": 56, "box": [142, 266, 610, 68]},
    ],
    "terms": ["AI slop", "director", "skills"],
}
(HERE / "timeline.json").write_text(json.dumps(tl, indent=1))
print("shots", shots); print("cues", cues)
