"""fvol.py <parts4.npz> <co dir> [clips]: forearm/sleeve cross-section through the twist, both arms.
Rest verts within R of the elbow->wrist segment (t 0.1..1.0, from the rig's binds; Blender coords),
per frame (dumps every 2nd frame) the axis = band centroids (t 0.1-0.3 -> 0.8-1.0); per band (4 bands)
the mean and 10th-percentile radius about that axis vs the same at rest. Wrung = band mean < 0.85 or p10 < 0.75."""
import sys, glob, os
import numpy as np
d = np.load(sys.argv[1]); rest = d["rest"]; co = sys.argv[2]; only = sys.argv[3].split(",") if len(sys.argv) > 3 else None
ARM = {"r": ((-0.42, 0.05, 1.53), (-0.575, -0.06, 1.27)), "l": ((0.42, 0.05, 1.53), (0.575, -0.06, 1.27))}
R = 0.13
EDG = [0.1, 0.3, 0.55, 0.8, 1.0]
sel = {}
for s, (e, w) in ARM.items():
    e, w = np.array(e), np.array(w); ax = w - e; L = np.linalg.norm(ax)
    t = (rest - e) @ ax / L**2; rad = np.linalg.norm(rest - e - np.outer(t, ax), axis=1)
    m = (t > EDG[0]) & (t < EDG[-1]) & (rad < R)
    idx = np.where(m)[0]; sel[s] = (idx, t[idx])


def prof(P, t):
    c1 = P[(t < 0.3)].mean(0); c2 = P[(t > 0.8)].mean(0); ax = c2 - c1; ax /= np.linalg.norm(ax)
    out = []
    for a, b in zip(EDG[:-1], EDG[1:]):
        Q = P[(t >= a) & (t < b)]; c = Q.mean(0); v = Q - c; r = np.linalg.norm(v - np.outer(v @ ax, ax), axis=1)
        out.append((r.mean(), np.percentile(r, 10)))
    return np.array(out)


base = {s: prof(rest[i], t) for s, (i, t) in sel.items()}
print("verts r %d l %d; rest mean radii r %s l %s" % (len(sel["r"][0]), len(sel["l"][0]), np.round(base["r"][:, 0], 3), np.round(base["l"][:, 0], 3)))
fs = sorted(glob.glob(os.path.join(co, "*_f*.npy")))
clips = sorted({os.path.basename(f).rsplit("_f", 1)[0] for f in fs})
bad = 0
for c in clips:
    if only and c not in only: continue
    row = {}
    for s, (i, t) in sel.items():
        mn, p10, fw = 9, 9, None
        for f in sorted(glob.glob(os.path.join(co, c + "_f*.npy"))):
            P = np.load(f)[i]; pr = prof(P, t) / base[s]
            if pr[:, 0].min() < mn: mn = pr[:, 0].min(); fw = (os.path.basename(f)[:-4].rsplit("_f", 1)[1], int(pr[:, 0].argmin()))
            p10 = min(p10, pr[:, 1].min())
        row[s] = (mn, p10, fw)
        bad += (mn < 0.85) or (p10 < 0.75)
    print("%-10s r mean %.2f p10 %.2f @f%s band%d | l mean %.2f p10 %.2f @f%s band%d" % (c, row["r"][0], row["r"][1], row["r"][2][0], row["r"][2][1], row["l"][0], row["l"][1], row["l"][2][0], row["l"][2][1]))
print("fvol: %s" % ("WRUNG (%d clip-arms)" % bad if bad else "PASS (no band < 0.85 mean / 0.75 p10)"))
