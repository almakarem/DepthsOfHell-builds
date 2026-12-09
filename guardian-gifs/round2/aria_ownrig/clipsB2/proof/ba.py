# ba.py <out.jpg> <title> <tile> <ncols_per_page> <before pages csv> <after pages csv> [transpose_every]
# pages from gb.py (30 px header, tiles TILE, one row a frame). Out: for each frame row: before cols | after cols.
# With transpose: frames go across, (before view i / after view i) down, `every` frames a block.
import sys
from PIL import Image, ImageDraw
a = sys.argv[1:]; out, title, T, nc = a[0], a[1], int(a[2]), int(a[3])
def rows(pages):
    R = []
    for p in pages.split(","):
        im = Image.open(p); n = (im.height - 30) // T
        for j in range(n):
            r = im.crop((0, 30 + j * T, nc * T, 30 + (j + 1) * T))
            if r.getbbox() and max(r.convert("L").getextrema()) > 40: R.append(r)
    return R
B, A = rows(a[4]), rows(a[5])
n = min(len(B), len(A)); per = int(a[6]) if len(a) > 6 else n
blocks = [(i, min(i + per, n)) for i in range(0, n, per)]
H = 40 + len(blocks) * (2 * nc * T + 30)
W = 60 + per * T
pg = Image.new("RGB", (W, H), (20, 20, 22)); d = ImageDraw.Draw(pg)
d.text((8, 10), title, fill="white")
y = 40
for b0, b1 in blocks:
    for k in range(nc):
        for row, lab in ((B, "k16"), (A, "new")):
            d.text((6, y + T // 2), lab, fill="orange" if lab == "k16" else "lime")
            for i in range(b0, b1):
                pg.paste(row[i].crop((k * T, 0, (k + 1) * T, T)), (60 + (i - b0) * T, y))
            y += T
    y += 30
pg.save(out, quality=88)
print(out, n)
