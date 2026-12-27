#!/usr/bin/env bash
# Assemble the crossover parody from manifest.json: shots -> beats -> captions + mix -> QC.
#
#   scripts/assemble.sh                        draft from real assets   -> renders/review.mp4
#   scripts/assemble.sh --placeholder          draft, synthesising every missing shot and stem
#   scripts/assemble.sh --beat b05             one beat, silent, no captions -> renders/b05_*.mp4
#   scripts/assemble.sh --final [--allow-todo] master quality           -> renders/crossover-parody-01.mp4
#   options: --no-qc   skip the QC pass
#
# Shot source order: "hf" (HyperFrames project) > raw/<shot>.mp4 > keyframes/<shot>.png > placeholder.
# HyperFrames hook: set a shot's "hf" in manifest.json to {"project": "<folder at repo root>", "start": 0, "end": 3}.
# Drafts render that span with tools/hf_render.sh; --final uses its master in videos/<project>.mp4.
# Needs: bash 4.4+, ffmpeg with libass, python3 (numpy and pillow for QC), fonts named in captionStyles.
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ROOT="$(cd "$HERE/../.." && pwd)"
MANIFEST="$HERE/manifest.json"
WORK="$HERE/renders/.work"
MODE=draft PLACEHOLDER=0 ALLOW_TODO=0 QC=1 BEAT=""

die() { echo "ERROR: $*" >&2; exit 1; }
ff() { ffmpeg -hide_banner -loglevel error -nostdin -y "$@"; }

while [[ $# -gt 0 ]]; do
  case "$1" in
    --placeholder) PLACEHOLDER=1 ;;
    --final) MODE=final ;;
    --allow-todo) ALLOW_TODO=1 ;;
    --no-qc) QC=0 ;;
    --beat) BEAT="${2:?--beat needs a scene id such as b05}"; shift ;;
    -h|--help) sed -n '2,15p' "${BASH_SOURCE[0]}"; exit 0 ;;
    *) die "unknown option $1 (see --help)" ;;
  esac
  shift
done
for tool in ffmpeg ffprobe python3; do command -v "$tool" >/dev/null || die "$tool is not installed"; done
[[ $MODE == final && $PLACEHOLDER == 1 ]] && die "--final cannot use --placeholder"

rm -rf "$WORK"; mkdir -p "$WORK"
python3 "$ROOT/.claude/skills/video-director/scripts/check_timeline.py" "$MANIFEST" || die "manifest.json failed the timeline check"

# ---------------------------------------------------------------- plan: manifest.json -> shots.tsv, *.ass, mix.args
python3 - "$HERE" "$ROOT" "$WORK" "$MODE" "$PLACEHOLDER" "$ALLOW_TODO" "$BEAT" <<'PY'
import json, sys
from pathlib import Path

here, root, work = map(Path, sys.argv[1:4])
mode, placeholder, allow_todo, only = sys.argv[4], sys.argv[5] == "1", sys.argv[6] == "1", sys.argv[7]
M = json.loads((here / "manifest.json").read_text(encoding="utf-8"))
W, H, FPS, DUR = (M["meta"][k] for k in ("w", "h", "fps", "dur"))
errors, missing = [], []
fr = lambda t: round(t * FPS)

todo = [t["id"] for t in M.get("todoApproval", [])]
todo += [c["id"] for c in M["captions"] + M["texts"] if c.get("status") == "TODO_APPROVAL"]
if todo and mode == "final" and not allow_todo:
    sys.exit(f"ERROR: {len(todo)} items are still TODO_APPROVAL ({', '.join(todo)}).\n"
             "Resolve them in manifest.json, or pass --allow-todo.")
if todo:
    print(f"note: {len(todo)} TODO_APPROVAL items open in manifest.json")

