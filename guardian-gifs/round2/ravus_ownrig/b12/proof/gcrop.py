# gcrop.py out.jpg page_a page_b rows cols scale : crop tiles (rows "6,7,8", cols "0,1,2,3") of two gate pages, a above b
import sys
from PIL import Image, ImageDraw
out, pa, pb, rows, cols, sc = sys.argv[1:7]
rows = [int(x) for x in rows.split(",")]; cols = [int(x) for x in cols.split(",")]; sc = float(sc)
ims = [Image.open(p) for p in (pa, pb)]
W_, H_ = ims[0].size; tw = W_ // 7; th = H_ // 10
T = int(tw * sc), int(th * sc)
S = Image.new("RGB", (len(cols) * T[0], 2 * len(rows) * T[1] + 20), (40, 40, 40)); d = ImageDraw.Draw(S)
for k, im in enumerate(ims):
    for i, r in enumerate(rows):
        for j, c in enumerate(cols):
            S.paste(im.crop((c * tw, r * th, (c + 1) * tw, (r + 1) * th)).convert("RGB").resize(T), (j * T[0], (k * len(rows) + i) * T[1] + k * 20))
S.save(out, quality=88)
