# There's no magic prompt (working title)

Shichi.AI's own take on the "the prompt isn't the secret, the director is" format. The reference TikTok (2 min, a pixel detective promoting a paid-looking motion-graphics skill, filmed off a laptop screen) gives us only the *question*. Our answer, characters, set, script and proof are our own. We copy none of its characters, shots, lines or look.

**Idea (one sentence):** The same one-line prompt gives AI slop, until Claude gets four free skill files as its director, and then the same frame turns into our real gum video. So the viewer learns that the secret is skills, not a prompt.
**Promise (≤ 7 words, on screen by 3 s):** "Stop asking for the prompt."
**Hook (0–3 s, sound off):** "Stop asking for / the prompt." at 88 px, with a dark pill at y 420. The Dev is already typing a prompt into a terminal on screen at frame 0. CTA: none in the hook; it returns at the end: `Comment "DIRECTOR"`.
**Terms (said and shown):** Claude skills · skill file · AI slop
**Audience · channel · how it's watched:** creators curious about AI video · TikTok @shichi.ai · phone, muted autoplay first
**Spec:** 1080×1920, 30 fps, about 40 s (≈1200 frames), voice clock. Deliverables: MP4, description, cover title.

## Benchmark
- **Pixar's "Luxo Jr."**: learn how one prop can be the whole character, and how a held beat makes it feel alive. Don't take the lamp or its gags.
- **Apple "Shot on iPhone" before/after spots**: learn the same frame, two outcomes, and nothing but the change. Don't take the typography or the product.
- Rejected as a benchmark: the reference TikTok itself. It's the cliché for this exact topic: a detective director, a voxel desk, and red kinetic type on black.

## Structures considered
1. **Before → after morph (chosen).** One monitor stays centre-frame the whole film. It starts as a slop render, and each skill file that slots in fixes one layer of it, until it *becomes* the real gum shot.
2. Director's soundstage journey: the camera dollies past four departments (script, design, render, QA), each run by a skill. Rejected: four rooms means four builds, and it explains without showing a result.
3. Countdown list 4 → 1 with a reveal. Rejected: a list with no transformation is a slideshow, and it gives away the payoff at the start.
**Chosen: 1.** The topic *is* a transformation, so the film should be one: same prompt, same AI, different director.

## Dials
- **Clock:** voice (Will, eleven_v4); reveals land on the words that mean them.
- **Continuity:** morph chain around one constant, with one hard cut (to the real gum footage) for the payoff.
- **Register:** editorial, 30 fps. The motion is restrained and the accent is saved for the skill cards.
- **Text policy:** in-world captions plus the narrated subtitles. Each skill card names itself once.
- **Constant the eye holds:** the monitor in the middle of a dark director's stage, with the Dev at the desk and Quill above it.
- **Accent:** `#00E5FF` cyan means "a skill is directing". It's used only on skill cards and checkmarks.
- **Slop palette:** purple-pink gradients, emoji badges and glows appear only inside the "before" render, on purpose, as the specimen.
- **Type roles:** Montserrat 800/900 for the hook, CTA and captions; JetBrains Mono for skill file names; nothing else.
- **unslop pass:** applies to all of *our* chrome. The slop specimen is the only place AI tells are allowed.

