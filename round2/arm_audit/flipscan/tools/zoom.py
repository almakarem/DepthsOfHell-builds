"""zoom.py GID TAG K0 K1 [VIEW...]: side-by-side native renders (x2 NEAREST crop around the arm) for frames K0..K1"""
import sys, json
from PIL import Image, ImageDraw, ImageFont
gid, tag, k0, k1 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
views = sys.argv[5:] or ["gF", "gS"]
RD = "E:/flipscan_work/rend/" + gid
meta = json.load(open("%s/%s.json" % (RD, tag)))
rows = []
for vn in views:
    ims = []
    for k in range(k0, k1 + 1):
        if vn == "cu":
            im = Image.open("%s/%s.f%03d.cu.png" % (RD, tag, k)).convert("RGB")
        else:
            P = meta["frames"][str(k)][vn]
            xs = [P[q][0] * 1080 for q in ("shoulder", "elbow", "hand", "hand_tip") if q in P] + [v[0] * 1080 for q, v in P.items() if q.startswith("p")]
            ys = [(1 - P[q][1]) * 1080 for q in ("shoulder", "elbow", "hand", "hand_tip") if q in P] + [(1 - v[1]) * 1080 for q, v in P.items() if q.startswith("p")]
            hx, hy = P["hips"][0] * 1080, (1 - P["hips"][1]) * 1080
            cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
            im = Image.open("%s/%s.f%03d.%s.png" % (RD, tag, k, vn)).convert("RGB")
            ims.append(None)
            ims[-1] = (im, hx, hy)
            continue
        ims.append(im)
    if vn != "cu":
        # one box for all frames, anchored on the hips: the arm's reach
        ext = 0
        for k, (im, hx, hy) in zip(range(k0, k1 + 1), ims):
            P = meta["frames"][str(k)][vn]
            for q, v in P.items():
                if q in ("shoulder", "elbow", "hand", "hand_tip", "head") or q.startswith("p"):
                    ext = max(ext, abs(v[0] * 1080 - hx), abs((1 - v[1]) * 1080 - hy))
        e = int(ext + 20)
        ims = [im.crop((int(hx) - e, int(hy) - e, int(hx) + e, int(hy) + e)).resize((2 * e * 2, 2 * e * 2), Image.NEAREST) for im, hx, hy in ims]
    rows.append(ims)
w = max(im.width for r in rows for im in r); h = [max(im.height for im in r) for r in rows]
S = Image.new("RGB", (w * (k1 - k0 + 1), sum(h) + 30 * len(rows)), (18, 16, 20)); d = ImageDraw.Draw(S)
y = 0
for r, hh, vn in zip(rows, h, views):
    for i, im in enumerate(r):
        d.text((i * w + 4, y + 4), "f%d %s" % (k0 + i, vn), fill=(255, 255, 0), font=ImageFont.truetype("C:/Windows/Fonts/consolab.ttf", 22))
        S.paste(im, (i * w, y + 30))
    y += hh + 30
out = "E:/flipscan_work/zoom_%s_%s_%d-%d.jpg" % (gid, tag, k0, k1)
S.save(out, quality=88); print(out, S.size)
