# Director's Cut — beat-for-beat structural match (option 1)

**What this is:** an original Shichi.AI video built on the *measured timing grid* of a reference TikTok
(skill.stack.store, "Tutorial 1 · Claude Motion Graphics skill", 2 min). We keep its rhythm, and nothing else:
- **Kept from the reference:** the 46 sentence slots (start times and lengths), the cut times, the chapter shape, and where the sound hits and silences fall.
- **Ours:** every word, the characters (the Dev and Quill), the 3D studio, the gum footage, the facts, the colours and the voice (Will).
- **Not taken:** their character, art, script lines, voice, music, the person they promote, and their claims (500 users, 75 %, six versions).

**Idea (one sentence):** the prompt never made our videos, four free skill files did, and the viewer leaves knowing exactly what each one does.
**Hook (0–3 s, sound off):** the gum footage at frame 0, with "Stop asking for the prompt" at 88 px. The CTA is waived to the end card, as in v2.
**Terms:** Claude skills · skill file · AI slop · director
**Spec:** 1080×1920, 30 fps, about 120 s. The clock is the voice, with each line placed at the reference slot's start time and time-fitted to the slot's length (tempo clamped to 0.85–1.30).

## How the match is measured (the test)
The reference timings are in `reference/` (cuts, word timings, onsets; measurements only, no reference media in the repo). After rendering, `qa_video.py --beats timeline.json` checks our cuts against the planned cut list, which is the reference's. The score is:
1. **Cut error:** the median and maximum distance in frames between our cuts and the reference cuts (target: within 1 frame, ≤ 3 after the audio re-fit).
2. **Line start error:** our voiced line starts versus the reference segment starts (target ≤ 0.1 s).
3. **Sound hits:** our loudest non-voice hits on the reference's loudest onsets (6.3, 13.8, 15.3, 28.3, 60.6, 64.0, 83.7, 101.1 s), and silences in the same slots.
4. **Motion:** our mean frame-to-frame change against the reference's measured 6.4 (their screen region).

## Structures considered
1. **Beat-for-beat on their grid (chosen):** the brief is the test, and it gives an objective score.
2. Same chapters, freely timed. Rejected: it can't be scored against the reference.
3. A reverse cut (their beats, our story told backwards). Rejected: it's clever, but it scores the gimmick, not the skills.

## Chapters
- **0–15 s · A · Hook: the question:** Full-screen gum footage at frame 0 with the hook slammed word by word; 'WRONG' slam on ink; the terminal prompt; the slop monitor and a SLOP stamp
- **15–40 s · B · The directors:** Quill drops in with the clapper; four skill cards land on the desk; a monitor showing this very video (recursion); a 23,573-star counter that stops before its label appears; the guide title card
- **40–62 s · C · No magic prompt:** A scale jump: desk → monitor → inside the gum footage; the GitHub/open-source shot; the rule pages stack up
- **62–77 s · D · The crew in a file:** One long take: Quill orbits four floating files while the crew roles land one by one on the beat words
- **77–96 s · E · The notes nobody sees:** Fast note cards slam on the measured cuts (our real notes: chewing gum not gun, quieter whoosh, timeline up 80 px); the gum video's three renders side by side
- **96–111 s · F · Framework + you:** The four files lock into a frame around the monitor; the Dev steps into the empty slot ('the rest is you')
- **111–124 s · G · CTA:** Comment-box card types DIRECTOR, then TUTORIAL; end hold

