# strut_viz.py <dump.npz> <out.png> <frame> : both wings and her body at the game pitch, yaws 0 45 70 90 -70;
# membrane green, the frame's arm part (wing share) blue, its fingers (hand share) red; hips line yellow
import sys, math, numpy as np, cv2
D = np.load(sys.argv[1]); fi = int(sys.argv[3]); PX = 0.006
X = D["X"][fi]; B = D["body"][fi] if "body" in D.files else X; pos = {v: i for i, v in enumerate(D["allidx"])}
def sub(k): return np.array([pos[v] for v in D[k]])
tiles = []
for yaw in (0, 45, 70, 90, -70):
    y, p = math.radians(yaw), math.radians(38)
    d = np.array([-math.sin(y) * math.cos(p), math.cos(y) * math.cos(p), -math.sin(p)])
    u = np.cross(d, [0, 0, 1.0]); u /= np.linalg.norm(u); v = np.cross(u, d)
    pr = lambda C: np.stack([C @ u, -(C @ v)], 1)
    c0 = np.array([0, -1.5]); sh = (500, 420)
    o = np.array([pr(B).mean(0)[0] - 1.25, pr(B).min(0)[1] - 0.6])
    im = np.full(sh + (3,), 30, np.uint8)
    q = np.round((pr(B) - o) / PX).astype(int)
    ok = (q[:, 0] >= 0) & (q[:, 0] < sh[1]) & (q[:, 1] >= 0) & (q[:, 1] < sh[0]); im[q[ok, 1], q[ok, 0]] = (150, 150, 150)
    for s in "lr":
        F = X[sub(s + "_frame_idx")]; M = X[sub(s + "_memb_idx")]; h = D[s + "_frame_h"]
        for pts, tris, col in ((M, D[s + "_memb_tri"], (60, 160, 60)),):
            qq = np.round((pr(pts) - o) / PX).astype(np.int32)
            for t in tris: cv2.fillConvexPoly(im, qq[t], col)
        qq = np.round((pr(F) - o) / PX).astype(np.int32)
        for t in D[s + "_frame_tri"]:
            cv2.fillConvexPoly(im, qq[t], (60, 60, 220) if h[t].mean() >= 0.5 else (220, 120, 40))
    hz = D["HZ"][fi][0]; hq = np.round((pr(hz[None])[0] - o) / PX).astype(int)
    cv2.line(im, (0, hq[1]), (sh[1], hq[1]), (0, 230, 230), 1)
    cv2.putText(im, "yaw %d f%d" % (yaw, D["frames"][fi]), (5, 15), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 255), 1)
    tiles.append(im)
cv2.imwrite(sys.argv[2], np.concatenate(tiles, 1))
