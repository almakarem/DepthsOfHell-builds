# Per-Guardian sheet + green-background enclosed-hole check (holes.py from the Olivier audit).
# python sheet.py <outdir_root> <gid> [<gid> ...]
import sys, os, json, numpy as np
from PIL import Image, ImageDraw
ROOT = sys.argv[1]
def holes(path):
    a = np.asarray(Image.open(path).convert("RGB")).astype(int)
    g = (a[..., 1] > 180) & (a[..., 0] < 90) & (a[..., 2] < 90)
    out = np.zeros_like(g); out[0] = g[0]; out[-1] = g[-1]; out[:, 0] = g[:, 0]; out[:, -1] = g[:, -1]
    while True:
        o2 = out.copy(); o2[1:] |= out[:-1]; o2[:-1] |= out[1:]; o2[:, 1:] |= out[:, :-1]; o2[:, :-1] |= out[:, 1:]; o2 &= g
        if (o2 == out).all(): break
        out = o2
    enc = g & ~out
    return enc
for gid in sys.argv[2:]:
    D = os.path.join(ROOT, gid); res = {}
    tiles = []
    for row in (["z8_facing", "z8_FL", "z8_FR", "clip_elbow_side_n"], ["clip_elbow_n", "clip_pit_n", "clip_pit_low_n", "clip_fore_in_n", "clip_upper_in_n"], ["test_elbow_n", "test_pit_n", "test_pit_low_n", "test_fore_in_n", "test_upper_in_n"], ["test2_elbow_n", "test2_pit_n", "test2_pit_low_n", "test2_fore_in_n", "test2_upper_in_n"]):
        ims = []
        for n in row:
            im = Image.open(os.path.join(D, n + ".png")).convert("RGB")
            if n.startswith("z8"): im = im.crop((330, 300, 750, 720))
            im = im.resize((360, 360))
            gp = os.path.join(D, n[:-2] + "_g.png") if n.endswith("_n") else os.path.join(D, n + "_g.png")
            if gp and os.path.exists(gp):
                enc = holes(gp)
                if n.startswith("z8"): enc = enc[300:720, 330:750]
                res[n[:-2] if n.endswith("_n") else n] = int(enc.sum())
                if enc.sum() > 0:
                    m = Image.fromarray((enc * 255).astype(np.uint8)).resize((360, 360))
                    red = Image.new("RGB", (360, 360), (255, 0, 255)); im = Image.composite(red, im, m)
            ImageDraw.Draw(im).text((6, 6), n, fill=(255, 255, 0)); ims.append(im)
        tiles.append(ims)
    W_ = 360 * 5; sh = Image.new("RGB", (W_, 360 * 4), (20, 20, 20))
    for r, ims in enumerate(tiles):
        for c, im in enumerate(ims): sh.paste(im, (c * 360, r * 360))
    sh.save(os.path.join(D, "sheet.jpg"), quality=88)
    json.dump(res, open(os.path.join(D, "holes.json"), "w"), indent=1)
    print(gid, res)
