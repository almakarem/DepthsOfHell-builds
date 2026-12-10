# strut_sheet.py <viz dir> <json> <out.png> <title>
import sys, json, os
from PIL import Image, ImageDraw
D, J, OUT, TITLE = sys.argv[1:5]; r = json.load(open(J)); C = 300
yaws = [0, 45, -45, 70, -70, 90, -90]; parts = ["veil", "scapular", "habit"]
o = Image.new("RGB", (C * 7, 60 + (C + 40) * 3), (16, 16, 20)); d = ImageDraw.Draw(o)
d.text((8, 8), TITLE, fill=(255, 255, 255)); d.text((8, 28), "game pitch 38 deg, ortho; grey = her mass (8/5 cm opening), yellow = thin runs, red = the part's worst run; gate: <= 0.25 m off her mass", fill=(200, 200, 200))
for i, p in enumerate(parts):
    for j, y in enumerate(yaws):
        k = "%s|yaw%+d" % (p, y); x0, y0 = j * C, 60 + i * (C + 40)
        f = os.path.join(D, "strut_%s_yaw%+d.png" % (p, y))
        if os.path.exists(f):
            im = Image.open(f).convert("RGB"); im.thumbnail((C - 4, C - 4)); o.paste(im, (x0 + 2, y0 + 38))
        rr = r.get(k, {}); col = (120, 230, 120) if rr.get("max_len", 0) <= 0.25 else (255, 90, 90)
        d.text((x0 + 4, y0 + 4), "%s yaw %+d: %.3f m" % (p, y, rr.get("max_len", 0)), fill=col)
        d.text((x0 + 4, y0 + 20), (rr.get("pose") or "-")[:44], fill=(180, 180, 120))
o.save(OUT)