## Beat map (reference slot → our line → reference cuts inside the slot)
| # | slot (s) | their words | our line | reference cuts in slot |
|---|---|---|---|---|
| 0 | 0.00–5.02 | 10 | I made this chewing gum video with Claude. You're wondering one thing. | 0.10, 0.30, 0.40, 0.53, 2.70 |
| 1 | 5.52–6.22 | 3 | What's the prompt? | 6.87 |
| 2 | 7.18–10.68 | 9 | Wrong question. Claude didn't make this alone. Not even close. | 6.97, 7.10, 7.87, 7.97, 10.97 |
| 3 | 11.34–14.66 | 11 | Type make a cool motion video, and Claude hands you slop. | 13.30, 13.43 |
| 4 | 15.26–15.68 | 2 | The fix? | 15.10 |
| 5 | 16.20–16.76 | 2 | Four directors. | 16.10 |
| 6 | 17.36–20.38 | 9 | Four free skill files, each written by a different person, | 17.20, 18.70 |
| 7 | 20.38–21.88 | 4 | loaded straight into Claude. | 20.30 |
| 8 | 22.54–24.46 | 4 | Same Claude. Better direction. | 24.53 |
| 9 | 24.96–26.72 | 7 | This exact video, the one playing now? | 24.73 |
| 10 | 27.10–29.44 | 7 | Built with those same four skills, which means | 28.40 |
| 11 | 29.44–32.38 | 9 | you can build at this level, and the skills cost nothing. | 32.13, 32.37 |
| 12 | 32.68–34.84 | 6 | One has twenty-three thousand GitHub stars. | 32.47 |
| 13 | 35.24–35.90 | 3 | And this breakdown? | 35.57 |
| 14 | 36.28–37.74 | 4 | It's your step-by-step guide. | 37.80, 37.90, 38.00 |
| 15 | 38.36–39.54 | 3 | Let's open it. | 39.73 |
| 16 | 40.10–42.84 | 9 | But first, one thing nobody puts in the tutorial, | 39.87, 39.97, 40.67, 40.90 |
| 17 | 42.94–45.72 | 9 | because skip it, and none of this will work. | 42.90, 43.00 |
| 18 | 46.18–47.88 | 5 | A prompt can't direct anything. | — |
| 19 | 48.34–49.12 | 3 | It never could. | — |
| 20 | 49.56–52.26 | 8 | And no, I'm not selling you a course. | 49.43 |
| 21 | 52.78–55.36 | 10 | Every skill here is open source, on GitHub, right now. | — |
| 22 | 55.74–58.32 | 8 | What you get is better: the rules themselves. | 55.50, 55.67 |
| 23 | 58.32–60.82 | 7 | And each file is more than instructions. | 58.57, 58.70 |
| 24 | 61.26–64.76 | 11 | It's a checklist Claude must pass before I see a frame. | — |
| 25 | 65.52–67.46 | 7 | About one hundred kilobytes that teach Claude | — |
| 26 | 67.46–70.08 | 7 | to plan, design and check like a crew. | — |
| 27 | 70.86–73.88 | 4 | Treatment, timeline, facts, look, | — |
| 28 | 74.18–76.82 | 6 | captions, voice, sound, and the final measure. | — |
| 29 | 77.24–80.32 | 9 | Not one prompt. Four specialists in four small files. | 76.97, 80.50 |
| 30 | 80.82–82.36 | 6 | Here's what the video doesn't show you. | 80.67 |
| 31 | 82.60–85.36 | 7 | Every note I gave Claude made it better. | 82.43, 85.33, 85.43 |
| 32 | 85.78–88.56 | 6 | Each draft, each check, each redo. | 86.87, 86.97, 87.87, 87.97 |
| 33 | 89.06–90.98 | 5 | This gum video alone? Three renders. | 88.87 |
| 34 | 91.62–92.58 | 3 | Chewing gum, not gun. | — |
| 35 | 93.06–93.94 | 3 | Quieter whip-pan whoosh. | — |
| 36 | 94.28–95.88 | 6 | Move the timeline up eighty pixels. | — |
| 37 | 96.52–98.72 | 8 | Now those notes live inside the skills. | 96.27, 96.40 |
| 38 | 99.22–100.50 | 5 | The skills are the system. | — |
| 39 | 100.96–103.06 | 7 | They handle most of the video. | — |
| 40 | 103.46–105.56 | 5 | The rest is you. | — |
| 41 | 105.94–108.26 | 6 | Your topic. Your eye. Your feedback. | — |
| 42 | 108.66–110.90 | 10 | Four authors already solved the hard part for you. | 108.53 |
| 43 | 111.44–113.00 | 5 | Comment DIRECTOR for the links. | — |
| 44 | 113.00–116.50 | 9 | Comment TUTORIAL, and I'll make part two next. | — |
| 45 | 117.14–118.40 | 5 | Or read the description. | 119.83 |

## Dials
- **Clock:** voice, fitted to the reference slots.
- **Continuity:** cut on the reference cuts, with one long take (D) where they hold.
- **Register:** kinetic, 30 fps.
- **Accent:** `#00E5FF`, meaning "a skill is directing". The slop specimen is the only place AI tells appear.
- **Type:** Montserrat 800/900 for the slams, JetBrains Mono for file names.
- **unslop pass:** on all overlays.

## Sound plan
- **Bed:** `tech_pulse`.
- **Hits:** the existing Foley (sub impact, clapper, tactile pop, whoosh, key click, laser zap) placed on the reference's loudest onsets.
- **Silences:** gated in the reference's silence slots that fall between our lines.
- **Voice:** Will, eleven_v4. 46 new lines, about 1,750 characters.

## Risks
- **Length:** 2 minutes is long for our account. The test is structural, so we can post it or keep it private.
- **Time-fitting:** a few short lines may sound slightly stretched at the tempo clamp edges. Those slots stay a little early or late, and the report will show them.
- **Build size:** this is the largest build so far (7 chapters). The draft renders for roughly 15–20 min.