## Arc
- **Hook (0–3 s):** the Dev types `make a cool motion video` and hits enter. The monitor fills with a slop render: a purple gradient, "✨ NEW" badges, a floating glow blob and centred gradient text. The banner reads "Stop asking for the prompt."
- **Turn at about 9 s:** "It's not the prompt. It's the director." Quill drops in with a clapperboard and the slop render freezes.
- **Build (≈ 12–30 s):** four skill cards slot into Quill's back like cartridges, one per line, and each visibly fixes one layer of the monitor:
  1. `video-director` → a beat timeline and a FACTS list appear, and the chaotic layout snaps to a grid.
  2. `unslop` → the emoji badges, glows and gradient text are stripped off; the type becomes quiet.
  3. `hyperframes` → the flat placeholder turns into real 3D (the gum scene's wireframe).
  4. `motionmaxxing` → a QA strip runs across the screen and green checks land.
- **Hero moment = payoff at about 31 s:** the monitor's frame dissolves outward and the real gum macro shot (from our posted gum video) fills the whole phone screen: the payoff cut.
- **Arc quantity:** skills loaded 0 → 1 → 2 → 3 → 4; slop tells on the monitor 6 → 4 → 1 → 0.
- **Ending answers the opening by doing it right the second time.** The Dev types the *same* prompt, and this time the result is ours. Then the CTA: `Comment "DIRECTOR"` and I'll send the four free skills.
- **Actions that must be seen:** typing the prompt, the slop appearing, Quill catching each card, each fix happening on the monitor (not just a label), and the monitor becoming full screen.
- **Cast:**
  - DEV: the low-poly host from `characters/lowpoly` (side-part hair, Shichi.AI tee), at the desk on the left, typing and reacting.
  - QUILL: the white bot, floating on the right, the "director", with a clapperboard prop.
  - Both are original characters.
- **Missing inputs:** no track, so the bed is the existing `tech_pulse` loop. The VO timings are ESTIMATED until it's voiced. The real gum footage comes from our own render (`videos/gum-myth.mp4`), so nothing is invented.

## Beat sheet (VO ESTIMATED at about 2.6 words/s; times shift once the VO is real)
| # | t | What happens | Reads | Cued to | Camera | Transition out | Sound | Guard |
|---|---|---|---|---|---|---|---|---|
| 1 | 0–3.5 | Dev types the prompt; the monitor fills with slop | hook banner → slop | L1 "prompt" | slow push to the monitor | the slop freezes on "slop" | keys, a cheesy whoosh | no logo reveal; banner at full opacity from frame 0 |
| 2 | 3.5–9 | Close on the slop: emoji badges and glows pulse | "AI slop" term | L2 "slop" | macro on the monitor | pull back as Quill enters | soft thud | the slop is the specimen only; our chrome stays clean |
| 3 | 9–12 | Quill drops in, clap! | "director" | L3 "director" | settle wide | match on the clapper | clapper clack (new SFX) | one overshoot, here only |
| 4 | 12–16.5 | Card 1 `video-director` → grid and timeline | file name, then the grid | L4 | Quill → monitor | the card's path leads the eye | servo + tick | show the layout snapping, not just a badge |
| 5 | 16.5–21 | Card 2 `unslop` → the tells peel away | badges vanish | L5 | monitor | — | peel/snap | at least one second held after the strip |
| 6 | 21–25.5 | Card 3 `hyperframes` → flat to 3D wireframe | wireframe | L6 | slight orbit | — | scan sweep | — |
| 7 | 25.5–30 | Card 4 `motionmaxxing` → QA checks | ✓ ✓ ✓ | L7 | monitor | the monitor scales out | ticks | checks are earned by the QA strip passing |
| 8 | 30–34 | **Hero:** the real gum shot fills the screen | the gum | L8 "different director" | full-screen footage | hard cut back to the desk | silence 0.4 s, then the payoff hit | loudest non-voice hit here |
| 9 | 34–40 | Dev types the same prompt; our result; CTA | CTA ≥ 48 px | L9 "comment" | wide | end hold 1 beat | UI pop | CTA within the safe zone |

## Draft script (Will, eleven_v4; about 96 words ≈ 37–40 s)
1. [excited] Stop asking me for the prompt behind my gum video.
2. Type one prompt, and Claude gives you this. Glowing gradients, emoji badges. AI slop.
3. [confident] The secret isn't the prompt. It's the director.
4. Video-director plans every beat, and makes every fact carry a source.
5. Unslop strips the AI look off every label.
6. HyperFrames turns Three.js code into real frames.
7. And motionmaxxing checks every render before I see it.
8. Same Claude. Different director.
9. Comment DIRECTOR, and I'll send you all four skills. Free.

## Sound plan
- **Source:** the `tech_pulse` bed, ducked under the voice.
- **Silence:** 0.4 s at about 30 s, before the payoff.
- **Loudest non-voice hit:** the payoff, when the gum footage fills the screen.
- **SFX vocabulary:** key clicks (existing), clapper clack (new, v3), servo (existing `qs_servo`), tactile pop (existing), scan sweep (existing).
- **Voice:** Will, as on our other tech videos, sped up to fit.

## Truth
- **On-screen numbers:** none planned. If the "≈ 100 KB of instructions" line is used, it comes from FACTS.md.
- **Illustrative:** the slop specimen is our own made-up example, not anyone's real video. The QA checks show the real kinds of checks our scripts run.
- **Not claimed:** download counts, follower numbers, "one prompt made it", or the name of anyone else's paid product.

## Risks / least-sure-about
- **Length:** 40 s is long for our current reach (the analytics show the drop at 0:01). The 0–3 s hook carries the film.
- **Hero footage:** the payoff uses frames from our posted gum video as an image-sequence texture. That's real footage and honest, but it needs a seek-safe frame loader.
- **Card-to-fix mapping:** four cards, each with a visible fix, is the most build work. If time is tight, cards 3 and 4 could share one beat.