# ---- structure
end = 0.0
for sc in M["scenes"]:
    if fr(sc["start"]) != fr(end): errors.append(f"{sc['id']} starts at {sc['start']}, expected {end}")
    if abs(sc["end"] - sc["start"] - sc["duration"]) > 1e-3: errors.append(f"{sc['id']}: duration does not match start/end")
    if sc["frames"] != [fr(sc["start"]), fr(sc["end"])]: errors.append(f"{sc['id']}: frames do not match start/end")
    t = sc["start"]
    for s in sc["shots"]:
        if fr(s["start"]) != fr(t): errors.append(f"{s['id']} starts at {s['start']}, expected {t}")
        t = s["end"]
    if fr(t) != fr(sc["end"]): errors.append(f"{sc['id']}: shots end at {t}, scene ends at {sc['end']}")
    end = sc["end"]
if fr(end) != M["meta"]["frames"]: errors.append(f"timeline is {fr(end)} frames, meta.frames is {M['meta']['frames']}")
if only and only not in [sc["id"] for sc in M["scenes"]]: errors.append(f"--beat {only}: no such scene")
sx, sy, sw, sh = M["safeZone"]["box"]
for sc in M["scenes"]:
    for name in ("captionBoxes", "hookBoxes"):
        for lang, (x, y, w, h) in sc.get(name, {}).items():
            if x < sx or y < sy or x + w > sx + sw or y + h > sy + sh:
                errors.append(f"{sc['id']} {name}.{lang} leaves the safe zone")

# ---- shots
def steps(kind, t0, n, rising):
    """Blur that ramps over n frames, as frame-accurate enable windows."""
    out = []
    for i in range(n):
        k = (i + 1 if rising else n - i) / n
        a, b = t0 + (i - 0.5) / FPS, t0 + (i + 0.5) / FPS
        f = f"dblur=angle=0:radius={170 * k * k:.1f}" if kind == "whip_blur" else f"gblur=sigma={34 * k * k:.1f}"
        out.append(f"{f}:enable='between(t,{a:.4f},{b:.4f})'")
    return out

