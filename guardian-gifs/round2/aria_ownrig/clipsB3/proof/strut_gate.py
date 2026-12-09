# strut_gate.py <dump.npz> <out.json> [viz_dir]: Aria's wing-finger strut gate (run).
# At the game camera's pitch (38 deg down, orthographic) from yaw 0 (facing), +-45, +-70 and +-90, every
# frame: each wing's fingers (its frame piece -- arm, thumb hook, four fingers and their claws, one loose
# piece -- below 1.70 m at rest: the four fingers from just under the wrist to the claw tips) are drawn at 0.5 cm a
# pixel against the membrane's silhouette. Every connected run of finger pixels more than FREE (2.5 cm, about
# a finger's half-width) off the membrane is a free strut: its length (extent along its own main axis), its width, and whether it reaches
# below her hips (world z of its lowest vertex). Gate: no free strut longer than LMAX (0.25 m).
import sys, json, math, os
import numpy as np, cv2
A = sys.argv[1:]; D = np.load(A[0]); OUT = A[1]; VIZ = A[2] if len(A) > 2 else None
REST = np.load(os.environ.get("REST", os.path.join(os.path.dirname(os.path.abspath(__file__)), "rest.npy")))[:, :3]
MODE = os.environ.get("MODE", "free"); STRETCH = float(os.environ.get("STRETCH", 1.5)); THIN = float(os.environ.get("THIN", 0.08))
FREE = float(os.environ.get("FREE", 0.02)); PX = 0.005; LMAX = float(os.environ.get("LMAX", 0.25)); PITCH = 38.0
YAWS = [0, 45, -45, 70, -70, 90, -90]
X = D["X"]; allidx = D["allidx"]; pos = {v: i for i, v in enumerate(allidx)}
def sub(key): return np.array([pos[v] for v in D[key]])
P = {}
for s in "lr":
    P[s] = dict(f=sub(s + "_frame_idx"), ft=D[s + "_frame_tri"], fh=D[s + "_frame_h"], m=sub(s + "_memb_idx"), mt=D[s + "_memb_tri"])
    # the fingers: the frame piece below 1.70 m at rest (the arm, root to elbow to wrist, and the thumb's hook lie
    # above it; the four fingers fan down from the wrist to their claws), whatever their share
    rz = REST[D[s + "_frame_idx"], 2]
    Rm = REST[D[s + "_memb_idx"]]; t_ = D[s + "_memb_tri"]
    P[s]["mrest"] = np.maximum(np.stack([np.linalg.norm(Rm[t_[:, a]] - Rm[t_[:, b]], axis=1) for a, b in ((0, 1), (1, 2), (2, 0))], 1), 1e-4)
    P[s]["fing"] = P[s]["ft"][np.all(rz[P[s]["ft"]] < 1.70, axis=1)]
def basis(yaw):
    y, p = math.radians(yaw), math.radians(PITCH)
    d = np.array([-math.sin(y) * math.cos(p), math.cos(y) * math.cos(p), -math.sin(p)])  # Rz(yaw) Rx(-pitch) (0,1,0)
    u = np.cross(d, [0, 0, 1.0]); u /= np.linalg.norm(u); v = np.cross(u, d)
    return d, u, v
def raster(pts, tris, o, shape):
    m = np.zeros(shape, np.uint8)
    q = np.round((pts - o) / PX).astype(np.int32)
    for t in tris: cv2.fillConvexPoly(m, q[t], 1)
    return m
