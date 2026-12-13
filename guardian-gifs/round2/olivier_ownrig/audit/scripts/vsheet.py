import sys, json
from PIL import Image, ImageDraw, ImageFont
W, var, out = sys.argv[1:4]; clips = sys.argv[4].split(",")
P = json.load(open(W + "/picks.json")); F = ImageFont.truetype("arialbd.ttf", 15)
T = 300; cols = ["facing", "FL", "FR", "close", "closeside", "closelow", "cuff"]
img = Image.new("RGB", (150 + 7 * T, 26 + len(clips) * T), (15, 15, 18)); dr = ImageDraw.Draw(img)
for i, c in enumerate(cols): dr.text((150 + i * T + 6, 5), ("z8 " if i < 3 else "close-up ") + c, fill=(240, 240, 240), font=F)
for r, n in enumerate(clips):
    p = P[n]; dr.text((6, 26 + r * T + 100), f"{n[8:]}\nframe {p['frame']}\n{p['side'].upper()} arm raise {p['raise_deg']:.0f}\nelbow {p['elbow_deg']:.0f}", fill=(255, 220, 120), font=F)
    for i, c in enumerate(cols):
        im = Image.open(f"{W}/{n}_{c}_{var}.png").convert("RGB")
        if i < 3: im = im.crop((210, 120, 510, 420))   # game camera: native pixels, no upscale
        else: im = im.resize((T, T), Image.LANCZOS)
        img.paste(im, (150 + i * T, 26 + r * T))
img.save(out, quality=90); print(out, img.size)
