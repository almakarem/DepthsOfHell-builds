import glob, numpy as np, json
from PIL import Image
res = {}
for f in sorted(glob.glob("*_g.png")):
    a = np.asarray(Image.open(f).convert("RGB")).astype(int)
    g = (a[..., 1] > 180) & (a[..., 0] < 90) & (a[..., 2] < 90)
    out = np.zeros_like(g); out[0] = g[0]; out[-1] = g[-1]; out[:, 0] = g[:, 0]; out[:, -1] = g[:, -1]
    while True:
        o2 = out.copy(); o2[1:] |= out[:-1]; o2[:-1] |= out[1:]; o2[:, 1:] |= out[:, :-1]; o2[:, :-1] |= out[:, 1:]; o2 &= g
        if (o2 == out).all(): break
        out = o2
    enc = g & ~out
    ys, xs = np.nonzero(enc)
    cl = {}
    for y, x in zip(ys, xs): cl[(y // 24, x // 24)] = cl.get((y // 24, x // 24), 0) + 1
    big = sorted([(v, [int(k[0] * 24 + 12), int(k[1] * 24 + 12)]) for k, v in cl.items()], reverse=True)[:5]
    res[f] = {"enclosed_px": int(enc.sum()), "cells": big}
    print(f, int(enc.sum()), big[:3])
json.dump(res, open("holes.json", "w"), indent=1)
