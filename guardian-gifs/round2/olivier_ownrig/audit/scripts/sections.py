import numpy as np, json, sys
from PIL import Image, ImageDraw, ImageFont
W = sys.argv[1]
d = np.load(W + "/mesh.npz", allow_pickle=True); a = np.load(W + "/an.npz", allow_pickle=True)
bones = json.loads(str(d["bones"])); REG = [str(x) for x in a["REG"]]
M = {"raw": (d["V0"], a["Tg0"], a["tl0"]), "cur": (d["V1"], a["Tg1"], a["tl1"])}
def weldT(V, T):
    k = np.round(V / 1e-5).astype(np.int64); _, inv = np.unique(k, axis=0, return_inverse=True); return inv.reshape(-1)[T]
WT = {n: weldT(M[n][0], M[n][1]) for n in M}
def arm_axes(S):
    s = "." + S.lower()
    sh = np.array(bones["upperarm" + s][0]); el = np.array(bones["lowerarm" + s][0]); wr = np.array(bones["wrist" + s][0])
    return sh, el, wr
ARMSET = {S: [REG.index(S + "_" + p) for p in ("shoulder", "upperarm", "forearm", "hand")] for S in "LR"}
CELL = 0.0015; HALF = 0.18; N = int(2 * HALF / CELL)
def section(name, S, P, n):
    V, T, tl = M[name]; Tw = WT[name]
    mx = -1.0 if S == "R" else 1.0
    keep = np.isin(tl, ARMSET[S])
    s = (V - P) @ n
    st = s[T]
    cross = keep & (st.min(1) < 0) & (st.max(1) > 0)
    # in-plane distance filter
    C = V[T[cross]].mean(1); r = np.linalg.norm((C - P) - np.outer((C - P) @ n, n), axis=1)
    idx = np.where(cross)[0][r < HALF]
    e1 = np.array([0, -1.0, 0]); e1 = e1 - (e1 @ n) * n; e1 /= np.linalg.norm(e1)   # front
    e2 = np.cross(n, e1)
    if S == "R": e2 = -e2   # mirror the right arm so both arms read the same way (outer side same direction)
    segs = []; keys = []
    for ti in idx:
        t = T[ti]; tw = Tw[ti]; pts = []; ks = []
        for i, j in ((0, 1), (1, 2), (2, 0)):
            si, sj = s[t[i]], s[t[j]]
            if (si < 0) != (sj < 0):
                u = si / (si - sj); p = V[t[i]] + u * (V[t[j]] - V[t[i]])
                pts.append(p); ks.append(tuple(sorted((int(tw[i]), int(tw[j])))))
        if len(pts) == 2:
            q = [((p - P) @ e1, (p - P) @ e2) for p in pts]
            segs.append(q); keys.append(ks)
    # graph
    adj = {}
    for (k1, k2) in keys:
        adj.setdefault(k1, []).append(k2); adj.setdefault(k2, []).append(k1)
    seen = set(); closed = open_ = 0; loops = []
    for k in adj:
        if k in seen: continue
        comp = []; stack = [k]
        while stack:
            x = stack.pop()
            if x in seen: continue
            seen.add(x); comp.append(x); stack.extend(adj[x])
        if all(len(adj[x]) == 2 for x in comp): closed += 1
        else: open_ += 1
    # raster enclosed area
    wall = np.zeros((N, N), bool)
    for (p, q) in segs:
        L = max(2, int(np.hypot(q[0] - p[0], q[1] - p[1]) / (CELL * 0.5)) + 1)
        xs = np.linspace(p[0], q[0], L); ys = np.linspace(p[1], q[1], L)
        ix = ((xs + HALF) / CELL).astype(int); iy = ((ys + HALF) / CELL).astype(int)
        ok = (ix >= 0) & (ix < N) & (iy >= 0) & (iy < N); wall[iy[ok], ix[ok]] = True
    out = np.zeros((N, N), bool); out[0, :] = out[-1, :] = out[:, 0] = out[:, -1] = True; out &= ~wall
    while True:
        o2 = out.copy()
        o2[1:, :] |= out[:-1, :]; o2[:-1, :] |= out[1:, :]; o2[:, 1:] |= out[:, :-1]; o2[:, :-1] |= out[:, 1:]
        o2 &= ~wall
        if (o2 == out).all(): break
        out = o2
    enc = ~out & ~wall
    area_cm2 = float((enc.sum() + 0.5 * wall.sum()) * CELL * CELL * 1e4) if enc.any() else 0.0
    allp = np.array([x for sg in segs for x in sg]) if segs else np.zeros((0, 2))
    hull = 0.0
    if len(allp) >= 3:
        # convex hull area (monotone chain)
        pts = sorted(map(tuple, allp))
        def cr(o, a_, b): return (a_[0]-o[0])*(b[1]-o[1]) - (a_[1]-o[1])*(b[0]-o[0])
        lo = []; up = []
        for p in pts:
            while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
            lo.append(p)
        for p in reversed(pts):
            while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
            up.append(p)
        h = lo[:-1] + up[:-1]
        hull = 0.5 * abs(sum(h[i][0]*h[(i+1) % len(h)][1] - h[(i+1) % len(h)][0]*h[i][1] for i in range(len(h)))) * 1e4
    return {"segments": len(segs), "closed_loops": closed, "open_chains": open_, "enclosed_cm2": round(area_cm2, 1),
            "hull_cm2": round(hull, 1)}, segs, enc
