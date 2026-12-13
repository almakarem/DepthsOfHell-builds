import numpy as np, json, sys
from PIL import Image, ImageDraw, ImageFont
W = sys.argv[1]
d = np.load(W + "/mesh.npz", allow_pickle=True); a = np.load(W + "/an.npz", allow_pickle=True)
bones = json.loads(str(d["bones"])); REG = [str(x) for x in a["REG"]]
M = {"raw": (d["V0"], a["Tg0"], a["tl0"]), "cur": (d["V1"], a["Tg1"], a["tl1"])}
B = lambda n, i=0: np.array(bones[n][i])
def labs(names): return [REG.index(x) for x in names if x in REG]
LIMBS = []
for S in "RL":
    s = "." + S.lower()
    LIMBS += [(f"{S}_upperarm", B("upperarm" + s), B("lowerarm" + s), labs([S + "_shoulder", S + "_upperarm", S + "_forearm"]), True, S),
              (f"{S}_forearm", B("lowerarm" + s), B("wrist" + s), labs([S + "_upperarm", S + "_forearm", S + "_hand"]), True, S),
              (f"{S}_thigh", B("upperleg" + s), B("lowerleg" + s), labs([S + "_thigh", S + "_shin"]), False, S),
              (f"{S}_shin", B("lowerleg" + s), B("foot" + s), labs([S + "_thigh", S + "_shin", S + "_foot"]), False, S)]
for S in "RL":
    s = "." + S.lower()
    for wn in ("wing", "wing_low"):
        A_ = B(wn + s); Bt = B(wn + s, 1)
        LIMBS.append((f"{S}_{wn}_root", A_, A_ + 0.5 * (Bt - A_), labs([r for r in REG if r != "cape"]), False, S))
LIMBS.append(("neck", B("chest", 1), B("head") + np.array([0, 0, 0.06]), labs([r for r in REG if r != "cape"]), False, ""))
NA = 72; ANG = np.arange(NA) * 2 * np.pi / NA; RMAX = 0.2
def slice_segs(name, P, n, keep_l, S):
    V, T, tl = M[name]
    keep = np.isin(tl, keep_l); s = (V - P) @ n; st = s[T]
    cr = keep & (st.min(1) < 0) & (st.max(1) > 0)
    e1 = np.array([0, -1.0, 0]); e1 = e1 - (e1 @ n) * n; e1 /= np.linalg.norm(e1)
    e2 = np.cross(n, e1)
    if S == "R": e2 = -e2
    segs = []
    for t in T[cr]:
        pts = []
        for i, j in ((0, 1), (1, 2), (2, 0)):
            si, sj = s[t[i]], s[t[j]]
            if (si < 0) != (sj < 0):
                u = si / (si - sj); p = V[t[i]] + u * (V[t[j]] - V[t[i]]); pts.append(((p - P) @ e1, (p - P) @ e2))
        if len(pts) == 2: segs.append(pts)
    return np.array(segs).reshape(-1, 2, 2)
def rays(segs):
    hits = np.zeros(NA, int)
    if len(segs) == 0: return hits
    A = segs[:, 0]; Bq = segs[:, 1]; Dd = Bq - A
    for k, th in enumerate(ANG):
        r = np.array([np.cos(th), np.sin(th)])
        # solve t*r = A + u*D ; t>0, 0<=u<=1
        den = r[0] * (-Dd[:, 1]) - r[1] * (-Dd[:, 0])
        ok = np.abs(den) > 1e-12
        t = (A[:, 0] * (-Dd[:, 1]) - A[:, 1] * (-Dd[:, 0])) / np.where(ok, den, 1)
        u = (r[0] * A[:, 1] - r[1] * A[:, 0]) / np.where(ok, den, 1)
        hits[k] = int((ok & (t > 0) & (t < RMAX) & (u >= 0) & (u <= 1)).sum())
    return hits
TS = np.round(np.linspace(0.1, 0.9, 9), 2)
res = {}
for (nm, A, Bp, kl, isarm, S) in LIMBS:
    n = (Bp - A) / np.linalg.norm(Bp - A)
    for name in ("raw", "cur"):
        rows = []
        for t in TS:
            h = rays(slice_segs(name, A + t * (Bp - A), n, kl, S))
            cov = float((h > 0).mean()); single = float((h == 1).mean())
            # open arcs: which quadrant is open (0=front 90=body-side 180=back 270=outer)
            q = {qn: float((h[(np.degrees(ANG) % 360 >= lo) & (np.degrees(ANG) % 360 < hi)] > 0).mean()) for qn, lo, hi in
                 (("front", 0, 45), ("front_body", 45, 90), ("body", 90, 135), ("back_body", 135, 180), ("back", 180, 225), ("back_out", 225, 270), ("outer", 270, 315), ("front_out", 315, 360))}
            rows.append({"t": float(t), "coverage": round(cov, 3), "one_layer": round(single, 3), "mean_layers": round(float(h.mean()), 2), "quadrants": {k: round(v, 2) for k, v in q.items()}, "hits": h.tolist()})
        res[f"{nm}_{name}"] = rows
        print(nm, name, "cov", [r["coverage"] for r in rows], "layers", [r["mean_layers"] for r in rows])
json.dump(res, open(W + "/coverage.json", "w"), indent=1)
# polar heat chart: per limb, raw | cur, rows t, columns angle; colour = hits (0 red, 1 orange, 2+ green)
F = ImageFont.truetype("arial.ttf", 12); FB = ImageFont.truetype("arialbd.ttf", 14)
cw, ch_ = 5, 14
names = [l[0] for l in LIMBS]
img = Image.new("RGB", (40 + 2 * (NA * cw + 20) + 130, 60 + len(names) * (len(TS) * ch_ + 26)), (18, 18, 22)); dr = ImageDraw.Draw(img)
dr.text((10, 6), "Ray coverage round each limb axis (72 rays, r<=20 cm). red = NO surface (open side / hole), orange = 1 surface only (no limb inside), green = 2+ layers", fill=(230, 230, 230), font=FB)
for k, lbl in enumerate(("RAW Tripo", "CURRENT (game)")):
    x0 = 130 + k * (NA * cw + 20)
    dr.text((x0, 26), lbl, fill=(255, 220, 120) if k == 0 else (140, 230, 255), font=FB)
    for a_, t_ in ((0, "front"), (18, "body-side"), (36, "back"), (54, "outer")):
        dr.text((x0 + a_ * cw, 42), t_, fill=(170, 170, 170), font=F)
for li, nm in enumerate(names):
    y0 = 60 + li * (len(TS) * ch_ + 26)
    dr.text((6, y0 + 30), nm + "\n(t 0.1 top\n -> 0.9)", fill=(230, 230, 230), font=F)
    for k, name in enumerate(("raw", "cur")):
        x0 = 130 + k * (NA * cw + 20)
        for ri, r in enumerate(res[f"{nm}_{name}"]):
            for ai, hv in enumerate(r["hits"]):
                col = (200, 40, 40) if hv == 0 else (230, 150, 40) if hv == 1 else (60, 170, 80)
                dr.rectangle([x0 + ai * cw, y0 + ri * ch_, x0 + ai * cw + cw - 1, y0 + ri * ch_ + ch_ - 2], fill=col)
            dr.text((x0 + NA * cw + 2 - (0 if k else 0), y0 + ri * ch_), f"{int(r['coverage']*100)}%" if k == 1 else "", fill=(220, 220, 220), font=F)
img.save(W + "/coverage.png"); print("OK")
