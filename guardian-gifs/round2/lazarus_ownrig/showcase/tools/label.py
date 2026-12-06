import os
from PIL import Image, ImageDraw, ImageFont
M = r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/lz_show"
src, dst = M + "/tt", M + "/ttl"; os.makedirs(dst, exist_ok=True)
F1 = ImageFont.truetype("segoeuib.ttf", 34); F2 = ImageFont.truetype("segoeui.ttf", 22)
NICE = {"idle": "Idle", "walk": "Walk", "run": "Run", "charge": "Charge", "guard": "Guard", "block": "Block", "chop": "Chop", "whirl": "Whirl",
        "toss": "Toss", "graves": "Graves", "roots": "Roots", "burrow": "Burrow", "emerge": "Emerge", "roar": "Roar", "brace": "Brace", "hit": "Hit",
        "death": "Death", "rise": "Rise (resurrect)"}
order = list(NICE)
rows = [l.rstrip("\n").split("\t") for l in open(src + "/labels.txt")]
def text(d, xy, s, f, fill):
    x, y = xy
    d.text((x + 2, y + 2), s, font=f, fill=(0, 0, 0, 150))
    d.text((x, y), s, font=f, fill=fill)
for n, clip, _ in rows:
    n = int(n)
    im = Image.open(src + "/t_%05d.png" % n).convert("RGB")
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.rectangle((0, 640, 1280, 720), fill=(10, 10, 14, 110))
    text(d, (36, 652), NICE[clip], F1, (245, 240, 250, 255))
    text(d, (1280 - 300, 664), "clip %d of %d" % (order.index(clip) + 1, len(order)), F2, (210, 205, 220, 255))
    if n < 75:
        a = 255 if n < 60 else int(255 * (75 - n) / 15)
        text(d, (36, 26), "Lazarus  -  all 18 clips, turntable", F1, (245, 240, 250, a))
        text(d, (38, 70), "Blender EEVEE, back faces culled, clips i5 (tripo-rigs-lazarus 779f3e2)", F2, (215, 210, 225, a))
    Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB").save(dst + "/t_%05d.png" % n)
# the in-game part's label (first seconds)
ov = Image.new("RGBA", (1280, 720), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
text(d, (36, 26), "Lazarus  -  in game, with sound", F1, (245, 240, 250, 255))
text(d, (38, 70), "Godot, the guardian fight: death, 2.5 s lying dead, the rise", F2, (215, 210, 225, 255))
ov.save(M + "/ingame_label.png")
print("labelled", len(rows))