res = {}; imgs = {}
TS = [0.2, 0.4, 0.6, 0.8]
for S in "RL":
    sh, el, wr = arm_axes(S)
    for part, A, B in (("upperarm", sh, el), ("forearm", el, wr)):
        n = (B - A) / np.linalg.norm(B - A); Ln = np.linalg.norm(B - A)
        for name in ("raw", "cur"):
            # volume: 30 slices
            vol_enc = vol_hull = 0.0
            for t in np.linspace(0.05, 0.95, 19):
                r_, _, _ = section(name, S, A + t * (B - A), n)
                vol_enc += r_["enclosed_cm2"] * 1e-4 * (0.9 / 19) * Ln; vol_hull += r_["hull_cm2"] * 1e-4 * (0.9 / 19) * Ln
            res[f"{S}_{part}_{name}_volume"] = {"enclosed_litres": round(vol_enc * 1000, 3), "hull_litres": round(vol_hull * 1000, 3), "length_m": round(float(Ln), 3)}
            for t in TS:
                r_, segs, enc = section(name, S, A + t * (B - A), n)
                res[f"{S}_{part}_{name}_t{t}"] = r_; imgs[(S, part, name, t)] = (segs, enc, r_)
            print(S, part, name, res[f"{S}_{part}_{name}_volume"], [res[f"{S}_{part}_{name}_t{t}"] for t in TS])
json.dump(res, open(W + "/sections.json", "w"), indent=1)
# ---- plot
C = 230; F = ImageFont.truetype("arial.ttf", 13); FB = ImageFont.truetype("arialbd.ttf", 15)
rows = [("R", "upperarm"), ("L", "upperarm"), ("R", "forearm"), ("L", "forearm")]
img = Image.new("RGB", (60 + 8 * C, 40 + 4 * (C + 18)), (20, 20, 24)); dr = ImageDraw.Draw(img)
for ci, t in enumerate(TS):
    for k, name in enumerate(("raw", "cur")):
        dr.text((60 + (2 * ci + k) * C + 6, 8), f"t={t} {'RAW Tripo' if name=='raw' else 'CURRENT (game)'}", fill=(230, 230, 230), font=FB)
for ri, (S, part) in enumerate(rows):
    y0 = 40 + ri * (C + 18)
    dr.text((4, y0 + C // 2 - 20), f"{S}\n{part[:5]}\n{'weapon' if S=='R' else 'shield'}", fill=(255, 220, 120), font=F)
    for ci, t in enumerate(TS):
        for k, name in enumerate(("raw", "cur")):
            segs, enc, r_ = imgs[(S, part, name, t)]
            x0 = 60 + (2 * ci + k) * C
            cell = Image.new("RGB", (C, C), (34, 34, 40) if k == 0 else (30, 36, 34))
            sc = C / (2 * HALF * 0.8)
            e = Image.fromarray((enc * 255).astype(np.uint8)).resize((int(N * CELL * sc), int(N * CELL * sc)), Image.NEAREST)
            off = int(C / 2 - HALF * sc)
            col = Image.new("RGB", e.size, (40, 90, 140)); cell.paste(col, (off, off), e)
            cd = ImageDraw.Draw(cell)
            for (p, q) in segs:
                cd.line([(C / 2 + p[1] * sc, C / 2 - p[0] * sc), (C / 2 + q[1] * sc, C / 2 - q[0] * sc)], fill=(255, 235, 90), width=2)
            cd.line([(C/2-4, C/2), (C/2+4, C/2)], fill=(255, 80, 80)); cd.line([(C/2, C/2-4), (C/2, C/2+4)], fill=(255, 80, 80))
            cd.text((4, C - 44), f"closed {r_['closed_loops']} open {r_['open_chains']}\nfilled {r_['enclosed_cm2']} cm2  hull {r_['hull_cm2']}", fill=(220, 220, 220), font=F)
            cd.text((4, 2), "front ^   body-side >", fill=(150, 150, 150), font=F)
            img.paste(cell, (x0, y0))
img.save(W + "/sections.png")
print("OK")
