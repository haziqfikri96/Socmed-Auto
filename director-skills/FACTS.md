# FACTS — There's no magic prompt

Every claim in the script, on screen or in the description, traces to a row here. Checked 30 Nov 2026 against the installed copies (`.claude/skills/` and `~/.claude/skills/`).

| # | Claim (as worded) | Source | Quoted wording |
|---|---|---|---|
| 1 | "video-director plans every beat" | win4r/video-director `SKILL.md`, Workflow table | "`timeline.json`: every beat named in seconds" |
| 2 | "makes every fact carry a source" | same, principle 11 | "Every number comes from `FACTS.md` (claim, source, quoted wording)" |
| 3 | "Unslop strips the AI look off every label" | heydamir/unslop `SKILL.md` | "Turns vibecoded, AI-looking UI into a designed interface … fixes spacing, color, icons, copy, type …" |
| 4 | "HyperFrames turns Three.js code into real frames" | heygen-com/hyperframes (our renders) | HyperFrames renders HTML compositions to MP4; our scenes are Three.js inside them (every Shichi.AI 3D video) |
| 5 | "motionmaxxing checks every render" | Tejashmakwana/motionmaxxing `SKILL.md` | "reviews its own render honestly with scripted gates (look.py, lint.mjs)" |
| 6 | "all four skills. Free." | the licence files | video-director: MIT · unslop: CC BY 4.0 (credit Damir Sokolovsky) · motionmaxxing: Apache-2.0 (note: it bundles GSAP, whose own licence is not open source) · HyperFrames: Apache 2.0 (HeyGen) |
| 7 | "my gum video" | our posts | "Does swallowed gum really stay for 7 years?" posted on @shichi.ai, Nov 2026 |

## Measured values
- The four `SKILL.md` files total 100,825 bytes (≈ 100 KB), measured with `wc -c` on 30 Nov 2026. This is optional on-screen copy ("100 KB of directing").

## Illustrative (labelled on screen as needed)
- The "before" slop render is our own made-up specimen, not anyone's real video.

## Not claimed
- That one prompt made any of our videos (each took several rounds of notes).
- Star counts, download counts or user numbers for any skill.
- Anything about the reference TikTok's creator or product.
- Note on the word "free": the skills cost nothing, but our pipeline also uses paid ElevenLabs voices. The description will say so.
