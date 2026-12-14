# crops.jpg: one row per Guardian: z8 facing / FL / FR (game camera crop, 1:1 pixels of a 1080-high frame) + one close-up.
# python crops.py <out_root> <dest.jpg> gid:closeup[:label] ...
import sys, os
from PIL import Image, ImageDraw
ROOT, DEST = sys.argv[1], sys.argv[2]; T = 360
rows = [a.split(":") for a in sys.argv[3:]]
sh = Image.new("RGB", (T * 4 + 170, T * len(rows)), (16, 16, 16)); dr = ImageDraw.Draw(sh)
for r, it in enumerate(rows):
    gid, close = it[0], it[1]; lab = it[2] if len(it) > 2 else ""
    D = os.path.join(ROOT, gid)
    dr.text((8, r * T + 8), gid, fill=(255, 255, 255)); dr.text((8, r * T + 26), lab, fill=(255, 200, 80))
    for c, n in enumerate(("z8_facing", "z8_FL", "z8_FR", close)):
        im = Image.open(os.path.join(D, n + ".png")).convert("RGB")
        if n.startswith("z8"): im = im.crop((345, 315, 735, 705))   # 390 px of the 1080 frame, shown at 360
        im = im.resize((T, T)); ImageDraw.Draw(im).text((5, 5), n, fill=(255, 255, 0)); sh.paste(im, (170 + c * T, r * T))
sh.save(DEST, quality=86); print(DEST, sh.size)
