import sys
from PIL import Image, ImageDraw, ImageFont
W = sys.argv[1]; S = sys.argv[2]; out = sys.argv[3]
F = ImageFont.truetype("arialbd.ttf", 16)
VIEWS = ["front", "back", "outer", "inner", "top", "bottom"]
rows = [(m, n) for m in ("cullOFF", "cullON", "xray") for n in ("raw", "cur")]
T = 320; TH = 560; img = Image.new("RGB", (150 + 6 * T, 30 + len(rows) * TH), (15, 15, 18)); dr = ImageDraw.Draw(img)
for i, v in enumerate(VIEWS): dr.text((150 + i * T + 8, 6), v, fill=(240, 240, 240), font=F)
lab = {"cullOFF": "backfaces RED\n(cull OFF)", "cullON": "cull ON\n(holes see-through)", "xray": "X-ray"}
for r, (m, n) in enumerate(rows):
    dr.text((6, 30 + r * TH + TH // 2 - 30), f"{'RAW Tripo' if n=='raw' else 'CURRENT'}\n{lab[m]}", fill=(255, 220, 120) if n == "raw" else (140, 230, 255), font=F)
    for i, v in enumerate(VIEWS):
        img.paste(Image.open(f"{W}/r/{S}_{n}_{m}_{v}.png").convert("RGB"), (150 + i * T, 30 + r * TH))
img.save(out, quality=90); print(out, img.size)
