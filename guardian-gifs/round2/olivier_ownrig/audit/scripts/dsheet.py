import sys
from PIL import Image, ImageDraw, ImageFont
W, S, out = sys.argv[1:4]; F = ImageFont.truetype("arialbd.ttf", 16)
V = ["front", "back", "inner", "inner_back"]; im0 = Image.open(f"{W}/rd/{S}_raw_front.png"); w, h = im0.size
img = Image.new("RGB", (8 * w, h + 50), (15, 15, 18)); dr = ImageDraw.Draw(img)
dr.text((6, 4), f"{S} arm ({'Balance' if S=='R' else 'ledger'} hand). Left 4: RAW, yellow = raw faces with no current surface within 6 mm (REMOVED). Right 4: CURRENT, cyan = faces with no raw surface (ADDED: CC0 hand). Red = backfaces.", fill=(255, 220, 120), font=F)
for k, n in enumerate(("raw", "cur")):
    for i, v in enumerate(V):
        x = (k * 4 + i) * w; img.paste(Image.open(f"{W}/rd/{S}_{n}_{v}.png").convert("RGB"), (x, 50)); dr.text((x + 6, 28), f"{n.upper()} {v}", fill=(230, 230, 230), font=F)
img.save(out, quality=90); print(out, img.size)
