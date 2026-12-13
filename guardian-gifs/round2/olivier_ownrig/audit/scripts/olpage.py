import sys
from PIL import Image, ImageDraw, ImageFont
W = sys.argv[1]; O = sys.argv[2]; WD = 2880
FB = ImageFont.truetype("arialbd.ttf", 30); F = ImageFont.truetype("arial.ttf", 21); FS = ImageFont.truetype("arialbd.ttf", 22)
def fit(im, w): return im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
sR = Image.open(O + "/arms6_R.jpg"); sL = Image.open(O + "/arms6_L.jpg")
both = Image.new("RGB", (sR.width + sL.width + 20, sR.height), (15, 15, 18)); both.paste(sR, (0, 0)); both.paste(sL, (sR.width + 20, 0))
parts = [("A. BALANCE arm (R, left half) and LEDGER arm (L, right half): 6 sides; rows RAW / CURRENT for backfaces-red (cull OFF), cull ON, X-ray. Note X-ray front: the raw forearm limb inside the sleeve is gone in CURRENT", fit(both, WD)),
         ("B. RAW with faces we REMOVED in yellow, CURRENT with faces we ADDED in cyan (R then L). The removed forearm is inside the sleeve, so only the hand shows yellow from outside", fit(Image.open(O + "/diff_R.jpg"), WD)),
         (None, fit(Image.open(O + "/diff_L.jpg"), WD)),
         ("C. Cross-sections t=0.2/0.4/0.6/0.8 (yellow = surface, blue = enclosed). Forearm t=0.6: raw closed limb 51.8 cm2 -> current open (0)", fit(Image.open(O + "/sections.png"), WD))]
cov = Image.open(O + "/coverage.png"); c2 = cov.resize((int(cov.width * 1.5), int(cov.height * 1.5)), Image.LANCZOS)
row = Image.new("RGB", (WD, c2.height), (15, 15, 18)); row.paste(c2, ((WD - c2.width) // 2, 0))
parts.append(("D. Ray coverage round arms, legs, wing roots, neck: red = none, orange = 1 layer, green = 2+. Arms 100 % raw and current", row))
parts.append(("E. VISIBILITY at the game camera (ortho size 8, pitch 38, scale 1.1064; z8 crops at native pixels) and close-ups, current model posed by the shipped clips (most-raised frame)", fit(Image.open(O + "/visibility_z8_close.jpg"), WD)))
hdr = [l.rstrip("\n") for l in open(W + "/page_header.txt", encoding="utf-8")]
H = 30 + 36 * len(hdr) + sum(p.height + (40 if t else 10) for t, p in parts) + 20
page = Image.new("RGB", (WD, H), (12, 12, 15)); dr = ImageDraw.Draw(page); y = 20
for i, l in enumerate(hdr):
    dr.text((20, y), l, fill=(255, 255, 255) if i == 0 else (230, 230, 210), font=FB if i == 0 else F); y += 36
for t, p in parts:
    if t: dr.text((20, y + 6), t, fill=(255, 210, 110), font=FS); y += 40
    else: y += 10
    page.paste(p, (0, y)); y += p.height
page.save(O + "/olivier_mesh_audit.jpg", quality=85); print(page.size)