def shake(sk, s):
    amp, hz = sk["ampPx"], sk["hz"]
    t0 = (sk["at"] if sk.get("at") is not None else s["start"]) - s["start"]
    d = sk["dur"] if sk.get("dur") is not None else s["end"] - s["start"]
    if hz * 1.13 * 1.7 >= FPS / 2: errors.append(f"{s['id']}: shake hz {hz} aliases at {FPS} fps; keep it at 7.5 or below for 30 fps")
    gate = f"between(t,{t0:.4f},{t0 + d:.4f})"
    env = f"{gate}*exp(-4*(t-{t0:.4f})/{d:.4f})" if sk["type"] == "impact" else f"{gate}*min(1,(t-{t0:.4f})/0.4)"
    wave = lambda f, p: f"(sin(2*PI*{hz * f:.3f}*t+{p})+0.5*sin(2*PI*{hz * f * 1.7:.3f}*t+{p * 2}))/1.5"
    big_w = W + 2 * amp; big_h = -(-big_w * H // W); big_h += big_h % 2
    return [f"scale={big_w}:{big_h}:flags=bicubic",
            f"crop={W}:{H}:x='(iw-ow)/2+{amp}*{env}*{wave(1, 0.9)}':y='(ih-oh)/2+{amp}*{env}*{wave(1.13, 2.1)}'"]

PALETTE = ["0x24405e:0x7fa6c9", "0xd98f4a:0x5a2d1a", "0x20303a:0x4f8f86", "0xc9b48a:0x74603c", "0x3a2350:0x9a5f9e", "0xb5483a:0x3d1414"]
rows = []
scenes = M["scenes"]
idx = 0
for si, sc in enumerate(scenes):
    prev_tr = scenes[si - 1].get("transitionOut") if si else None
    next_tr = sc.get("transitionOut")
    for k, s in enumerate(sc["shots"]):
        idx += 1
        if only and sc["id"] != only: continue
        n = fr(s["end"]) - fr(s["start"]); secs = n / FPS
        hf, raw, key = s.get("hf"), here / s["raw"], here / s["keyframe"]
        still = False
        if hf:
            kind, src, start = "hf", hf["project"], hf["start"]
            if "/" in src or not (root / src / "index.html").is_file():
                errors.append(f"{s['id']}: hf.project must be a HyperFrames folder at the repo root, got '{src}'")
            if hf["end"] - hf["start"] < secs - 0.5 / FPS:
                errors.append(f"{s['id']}: hf span is shorter than the {secs:.2f} s shot")
        elif raw.is_file(): kind, src, start = "video", str(raw), s.get("rawIn", 0)
        elif key.is_file(): kind, src, start, still = "still", str(key), 0, True
        elif placeholder:
            c0, c1 = PALETTE[idx % len(PALETTE)].split(":")
            kind, start, still = "lavfi", 0, True
            src = f"gradients=s={W}x{H}:r={FPS}:d={secs + 1:.3f}:c0={c0}:c1={c1}:x0=0:y0=0:x1={W}:y1={H}:speed=0.01"
        else:
            missing.append(f"{s['raw']} (or {s['keyframe']})"); continue
        vf = [f"fps={FPS}"]
        if kind == "lavfi":
            vf += ["drawgrid=w=180:h=180:t=3:c=white@0.25",
                   f"drawbox=x=200:y=700:w=620:h=300:c=0x0F0F0F@0.75:t=fill",
                   f"drawtext=font='Liberation Sans':text='{s['id']}':x=510-tw/2:y=770:fontsize=84:fontcolor=white",
                   f"drawtext=font='Liberation Sans':text='placeholder shot':x=510-tw/2:y=890:fontsize=44:fontcolor=white"]
        else:
            vf += [f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos", f"crop={W}:{H}"]
        if still:  # real footage and HyperFrames shots carry their own camera move
            z0, z1 = s["camera"]["stillPush"]
            vf += [f"scale={2 * W}:{2 * H}",
                   f"zoompan=z='{z0}+({z1 - z0:.4f})*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s={W}x{H}:fps={FPS}"]
        vf += ["setsar=1", "format=yuv420p"]
        if s.get("shake"): vf += shake(s["shake"], s)
        if k == 0 and prev_tr and prev_tr["type"] in ("whip_blur", "focus_blur"):
            vf += steps(prev_tr["type"], 0.0, max(1, fr(prev_tr["dur"] / 2)), False)
        if k == len(sc["shots"]) - 1 and next_tr and next_tr["type"] in ("whip_blur", "focus_blur"):
            m = max(1, fr(next_tr["dur"] / 2)); vf += steps(next_tr["type"], (n - m) / FPS, m, True)
        if s.get("flash"): vf.append(f"fade=t=in:st=0:d={s['flash']['dur']}:color={s['flash']['color']}")
        vf += ["tpad=stop_mode=clone:stop_duration=60", "format=yuv420p"]
        rows.append("\t".join([sc["id"], s["id"], kind, str(start), str(hf["end"] if hf else 0), str(n), src, ",".join(vf)]))
    if next_tr and next_tr["type"] not in ("cut", "whip_blur", "focus_blur"):
        errors.append(f"{sc['id']}: unknown transition '{next_tr['type']}'")

# ---- captions: one .ass to burn, plus one per language for the safe-zone check
def tc(t):
    cs = round(t * 100); return f"{cs // 360000}:{cs // 6000 % 60:02d}:{cs // 100 % 60:02d}.{cs % 100:02d}"
def color(c): return f"&H00{c[5:7]}{c[3:5]}{c[1:3]}".upper()
st = M["captionStyles"]
boxes = {sc["id"]: sc for sc in scenes}
head = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "WrapStyle: 0", "ScaledBorderAndShadow: yes", "",
        "[V4+ Styles]", "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, "
        "Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding"]
for lang, v in st.items():
    head.append(f"Style: {lang},{v['font']},{v['px']},{color(v['color'])},{color(v['color'])},{color(v['outline'])},&H00000000,-1,0,0,0,100,100,0,0,1,{v['outlinePx']},0,5,0,0,0,1")
head += ["", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
lines, windows, cards = {l: [] for l in st}, [], []
PAD = 24  # wrap inside the box, so the outline never touches its edge
for t in M["texts"]:  # one card behind the hook, covering both languages
    b = list(boxes[t["scene"]]["hookBoxes"].values()); card = M["hookCard"]; r = card["radius"]
    x0, y0 = min(v[0] for v in b), min(v[1] for v in b); cw = max(v[0] + v[2] for v in b) - x0; ch = max(v[1] + v[3] for v in b) - y0
    path = (f"m {r} 0 l {cw - r} 0 b {cw} 0 {cw} 0 {cw} {r} l {cw} {ch - r} b {cw} {ch} {cw} {ch} {cw - r} {ch} "
            f"l {r} {ch} b 0 {ch} 0 {ch} 0 {ch - r} l 0 {r} b 0 0 0 0 {r} 0")
    cards.append(f"Dialogue: 0,{tc(t['from'])},{tc(t['to'])},en,,0,0,0,,{{\\an7\\pos({x0},{y0})\\bord0\\1c{color(card['color'])}"
                 f"\\1a&H{round(255 * (1 - card['opacity'])):02X}&\\p1}}{path}")
for c, kind in [(c, "captionBoxes") for c in M["captions"]] + [(t, "hookBoxes") for t in M["texts"]]:
    for lang, v in st.items():
        text = c["text"] if lang == "en" else c["i18n"][lang]
        x, y, w, h = boxes[c["scene"]][kind][lang]
        size = v["hookPx"] if kind == "hookBoxes" else v["px"]
        text = text.replace("\\", "/").replace("{", "(").replace("}", ")").replace("\n", "\\N")
        lines[lang].append(f"Dialogue: 1,{tc(c['from'])},{tc(c['to'])},{lang},,{x + PAD},{W - x - w + PAD},0,,"
                           f"{{\\an5\\pos({x + w / 2:g},{y + h / 2:g})\\fs{size}}}{text}")
        windows.append({"id": c["id"], "lang": lang, "from": c["from"], "to": c["to"], "box": [x, y, w, h]})
write = lambda name, ls: (work / name).write_text("\n".join(head + ls) + "\n", encoding="utf-8")
write("captions.ass", cards + [l for ls in lines.values() for l in ls])
for lang, ls in lines.items(): write(f"check.{lang}.ass", ls)
(work / "windows.json").write_text(json.dumps(windows))
(work / "fonts.txt").write_text("".join(f"{v['font']}\t{v.get('aptPackage', 'fonts-liberation')}\n" for v in st.values()))

# ---- audio: one input per stem and cue, bussed, ducked, gated in the planned silences
SR = M["audio"]["sampleRate"]
inputs, graph, bus = [], [], {"dialogue": [], "music": [], "fx": []}
def add(src, lavfi, at, gain, to, loop=False):
    i = sum(a == "-i" for a in inputs)
    skip = max(0.0, -at); at = max(0.0, at)
    inputs.extend((["-f", "lavfi"] if lavfi else ["-stream_loop", "-1"] if loop else []) + ["-i", src])
    graph.append(f"[{i}:a]aresample={SR},aformat=sample_fmts=fltp:channel_layouts=stereo,atrim=start={skip:.4f},asetpts=PTS-STARTPTS,"
                 f"volume={gain}dB,adelay={round(at * 1000)}:all=1,apad,atrim=0:{DUR}[a{i}]")
    bus[to].append(f"[a{i}]")
def synth(b, sc):
    if b == "dialogue":
        on = "+".join(f"between(t,{c['from'] - sc['start']:.3f},{c['to'] - sc['start']:.3f})" for c in M["captions"]
                      if c["scene"] == sc["id"] and c["speaker"]) or "0"
        return f"aevalsrc='0.3*sin(2*PI*190*t)*(0.55+0.45*sin(2*PI*4.5*t))*({on})':s={SR}:d={sc['duration']}"
    if b == "sub": return f"aevalsrc='0.9*sin(2*PI*45*t)*exp(-3*t)':s={SR}:d=1.6"
    if b == "foley": return f"anoisesrc=c=pink:a=0.6:r={SR}:d=0.25:seed=7,afade=t=out:d=0.25"
    return f"anoisesrc=c=brown:a=0.4:r={SR}:d={sc['duration']}:seed=7"
if not only:
    for sc in scenes:
        for x in sc["stems"]:
            to = "dialogue" if x["bus"] == "dialogue" else "fx"
            if (here / x["file"]).is_file(): add(str(here / x["file"]), False, x["at"], x["gainDb"], to)
            elif placeholder: add(synth(x["bus"], sc), True, x["at"], x["gainDb"], to)
            else: missing.append(x["file"])
    mu = M["music"]
    if (here / mu["file"]).is_file(): add(str(here / mu["file"]), False, 0, mu["gainDb"], "music", True)
    elif placeholder: add(str(root / mu["placeholderSrc"]), False, 0, mu["gainDb"], "music", True)
    else: missing.append(mu["file"])
    beat_t = {f"{sc['id']}.{k}": t for sc in scenes for k, t in sc["beats"].items()}
    for c in M["sfx"]:
        p = root / c["src"]
        if p.is_file(): add(str(p), False, beat_t[c["at"]] + c["offset"], c["gainDb"], "fx")
        else: errors.append(f"sfx not found: {c['src']}")
if errors or missing:
    for e in errors: print("ERROR", e)
    for m in missing: print("MISSING", m)
    if missing: print("Add these files, or run with --placeholder to synthesise them.")
    sys.exit(1)
(work / "shots.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
if not only:
    for name, pads in bus.items():
        graph.append(f"{''.join(pads)}amix=inputs={len(pads)}:normalize=0:duration=longest[{name}]")
    # planned silences: 40 ms ramps, everything except the dialogue drops out
    gate = "*".join(f"(1-clip(min((t-{s['from'] - 0.04:.3f})/0.04,({s['to']:.3f}-t)/0.005),0,1))" for s in M["silences"]) or "1"
    graph += ["[dialogue]asplit=2[dlg][key]"]
    graph += ["[music][key]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=350[bed]"] if mu["duckUnderDialogue"] \
        else ["[key]anullsink", "[music]anull[bed]"]
    graph += [f"[bed][fx]amix=inputs=2:normalize=0,asetnsamples=n=240,volume='{gate}':eval=frame[under]",
              f"[under][dlg]amix=inputs=2:normalize=0,alimiter=limit=0.89:level=0,afade=t=in:d=0.02,afade=t=out:st={DUR - 0.12:.3f}:d=0.12[out]"]
    args = inputs + ["-filter_complex", ";".join(graph), "-map", "[out]", "-t", str(DUR), "-ar", str(SR), "-c:a", "pcm_s24le"]
    (work / "mix.args").write_bytes(b"\0".join(a.encode() for a in args) + b"\0")
cfg = {"FPS": FPS, "DUR": DUR, "FRAMES": M["meta"]["frames"], "W": W, "H": H, "LUFS": M["audio"]["lufs"], "TP": M["audio"]["truePeakDb"],
       "LRA": M["audio"]["lra"], "SR": SR, "OUT": M["outputs"][mode], "MIX": M["outputs"]["mix"]}
(work / "config.sh").write_text("".join(f"{k}={v}\n" for k, v in cfg.items()))
(work / "beats.tsv").write_text("".join(f"{sc['id']}\t{sc['render']}\n" for sc in scenes if not only or sc["id"] == only))
PY
# shellcheck disable=SC1091
source "$WORK/config.sh"

if command -v fc-match >/dev/null; then
  while IFS=$'\t' read -r font pkg; do
    [[ "$(fc-match -f '%{family}' "$font")" == *"$font"* ]] || die "caption font '$font' is not installed (Debian/Ubuntu: apt-get install $pkg)"
  done < "$WORK/fonts.txt"
fi

if [[ $MODE == final ]]; then VENC=(-c:v libx264 -preset slow -crf 16); IENC=(-c:v libx264 -preset fast -crf 10)
else VENC=(-c:v libx264 -preset veryfast -crf 22); IENC=(-c:v libx264 -preset ultrafast -crf 14); fi

# ---------------------------------------------------------------- HyperFrames hook
hf_clip() { # project start end -> prints the rendered file and the in-point inside it
  local p="$1" a="$2" b="$3" out
  if [[ $MODE == final ]]; then
    out="$ROOT/videos/$p.mp4"; mkdir -p "$ROOT/videos"
    if [[ ! -f $out || -n "$(find "$ROOT/$p" -type f ! -name '*.mp4' -newer "$out" -print -quit)" ]]; then "$ROOT/tools/hf_render.sh" "$p" --final >&2; fi
    printf '%s\t%s\n' "$out" "$a"
  else
    out="$ROOT/$p/review-$a-$b.mp4"
    if [[ ! -f $out || -n "$(find "$ROOT/$p" -type f ! -name '*.mp4' -newer "$out" -print -quit)" ]]; then "$ROOT/tools/hf_render.sh" "$p" "$a" "$b" >&2; fi
    printf '%s\t0\n' "$out"
  fi
}

# ---------------------------------------------------------------- shots -> beats (cuts, shake, flash, blur)
JOBS="$(nproc 2>/dev/null || echo 4)"; pids=()
render_shot() { # id frames vf input-args...
  local id="$1" frames="$2" vf="$3" got; shift 3
  ff "$@" -an -vf "$vf" -frames:v "$frames" "${IENC[@]}" -pix_fmt yuv420p -video_track_timescale 15360 "$WORK/$id.mp4"
  got="$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 "$WORK/$id.mp4")"
  [[ "${got%%,*}" == "$frames" ]] || die "$id has $got frames, expected $frames"
}
while IFS=$'\t' read -r scene id kind start stop frames src vf <&3; do
  case "$kind" in
    hf) clip="$(hf_clip "$src" "$start" "$stop")"; IFS=$'\t' read -r src start <<<"$clip"
        [[ -f $src ]] || die "HyperFrames did not produce $src"
        in=(-ss "$start" -i "$src") ;;
    video) in=(-ss "$start" -i "$src") ;;
    still) in=(-loop 1 -framerate "$FPS" -i "$src") ;;
    lavfi) in=(-f lavfi -i "$src") ;;
  esac
  echo "shot $id ($kind, $frames frames)"
  while (( $(jobs -rp | wc -l) >= JOBS )); do wait -n || die "a shot failed to render"; done
  render_shot "$id" "$frames" "$vf" "${in[@]}" & pids+=($!)
  echo "file '$id.mp4'" >> "$WORK/$scene.txt"
