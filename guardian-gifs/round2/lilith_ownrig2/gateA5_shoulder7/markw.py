# markw.py <worst.json> <gate dir> <out.png> <tag>: the 10 worst fwd 90 edges in red on the shoulder page's fwd 90 front and game tiles
import sys, json
from PIL import Image, ImageDraw
wj, gd, out, tag = sys.argv[1:5]
W_ = json.load(open(wj)); T = 700
im = Image.open(gd + "/96_shoulderpage_l.png").convert("RGB")
P = Image.new("RGB", (2 * T, T + 40), (20, 20, 22)); d0 = ImageDraw.Draw(P)
d0.text((8, 6), "%s fwd 90: the 10 worst stretched edges of the whole mesh in red, numbered by rank (1 = worst); %s" % (tag, "; ".join("%d: x%.1f" % (k + 1, e["ratio"]) for k, e in enumerate(W_))), fill="white")
for j, (v, r) in enumerate((("front", 0), ("game", 3))):
    t = im.crop((2 * T, 40 + r * T, 3 * T, 40 + r * T + T)); d = ImageDraw.Draw(t)
    for k, e in enumerate(W_):
        a, b = e[v]
        d.line([tuple(a), tuple(b)], fill=(255, 0, 0), width=3)
        d.ellipse((a[0] - 5, a[1] - 5, a[0] + 5, a[1] + 5), outline=(255, 0, 0), width=2)
        d.text((a[0] + 7, a[1] - 7 + 10 * (k % 3)), str(k + 1), fill=(255, 80, 80))
    d.text((6, 680), "%s | fwd 90 | %s" % (tag, v), fill="yellow")
    P.paste(t, (j * T, 40))
P.save(out)
