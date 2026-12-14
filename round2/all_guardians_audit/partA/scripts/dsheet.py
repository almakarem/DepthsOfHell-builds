# Diff sheet: per arm, raw Tripo (yellow = no shipped surface within 6 mm) vs shipped, 4 views.
import sys, os
from PIL import Image, ImageDraw
ROOT = sys.argv[1]
for gid in sys.argv[2:]:
    D = os.path.join(ROOT, gid, "diff"); rows = []
    for S in "LR":
        for nm in ("raw", "cur"):
            rows.append([(f"{S}_{nm}_{v}", Image.open(os.path.join(D, f"{S}_{nm}_{v}.png")).convert("RGB").resize((216, 360))) for v in ("front", "back", "inner", "outer")])
    sh = Image.new("RGB", (216 * 8, 360 * 2), (0, 0, 0))
    for i, r in enumerate(rows):
        for j, (n, im) in enumerate(r):
            ImageDraw.Draw(im).text((4, 4), n, fill=(255, 255, 255)); sh.paste(im, ((i % 2) * 864 + j * 216, (i // 2) * 360))
    sh.save(os.path.join(ROOT, gid, "diff_sheet.jpg"), quality=85); print(gid)
