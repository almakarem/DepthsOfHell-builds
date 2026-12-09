# sheet.py out.jpg cols scale label1=img1 ...
import sys
from PIL import Image, ImageDraw
out, cols, sc = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]); items = [a.split("=", 1) for a in sys.argv[4:]]
ims = [(l, Image.open(p).convert("RGB")) for l, p in items]
w, h = ims[0][1].size; w2, h2 = int(w * sc), int(h * sc)
rows = (len(ims) + cols - 1) // cols
S = Image.new("RGB", (cols * w2, rows * (h2 + 18)), (30, 30, 30)); d = ImageDraw.Draw(S)
for k, (l, im) in enumerate(ims):
    x, y = (k % cols) * w2, (k // cols) * (h2 + 18)
    S.paste(im.resize((w2, h2)), (x, y + 18)); d.text((x + 4, y + 3), l, fill=(255, 220, 120))
S.save(out, quality=88)
