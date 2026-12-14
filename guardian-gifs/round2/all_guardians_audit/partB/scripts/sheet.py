# Review sheet per Guardian + hole/backface measurements.
#   python sheet.py OUTDIR GID
# Enclosed green = background seen THROUGH the model (flood-filled from the image border; what is
# left green is enclosed: a hole, or a real gap between limbs). Marked magenta in *_holes.png.
# Red share = backfaces (looking into the inside of a shell) as a share of model pixels.
import sys, json, os, numpy as np
from PIL import Image, ImageDraw, ImageFont
O, GID = sys.argv[1], sys.argv[2]
F = ImageFont.truetype("arial.ttf", 13); FB = ImageFont.truetype("arialbd.ttf", 16)
def green_enclosed(p):
    im = Image.open(p).convert("RGB"); a = np.asarray(im).astype(int)
    g = (a[:, :, 1] > 180) & (a[:, :, 0] < 90) & (a[:, :, 2] < 90)
    m = Image.fromarray((g * 255).astype(np.uint8)).copy()
    w, h = m.size
    for x, y in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):
        if m.getpixel((x, y)) == 255: ImageDraw.floodfill(m, (x, y), 128)
    # also any border pixel still 255 (separate border regions)
    mm = np.asarray(m).copy()
    for edge in (mm[0], mm[-1], mm[:, 0], mm[:, -1]):
        pass
    border = np.zeros_like(mm, bool); border[0] = border[-1] = True; border[:, 0] = border[:, -1] = True
    ys, xs = np.where(border & (mm == 255))
    for y, x in zip(ys[::7], xs[::7]):
        if np.asarray(m)[y, x] == 255: ImageDraw.floodfill(m, (int(x), int(y)), 128)
    mm = np.asarray(m); enc = mm == 255
    model = ~g
    return enc, model, a
def bbox(model, pad=12):
    ys, xs = np.where(model)
    if len(xs) == 0: return None
    return max(0, xs.min() - pad), max(0, ys.min() - pad), min(model.shape[1], xs.max() + pad), min(model.shape[0], ys.max() + pad)
stats = {}
def flagged(tag):
    pn, pg = f"{O}/{tag}_n.png", f"{O}/{tag}_g.png"
    enc, model, a = green_enclosed(pg)
    im = Image.open(pn).convert("RGB"); b = np.asarray(im).copy()
    b[enc] = (255, 0, 255)
    st = {"enclosed_green_px": int(enc.sum()), "model_px": int(model.sum())}
    pr = f"{O}/{tag}_r.png"
    if os.path.exists(pr):
        r = np.asarray(Image.open(pr).convert("RGB")).astype(int)
        red = (r[:, :, 0] > 200) & (r[:, :, 1] < 50) & (r[:, :, 2] < 50) & model
        st["backface_px"] = int(red.sum()); st["backface_share"] = round(float(red.sum()) / max(1, model.sum()), 4)
    stats[tag] = st
    return Image.fromarray(b), model
tiles = []
def tile(img, label, size, box=None):
    if box: img = img.crop(box)
    img = img.copy(); img.thumbnail((size, size)); t = Image.new("RGB", (size, size + 18), (20, 20, 24)); t.paste(img, ((size - img.width) // 2, 18))
    ImageDraw.Draw(t).text((3, 1), label, fill=(240, 240, 200), font=F); return t
rows = []
J = json.load(open(f"{O}/audit.json"))
for pose in ("clip", "test"):
    r1 = []
    for v in ("facing", "FL", "FR"):
        im, model = flagged(f"{pose}_{v}"); bb = bbox(model)
        st = stats[f"{pose}_{v}"]
        r1.append(tile(im, f"{pose} z8 {v} enc={st['enclosed_green_px']}", 300, bb))
    rows.append(r1)
    sides = [J["pick"]["side"]] if pose == "clip" else ["r", "l"]
    for s in sides:
        r2 = []
        for v in ("elbow", "elbowside", "pit", "pitside"):
            tag = f"{pose}_{v}{s}"; im, _ = flagged(tag); st = stats[tag]
            r2.append(tile(im, f"{tag} enc={st['enclosed_green_px']} bf={st.get('backface_share',0):.3f}", 300))
            rr = Image.open(f"{O}/{tag}_r.png").convert("RGB"); r2.append(tile(rr, f"{tag} backfaces red", 300))
        rows.append(r2)
W_ = max(len(r) for r in rows) * 300; Hh = len(rows) * 318 + 30
sh = Image.new("RGB", (W_, Hh), (12, 12, 14)); d = ImageDraw.Draw(sh)
d.text((6, 6), f"{GID}: pick {J['pick']} | test {J.get('test_pose')} | magenta = background seen through the model", fill=(255, 255, 255), font=FB)
for i, r in enumerate(rows):
    for j, t in enumerate(r): sh.paste(t, (j * 300, 30 + i * 318))
sh.save(f"{O}/review_{GID}.jpg", quality=85)
# diff sheet
dt = []
for s in "rl":
    for v in ("front", "back", "out"):
        p = f"{O}/diff_{s}_{v}_n.png"
        if os.path.exists(p): dt.append(tile(Image.open(p).convert("RGB"), f"raw {s.upper()} arm {v}: yellow gone >15mm, orange moved 6-15mm", 360))
if dt:
    ds = Image.new("RGB", (len(dt) * 360, 378), (12, 12, 14))
    for j, t in enumerate(dt): ds.paste(t, (j * 360, 0))
    ds.save(f"{O}/diff_{GID}.jpg", quality=85)
json.dump(stats, open(f"{O}/render_stats.json", "w"), indent=1)
print(json.dumps(stats))