done 3< "$WORK/shots.tsv"
for pid in "${pids[@]}"; do wait "$pid" || die "a shot failed to render"; done
while IFS=$'\t' read -r scene render <&3; do
  ff -f concat -safe 0 -i "$WORK/$scene.txt" -c copy "$HERE/$render"
  cat "$WORK/$scene.txt" >> "$WORK/all.txt"; wrote="$HERE/$render"
done 3< "$WORK/beats.tsv"
if [[ -n $BEAT ]]; then echo "wrote $wrote"; exit 0; fi

# ---------------------------------------------------------------- audio: mix, then two-pass loudnorm
echo "audio mix"
mapfile -d '' -t MIX_ARGS < "$WORK/mix.args"
ff "${MIX_ARGS[@]}" "$WORK/premix.wav"
LN="loudnorm=I=$LUFS:TP=$TP:LRA=$LRA"
ffmpeg -hide_banner -nostdin -i "$WORK/premix.wav" -af "$LN:print_format=json" -f null - 2> "$WORK/loudnorm.log"
MEASURED="$(python3 - "$WORK/loudnorm.log" <<'PY'
import json, sys
s = open(sys.argv[1], encoding="utf-8", errors="replace").read()
j = json.loads(s[s.rindex("{"):s.rindex("}") + 1])
print(f"measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}")
PY
)"
ff -i "$WORK/premix.wav" -af "$LN:$MEASURED:linear=true" -ar "$SR" -c:a pcm_s16le "$HERE/$MIX"

