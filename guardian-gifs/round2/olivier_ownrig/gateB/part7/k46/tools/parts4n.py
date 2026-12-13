# parts4n.py <parts4.npz> <old dump (k40c idle f0)> <new dump (k45d idle f0)> <out.npz>
# The k44 rig's dumps drop 3958 hand-shell verts, so parts4's vertex indices no longer line up (strut4b then classified
# the wrong verts: wing-tip counts of 0 were an artefact). Re-index parts4 by nearest neighbour on an unchanged pose.
import sys, numpy as np
def q(A, B):
    A = A.astype(np.float32); B = B.astype(np.float32); d = np.empty(len(B)); n = np.empty(len(B), int); a2 = (A * A).sum(1)
    for s in range(0, len(B), 256):
        b = B[s:s + 256]; D = a2[None] - 2 * b @ A.T + (b * b).sum(1)[:, None]; n[s:s + 256] = D.argmin(1)
    d = np.linalg.norm(A[n] - B, axis=1); return d, n
P = np.load(sys.argv[1]); C0 = np.load(sys.argv[2]).astype(float); C1 = np.load(sys.argv[3]).astype(float)
d, nn = q(C0, C1)            # new vert -> old vert
print("new %d old %d; match <1mm %.4f, <5mm %.4f, max %.3f m" % (len(C1), len(C0), (d < 1e-3).mean(), (d < 5e-3).mean(), d.max()))
d2, nn2 = q(C1, C0)          # old vert -> new vert
o2n = np.where(d2 < 1e-3, nn2, -1)
T = o2n[P["T"]]; keep = (T >= 0).all(1); T = T[keep]
print("faces kept %d / %d" % (keep.sum(), len(keep)))
cls = P["cls"][nn]; tip = P["tip"][nn]
for c in range(5): print("cls", c, "old", (P["cls"] == c).sum(), "new", (cls == c).sum())
print("tip old", P["tip"].sum(), "new", tip.sum())
np.savez(sys.argv[4], T=T, cls=cls, tip=tip, **{k: P[k] for k in P.files if k not in ("T", "cls", "tip")})