res = {}; worst = {}
for yaw in YAWS:
    d, u, v = basis(yaw)
    for fi in range(len(X)):
        C = X[fi]; hz = D["HZ"][fi][0][2]
        for s in "lr":
            pr = P[s]
            F2 = np.stack([C[pr["f"]] @ u, -(C[pr["f"]] @ v)], 1); M2 = np.stack([C[pr["m"]] @ u, -(C[pr["m"]] @ v)], 1)
            lo = np.minimum(F2.min(0), M2.min(0)) - 0.05; hi = np.maximum(F2.max(0), M2.max(0)) + 0.05
            shape = (int((hi[1] - lo[1]) / PX) + 1, int((hi[0] - lo[0]) / PX) + 1)
            # the membrane proper: its triangles not torn into slivers (no edge stretched past STRETCH x its rest length)
            Cm = C[pr["m"]]; t_ = pr["mt"]
            el = np.stack([np.linalg.norm(Cm[t_[:, a]] - Cm[t_[:, b]], axis=1) for a, b in ((0, 1), (1, 2), (2, 0))], 1)
            mt_ok = t_[(el / pr["mrest"]).max(1) <= STRETCH]
            mm = raster(M2, mt_ok, lo, shape)
            fm = raster(F2, pr["fing"], lo, shape)
            if MODE == "thin":
                # a lone line: the part of the wing's silhouette (membrane and fingers) narrower than THIN (8 cm)
                # -- what an opening with a THIN-wide disc removes -- that holds finger pixels
                sil = (mm | fm).astype(np.uint8)
                k_ = int(round(THIN / PX)) | 1
                op = cv2.morphologyEx(sil, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k_, k_)))
                outm = (sil & (1 - op)).astype(np.uint8)
                n0, l0 = cv2.connectedComponents(outm, connectivity=8)
                keep = np.unique(l0[(outm > 0) & (fm > 0)])
                outm = np.isin(l0, keep[keep > 0]).astype(np.uint8)
                mm = op
            else:
                # free: farther than FREE from the membrane's silhouette
                dist = cv2.distanceTransform((1 - mm).astype(np.uint8), cv2.DIST_L2, 5) * PX
                mm = (dist <= FREE).astype(np.uint8)
                outm = (fm & (1 - mm)).astype(np.uint8)
            n, labm = cv2.connectedComponents(outm, connectivity=8)
            best = (0.0, 0.0, None, 9.0)
            qv = np.round((F2 - lo) / PX).astype(int)
            for k in range(1, n):
                ys, xs = np.nonzero(labm == k)
                if len(xs) < 4: continue
                pts = np.stack([xs, ys], 1).astype(float); c = pts - pts.mean(0)
                w, V_ = np.linalg.eigh(c.T @ c); ax = V_[:, 1]; bx = V_[:, 0]
                L = (np.ptp(c @ ax) + 1) * PX; Wd = (np.ptp(c @ bx) + 1) * PX
                if L > best[0]:
                    # its finger vertices: the lowest world z
                    inside = (qv[:, 1] >= 0) & (qv[:, 1] < shape[0]) & (qv[:, 0] >= 0) & (qv[:, 0] < shape[1])
                    hit = np.zeros(len(qv), bool); hit[inside] = labm[qv[inside, 1], qv[inside, 0]] == k
                    zmin = float(C[pr["f"]][hit][:, 2].min()) if hit.any() else 9.0
                    best = (L, Wd, k, zmin - hz)
            key = "yaw%+d" % yaw
            r = res.setdefault(key, {"max_len": 0.0})
            if best[0] > r["max_len"]:
                r.update(max_len=round(best[0], 3), width=round(best[1], 3), frame=int(D["frames"][fi]), wing=s, below_hips=round(-best[3], 3), low_vs_hips=round(best[3], 3))
                if VIZ:
                    im = np.zeros(shape + (3,), np.uint8); im[mm > 0] = (60, 140, 60); im[fm > 0] = (60, 60, 200); im[outm > 0] = (0, 220, 255)
                    if best[2]: im[labm == best[2]] = (0, 0, 255)
                    cv2.imwrite(os.path.join(VIZ, "strut_%s.png" % key), im)
            r.setdefault("per_frame", [0.0] * len(X))
            r["per_frame"][fi] = max(r["per_frame"][fi], round(best[0], 3))
fails = 0
for k, r in res.items():
    nf = sum(1 for x in r["per_frame"] if x > LMAX); r["frames_over"] = nf; fails += nf
    print("STRUT %-7s max free finger %.3f m (width %.3f, wing %s, f%d, its lowest vertex %+.2f m vs the hips, + = above) frames over %.2f: %d"
          % (k, r["max_len"], r.get("width", 0), r.get("wing", "-"), r.get("frame", -1), r.get("below_hips", 0) * -1, LMAX, nf))
print("STRUT_FAILS", fails)
json.dump(res, open(OUT, "w"), indent=1)