# ---------------------------------------------------------------- burn captions, mux
echo "captions + mux"
( cd "$WORK" && ff -f concat -safe 0 -i all.txt -i "$HERE/$MIX" -vf "ass=captions.ass,format=yuv420p" -map 0:v -map 1:a \
    -frames:v "$FRAMES" "${VENC[@]}" -r "$FPS" -c:a aac -b:a 192k -ar "$SR" -t "$DUR" -movflags +faststart "$HERE/$OUT" )
echo "wrote $HERE/$OUT"
[[ $QC == 1 ]] || exit 0

# ---------------------------------------------------------------- QC
fail=0
got="$(ffprobe -v error -count_packets -select_streams v -show_entries stream=width,height,nb_read_packets -of csv=p=0 "$HERE/$OUT")"
if [[ $got == "$W,$H,$FRAMES" ]]; then echo "PASS frames: $got"; else echo "FAIL frames: got $got, expected $W,$H,$FRAMES"; fail=1; fi

# Rendered caption pixels against each beat's boxes (catches overflow after a text change).
# The slow measurements run side by side; their reports print in order below.
python3 "$ROOT/.claude/skills/video-director/scripts/qa_video.py" "$HERE/$OUT" --out "$HERE/qc" --beats "$MANIFEST" > "$WORK/qa.log" 2>&1 & qa_pid=$!
LOOK="$HOME/.claude/skills/motionmaxxing/scripts/look.py"
[[ -f $LOOK ]] || LOOK="$ROOT/.agents/skills/motionmaxxing/scripts/look.py"
look_pid=""
if [[ -f $LOOK ]]; then
  python3 "$LOOK" "$HERE/$OUT" --out "$HERE/qc/look" --expect "$DUR" --expect-audio --strict > "$WORK/look.log" 2>&1 & look_pid=$!
