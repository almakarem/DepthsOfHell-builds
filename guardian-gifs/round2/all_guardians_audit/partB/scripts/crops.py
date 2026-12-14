# crops.jpg: one row per Guardian at its most-raised clip frame: z8 facing / FL / FR (game pixels x1.6)
# + close-up at the raised arm's armpit (side) and elbow.
import sys, json, numpy as np
from PIL import Image, ImageDraw, ImageFont
W = sys.argv[1]; F = ImageFont.truetype("arialbd.ttf", 15); f = ImageFont.truetype("arial.ttf", 13)
G = ["lucia", "abbess", "aria", "bell_ringer", "gorger", "inquisitor", "ravus"]; RH = 400
rows = []
for g in G:
    J = json.load(open(f"{W}/out/{g}/audit.json")); s = J["pick"]["side"]; tiles = []
    for v in ("facing", "FL", "FR"):
        im = Image.open(f"{W}/out/{g}/clip_{v}_n.png").convert("RGB"); a = np.asarray(Image.open(f"{W}/out/{g}/clip_{v}_g.png").convert("RGB")).astype(int)
        m = ~((a[:, :, 1] > 180) & (a[:, :, 0] < 90)); ys, xs = np.where(m)
        c = im.crop((xs.min() - 6, ys.min() - 6, xs.max() + 6, ys.max() + 6)); c = c.resize((int(c.width * (RH - 20) / c.height), RH - 20), Image.LANCZOS); tiles.append((c, f"z8 {v}"))
    for v in ("pitside", "elbow"):
        c = Image.open(f"{W}/out/{g}/clip_{v}{s}_n.png").convert("RGB").resize((RH - 20, RH - 20), Image.LANCZOS); tiles.append((c, f"close {v} {s.upper()}"))
    w = sum(t[0].width for t in tiles) + 260; row = Image.new("RGB", (w, RH), (16, 16, 18)); d = ImageDraw.Draw(row)
    p = J["pick"]; d.text((6, 8), g.replace("_", " ").title(), fill=(255, 230, 150), font=F)
    d.text((6, 32), f"{p['clip']}\nframe {p['frame']}\n{s.upper()} arm raise {p['raise_deg']}\nelbow {p['elbow_deg']}", fill=(220, 220, 220), font=f)
    x = 260
    for c, lab in tiles:
        row.paste(c, (x, 20)); d.text((x + 4, 2), lab, fill=(240, 240, 200), font=f); x += c.width
    rows.append(row)
Wd = max(r.width for r in rows); sh = Image.new("RGB", (Wd, RH * len(rows)), (16, 16, 18))
for i, r in enumerate(rows): sh.paste(r, (0, i * RH))
sh.save(f"{W}/pub/crops.jpg", quality=86); print(sh.size)
