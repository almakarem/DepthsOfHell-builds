"""sec47.py RIG.glb: forearm cross-section at t (elbow->wrist) per arm: limb-section hull area (cm2) and angular coverage, body mesh"""
import sys, numpy as np
sys.path.insert(0, r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k34c/eg")
from forearm_twist import Glb, qrot, qmul
def hull_area(q):
    q = sorted(map(tuple, q)); cr = lambda o, a, b: (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lo, up = [], []
    for x in q:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], x) <= 0: lo.pop()
        lo.append(x)
    for x in reversed(q):
        while len(up) >= 2 and cr(up[-2], up[-1], x) <= 0: up.pop()
        up.append(x)
    h = np.array(lo[:-1] + up[:-1]); return 0.5 * abs(np.dot(h[:, 0], np.roll(h[:, 1], 1)) - np.dot(h[:, 1], np.roll(h[:, 0], 1)))
A = Glb(sys.argv[1]); t = float(sys.argv[2]) if len(sys.argv) > 2 else 0.6
nd = [n for n in A.nodes if n.get("name") == "olivier" and "skin" in n][0]; p = A.j["meshes"][nd["mesh"]]["primitives"][0]
P = A.acc(p["attributes"]["POSITION"]); I = A.acc(p["indices"]).astype(int).reshape(-1, 3)
def rw(n):
    ch = []; i = A.idx[n]
    while i is not None: ch.append(A.names[i]); i = A.parent.get(i)
    pp = np.zeros(3); r = np.array([0, 0, 0, 1.])
    for nm in reversed(ch):
        nd_ = A.nodes[A.idx[nm]]; pp = pp + qrot(r[None], np.array(nd_.get("translation", [0, 0, 0]), float)[None])[0]; r = qmul(r[None], np.array(nd_.get("rotation", [0, 0, 0, 1]), float)[None])[0]
    return pp
for s in "rl":
    e, w = rw("lowerarm." + s), rw("hand." + s); n = (w - e) / np.linalg.norm(w - e); c = e + t * (w - e)
    d = (P - c) @ n; T = I[(np.ptp(np.sign(d[I]), axis=1) > 0)]
    pts = []
    for tri in T:
        for a, b in ((0, 1), (1, 2), (2, 0)):
            da, db = d[tri[a]], d[tri[b]]
            if (da > 0) != (db > 0): pts.append(P[tri[a]] + (P[tri[b]] - P[tri[a]]) * da / (da - db))
    pts = np.array(pts); r = np.linalg.norm((pts - c) - np.outer((pts - c) @ n, n), axis=1); pts = pts[r < float(__import__("os").environ.get("RMAX", 0.06))]
    u = np.cross(n, [0, 0, 1.0]); u /= np.linalg.norm(u); v = np.cross(n, u); q = np.c_[(pts - c) @ u, (pts - c) @ v]
    ang = np.degrees(np.arctan2(q[:, 1], q[:, 0])); cov = len(np.unique((ang // 10).astype(int))) * 10
    print("forearm %s t=%.1f: %d section points within 6 cm of the axis, hull %.1f cm2, angular coverage %d deg" % (s, t, len(q), 1e4 * hull_area(q) if len(q) > 3 else 0, cov))
