import sys
from PIL import Image, ImageDraw, ImageFont
W = sys.argv[1]; WD = 2880
FB = ImageFont.truetype("arialbd.ttf", 30); F = ImageFont.truetype("arial.ttf", 20); FS = ImageFont.truetype("arialbd.ttf", 22)
def fit(im, w): return im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
parts = []
sR = Image.open(W + "/sheet_R.jpg"); sL = Image.open(W + "/sheet_L.jpg")
both = Image.new("RGB", (sR.width + sL.width + 20, sR.height), (15, 15, 18)); both.paste(sR, (0, 0)); both.paste(sL, (sR.width + 20, 0))
parts.append(("A. WEAPON arm (R, left half) and SHIELD arm (L, right half): 6 sides, rows = RAW / CURRENT for backfaces-red (cull OFF), cull ON, X-ray. Views: front, back, outer, inner(body side), top(down the arm), bottom", fit(both, WD)))
parts.append(("B. What our pipeline changed: RAW with faces we REMOVED in yellow, CURRENT with faces we ADDED in cyan (R row, then L row)", fit(Image.open(W + "/diff_R.png"), WD)))
parts.append((None, fit(Image.open(W + "/diff_L.png"), WD)))
sec = Image.open(W + "/sections.png"); cov = Image.open(W + "/coverage.png")
parts.append(("C. Cross-sections at t=0.2/0.4/0.6/0.8 (upper arm shoulder->elbow, forearm elbow->wrist; R mirrored onto L; yellow = surface cut, blue = enclosed solid)", fit(sec, WD)))
c2 = cov.resize((int(cov.width * 1.5), int(cov.height * 1.5)), Image.LANCZOS); row = Image.new("RGB", (WD, c2.height), (15, 15, 18)); row.paste(c2, ((WD - c2.width) // 2, 0))
parts.append(("C2. Ray coverage round every limb axis: red = no surface (open), orange = one surface only (no limb inside), green = 2+ layers", row))
parts.append(("D. Whole body, backfaces red: RAW vs CURRENT (front, back, left, right)", fit(Image.open(W + "/body_cullOFF.png"), WD)))
hdr = [l.rstrip("\n") for l in open(W + "/page_header.txt", encoding="utf-8")]
H = 30 + 34 * len(hdr) + sum(p.height + (40 if t else 10) for t, p in parts) + 20
page = Image.new("RGB", (WD, H), (12, 12, 15)); dr = ImageDraw.Draw(page); y = 20
for i, l in enumerate(hdr):
    dr.text((20, y), l, fill=(255, 255, 255) if i == 0 else (230, 230, 210), font=FB if i == 0 else F); y += 34
for t, p in parts:
    if t: dr.text((20, y + 6), t, fill=(255, 210, 110), font=FS); y += 40
    else: y += 10
    page.paste(p, (0, y)); y += p.height
page.save(W + "/out/gideon_hoh_mesh_audit.jpg", quality=86); print(page.size)
