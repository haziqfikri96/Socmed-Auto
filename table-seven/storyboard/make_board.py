"""Free storyboard for the Table Seven fix: locked floor plan + keep/redo shot list (no credits)."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
FR = HERE.parent / "assets" / "frames"
F = "/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf"
def font(s, b=False): return ImageFont.truetype(F % ("Bold" if b else "Regular"), s)

BG, INK, MUTE, LINE = (246, 242, 234), (28, 26, 22), (110, 104, 94), (200, 192, 178)
KEEP, REDO = (54, 110, 74), (176, 64, 44)
W, H = 2400, 3000
im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
d.text((80, 60), "Table Seven: locked café layout (free draft, no credits spent)", font=font(56, True), fill=INK)
d.text((80, 135), "One floor plan for every shot. Camera stays on the counter side (180° rule): window wall is always screen-left,", font=font(32), fill=MUTE)
d.text((80, 175), "Walter looks screen-right toward Victor/Mia, Victor looks screen-left toward Walter. Nobody talks into the lens.", font=font(32), fill=MUTE)

# floor plan (top-down)
ox, oy, pw, ph = 80, 260, 900, 900
d.rectangle([ox, oy, ox + pw, oy + ph], outline=INK, width=6)
d.rectangle([ox - 14, oy + 80, ox + 14, oy + 380], fill=(150, 190, 215)); d.text((ox + 24, oy + 90), "WINDOW", font=font(26, True), fill=INK)
d.rectangle([ox - 14, oy + 560, ox + 14, oy + 840], fill=(150, 190, 215)); d.text((ox + 24, oy + 800), "WINDOW", font=font(26, True), fill=INK)
d.rectangle([ox - 18, oy + 420, ox + 18, oy + 520], fill=(140, 96, 60)); d.text((ox + 30, oy + 440), "DOOR + brass bell", font=font(28, True), fill=(140, 96, 60))
cx, cy = ox + 200, oy + 230
d.ellipse([cx - 75, cy - 75, cx + 75, cy + 75], outline=INK, width=5); d.text((cx - 40, cy - 18), "TABLE 7", font=font(24, True), fill=INK)
d.ellipse([cx - 120, cy - 25, cx - 70, cy + 25], fill=(181, 140, 70)); d.text((cx - 150, cy + 85), "Walter (sits, faces room)", font=font(24), fill=INK)
d.rectangle([ox + 700, oy + 200, ox + 860, oy + 700], outline=INK, width=4); d.text((ox + 712, oy + 420), "COUNTER", font=font(26, True), fill=INK)
d.line([ox + pw - 6, oy + 60, ox + pw - 6, oy + 160], fill=INK, width=10); d.text((ox + 640, oy + 70), "clock (2:00)", font=font(24), fill=INK)
d.ellipse([cx + 110, cy - 20, cx + 150, cy + 20], fill=(60, 60, 64)); d.text((cx + 120, cy + 30), "Victor", font=font(24, True), fill=INK)
d.ellipse([cx + 110, cy + 120, cx + 150, cy + 160], fill=(120, 160, 120)); d.text((cx + 160, cy + 125), "Mia", font=font(24, True), fill=INK)
# camera zone
d.polygon([(ox + 520, oy + 600), (ox + 640, oy + 560), (ox + 640, oy + 640)], fill=(60, 60, 64))
d.text((ox + 430, oy + 660), "cameras stay on this side", font=font(26, True), fill=INK)
d.line([ox + 100, oy + 520, ox + 860, oy + 520], fill=(176, 64, 44), width=3)
d.text((ox + 380, oy + 530), "180° line", font=font(24), fill=(176, 64, 44))

# pacing note
tx = 1060
d.text((tx, 270), "Pacing (already applied in the free re-cut)", font=font(36, True), fill=INK)
for k, t in enumerate(["Every shot now plays its full 4 s, so reactions breathe.",
                       "Soft dip to black between Walter leaving and 2:00 (time skip).",
                       "Total 38.9 s (was 30.8 s).",
                       "With redone shots I would add 1–2 s holds on the",
                       "two big reactions: Walter after the insult, Victor's shock."]):
    d.text((tx, 330 + k * 44), "• " + t, font=font(30), fill=INK)
d.text((tx, 600), "Credit plan (only after you approve)", font=font(36, True), fill=INK)
for k, t in enumerate(["Redo 5 shots: 2, 4, 6, 9, 10 (start frame + 4 s clip each).",
                       "New start frames also use shot 1 as a reference, so table 7",
                       "and the window always sit where they do in shot 1.",
                       "Estimate: 5 × ~204 (frames) + 5 × 606–1212 (clips)",
                       "= about 4.0k–7.1k of your ~6.9k credits.",
                       "Cheaper option: redo only 4, 6, 9, 10 (≈ 3.2k–5.7k)."]):
    d.text((tx, 660 + k * 44), "• " + t, font=font(30), fill=INK)

SHOTS = [
    (1, "KEEP", "Two-shot at table 7. Sets the layout."),
    (2, "REDO", "Table jumped next to the door. Close-up with the window behind him, no door; he looks screen-right up at Victor."),
    (3, "KEEP", "Victor taps his watch, looking screen-left down at Walter."),
    (4, "REDO", "Table moved mid-room. Mia serves at table 7 by the window, Walter seated screen-left."),
    (5, "KEEP", "Walter at the window looking screen-right up at Mia."),
    (6, "REDO", "Walter vanished. Victor points at the door while Walter is still seated, looking up at him."),
    (7, "KEEP", "Walter at the door (between the windows), says goodbye."),
    (8, "KEEP", "2:00. Victor straightens his bow tie, facing the door (screen-left)."),
    (9, "REDO", "Faced the lens. Over Victor's shoulder: Walter steps in through the same door, talking to Victor."),
    (10, "REDO", "Faced the lens. Victor's shock with eyes screen-left toward Walter, Mia smiling behind."),
]
tw, th = 400, 711
for k, (n, st, note) in enumerate(SHOTS):
    col, row = k % 5, k // 5
    x, y = 80 + col * 460, 1220 + row * 880
    t = Image.open(FR / f"shot{n:02d}.jpg").convert("RGB").resize((tw, th))
    im.paste(t, (x, y))
    c = KEEP if st == "KEEP" else REDO
    d.rectangle([x, y, x + tw, y + th], outline=c, width=8)
    d.rectangle([x, y, x + 170, y + 50], fill=c)
    d.text((x + 12, y + 8), f"{n}  {st}", font=font(32, True), fill=(255, 255, 255))
    # wrap note
    words, line, ly = note.split(), "", y + th + 10
    for w in words:
        if d.textlength(line + " " + w, font=font(24)) > tw:
            d.text((x, ly), line.strip(), font=font(24), fill=INK); ly += 30; line = ""
        line += " " + w
    d.text((x, ly), line.strip(), font=font(24), fill=INK)
im.save(HERE / "storyboard.jpg", quality=90)
print("ok")
