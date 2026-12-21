"""Free background map: what is behind each shot now vs the planned reverse-angle backgrounds."""
import subprocess, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = Path(__file__).parent; P = HERE.parent
F = "/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf"
def font(s, b=False): return ImageFont.truetype(F % ("Bold" if b else "Regular"), s)
cafe = Image.open(P / "assets/frames/cafe.jpg").convert("RGB")
ZONES = {  # name: (colour, crop box on cafe.jpg or None, description)
    "WINDOW": ((70, 120, 160), (0, 500, 860, 2030), "window + rainy street"),
    "COUNTER": ((150, 95, 50), (980, 1250, 1530, 2230), "pastry case + espresso counter"),
    "SHELVES": ((60, 120, 80), (900, 700, 1530, 1820), "back wall: clock, cup shelves, plants"),
    "DOOR": ((120, 70, 40), (380, 450, 900, 1370), "front door + brass bell"),
    "STREET": ((90, 90, 100), None, "outside: café front, wet street"),
    "PROP": ((160, 130, 60), None, "insert: prop fills frame, no room"),
}
# (shot, now-zone, planned-zone, status, note)
PLAN = [(1, "-", "STREET", "NEW", "EXT café front"), (2, "-", "PROP", "NEW", "teacup + 7"),
        (3, "WINDOW", "WINDOW", "KEEP", "two-shot"), (4, "WINDOW", "COUNTER", "NEW", "Victor reverse"),
        (5, "WINDOW", "WINDOW", "KEEP", "Walter CU"), (6, "WINDOW", "COUNTER", "NEW", "Victor + watch"),
        (7, "-", "SHELVES", "NEW", "Mia watches"), (8, "SHELVES", "SHELVES", "KEEP", "Mia serves"),
        (9, "WINDOW", "WINDOW", "KEEP", "Walter CU"), (10, "WINDOW", "COUNTER", "NEW", "Victor: Out."),
        (11, "SHELVES", "SHELVES", "KEEP", "OTS Mia"), (12, "DOOR", "DOOR", "KEEP", "Walter leaves"),
        (13, "-", "STREET", "NEW", "EXT walks away"), (14, "-", "PROP", "NEW", "bell insert"),
        (15, "SHELVES", "SHELVES", "KEEP", "clock 2:00"), (16, "DOOR", "DOOR", "KEEP", "Victor at door"),
        (17, "DOOR", "DOOR", "KEEP", "Walter returns"), (18, "WINDOW", "COUNTER", "NEW", "Victor shock")]
anim = P / "animatic.mp4"
# shot start times from the animatic durations
durs = [2.0, 1.5, 1.3, 1.6, 3.2, 3.8, 2.0, 3.3, 3.3, 2.2, 1.2, 3.8, 2.0, 1.2, 1.2, 2.1, 3.7, 3.45]
tmp = Path(tempfile.mkdtemp()); t = 0
for i, d in enumerate(durs, 1):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t + d/2:.2f}", "-i", str(anim), "-frames:v", "1",
                    "-vf", "crop=1080:1800:0:120,scale=210:350", str(tmp / f"{i}.jpg")], check=True); t += d
W, H = 9 * 250 + 80, 2000
im = Image.new("RGB", (W, H), (246, 242, 234)); d = ImageDraw.Draw(im)
d.text((40, 30), "Background map: every reverse angle gets its own part of the café", font=font(46, True), fill=(28, 26, 22))
d.text((40, 95), "Now: 9 of 13 interior shots have the same window + rainy street behind them. Plan: when the camera turns to Victor,",
       font=font(26), fill=(100, 94, 86))
d.text((40, 130), "we see what is opposite the window (counter, back wall), like the reference cuts between display cases, wall and street.",
       font=font(26), fill=(100, 94, 86))
def zone_tile(z, w, h):
    c, box, _ = ZONES[z]
    if box:
        return cafe.crop(box).resize((w, h))
    t = Image.new("RGB", (w, h), c); dd = ImageDraw.Draw(t); dd.text((10, h//2 - 12), z.lower(), font=font(22, True), fill="white"); return t
for k, (n, now, plan, st, note) in enumerate(PLAN):
    col, row = k % 9, k // 9
    x, y = 40 + col * 250, 200 + row * 840
    th = Image.open(tmp / f"{n}.jpg")
    im.paste(th, (x, y + 40))
    d.text((x, y), f"{n:02d}  {note}", font=font(22, True), fill=(28, 26, 22))
    c = ZONES[plan][0]
    d.text((x, y + 400), "now: " + (now.lower() if now != "-" else "placeholder"), font=font(20), fill=(110, 104, 94))
    d.text((x, y + 430), "plan:", font=font(20, True), fill=c)
    im.paste(zone_tile(plan, 210, 300), (x, y + 460))
    d.rectangle([x, y + 460, x + 210, y + 760], outline=c, width=6)
    tag = (54, 110, 74) if st == "KEEP" else (176, 64, 44)
    d.rectangle([x, y + 770, x + 90, y + 806], fill=tag); d.text((x + 12, y + 776), st, font=font(22, True), fill="white")
for k, (z, (c, _, desc)) in enumerate(ZONES.items()):
    lx, ly = 40 + (k % 3) * 760, H - 120 + (k // 3) * 44
    d.rectangle([lx, ly, lx + 26, ly + 26], fill=c); d.text((lx + 36, ly - 2), f"{z.lower()}: {desc}", font=font(24), fill=(28, 26, 22))
im.save(HERE / "background_map.jpg", quality=88); print("ok")