fi
for ass in "$WORK"/check.*.ass; do
  ( cd "$WORK" && ffmpeg -hide_banner -nostdin -f lavfi -i "color=black:s=${W}x${H}:r=5:d=$DUR" -vf "ass=$(basename "$ass"),bbox=min_val=40" -f null - 2> "${ass%.ass}.log" )
done
python3 - "$WORK" "$HERE/qc/captions.json" <<'PY' || fail=1
import json, re, sys
from pathlib import Path
work = Path(sys.argv[1]); out = []; bad = 0
wins = json.loads((work / "windows.json").read_text())
logs = {l: [(float(m[1]), *map(int, m.groups()[1:])) for m in re.finditer(
        r"pts_time:([\d.]+) x1:(\d+) x2:(\d+) y1:(\d+) y2:(\d+)", (work / f"check.{l}.log").read_text(errors="replace"))]
        for l in {w["lang"] for w in wins}}
for w in wins:
    hits = [h for h in logs[w["lang"]] if w["from"] + 0.05 < h[0] < w["to"] - 0.05]
    x, y, bw, bh = w["box"]
    ink = [min(h[1] for h in hits), min(h[3] for h in hits), max(h[2] for h in hits), max(h[4] for h in hits)] if hits else None
    ok = bool(ink) and ink[0] >= x and ink[1] >= y and ink[2] < x + bw and ink[3] < y + bh
    bad += not ok; out.append({**w, "ink_x1y1x2y2": ink, "ok": ok})
    if not ok: print(f"FAIL caption {w['id']}.{w['lang']}: ink {ink} outside box {w['box']}")
Path(sys.argv[2]).write_text(json.dumps(out, indent=1))
print(f"{'FAIL' if bad else 'PASS'} captions: {len(out) - bad}/{len(out)} inside their boxes")
sys.exit(bool(bad))
PY
wait "$qa_pid" || fail=1
cat "$WORK/qa.log"
if [[ -n $look_pid ]]; then wait "$look_pid" || fail=1; cat "$WORK/look.log"; fi
if [[ $fail == 0 ]]; then echo "QC passed"; else echo "QC found failures: see $HERE/qc"; exit 1; fi
