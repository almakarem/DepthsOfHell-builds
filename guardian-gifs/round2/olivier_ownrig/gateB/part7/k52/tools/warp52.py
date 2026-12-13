"""warp52.py IN.glb OUT.glb [report] -- (k52) Ledger flick exit: the Balance left the flick and swung from his left side to the
low two-fist hold before his belt in ~5 frames (handslot.l 0.17 m/frame at f124, pops gate 0.15; the full bake differs from a
ledger-only bake there). This RETIMES the whole clip (every channel of every bone, so no pose is changed, no prop leaves a
hand) over frames WA..WB: frame f samples the original at the time where the Balance's travel (its grip point plus a point 1 m up
the pole, arc length) has reached ss((f-WA)/(WB-WA)) of the window's total. Writes olivier_ledger only."""
import os, sys
import numpy as np
src = open(r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k45/wrap45.py").read()
exec(src.split("g = Glb(sys.argv[1])")[0].split('"""', 2)[2])
g = Glb(sys.argv[1]); rep = open(sys.argv[3], "w") if len(sys.argv) > 3 else sys.stdout
an = os.environ.get("WCLIP", "olivier_ledger"); A = int(os.environ.get("WA", 118)); B = int(os.environ.get("WB", 140))
ti, T = clip_times(g, an); n = len(T)
bal = MM[0]; st = bal["stow"]
Lp, Lq = world(g, an, "handslot.l", T)
up = np.array([qmat(q) @ (eul(st["rot"]) @ np.array([0, 1.0, 0]) * st["scale"]) for q in Lq])
KU = float(os.environ.get("WKU", 0.0)); X = np.c_[Lp, KU * up]   # grip travel plus KU x the pole-top swing
# (k52f: grip travel alone sped the left hand's turn to 21 deg/frame at f130, wrist gate) each frame's step is measured as
# grip step / VG plus the left hand's turn / VR (both normalised to a per-frame budget), so both are spread
VG = float(os.environ.get("WVG", 0.10)); VR = float(os.environ.get("WVR", 6.0))
_, Hq = world(g, an, "hand.l", T)
dr = np.degrees(2 * np.arccos(np.clip(np.abs(np.sum(Hq[A + 1:B + 1] * Hq[A:B], 1)), 0, 1)))
d = np.r_[0, np.hypot(np.linalg.norm(np.diff(X[A:B + 1], axis=0), axis=1) / VG, dr / VR)]; s = np.cumsum(d); S = s[-1]
def ss(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
tau = np.arange(n, dtype=float)
for f in range(A + 1, B):
    tgt = S * ss((f - A) / (B - A)); tau[f] = A + np.interp(tgt, s, np.arange(B - A + 1))
def slerp(a, b, t):
    if a @ b < 0: b = -b
    dd = np.clip(a @ b, -1, 1)
    if dd > 0.9995: q = a + t * (b - a); return q / np.linalg.norm(q)
    th = np.arccos(dd); return (np.sin((1 - t) * th) * a + np.sin(t * th) * b) / np.sin(th)
anim = g.anims[an]; done = {}
for ch in anim["channels"]:
    si = ch["sampler"]
    if si in done: continue
    sm = anim["samplers"][si]; tin = g.acc(sm["input"]); V = g.acc(sm["output"]).copy()
    if len(tin) != n or len(V) != n: done[si] = 0; continue
    path = ch["target"]["path"]; W = V.copy()
    for f in range(A + 1, B):
        i0 = int(np.floor(tau[f])); u = tau[f] - i0; i1 = min(i0 + 1, n - 1)
        W[f] = slerp(V[i0] / np.linalg.norm(V[i0]), V[i1] / np.linalg.norm(V[i1]), u) if path == "rotation" else (1 - u) * V[i0] + u * V[i1]
    typ = {1: "SCALAR", 3: "VEC3", 4: "VEC4"}[V.shape[1] if V.ndim > 1 else 1]
    sm["output"] = g.new_acc(W, typ); done[si] = 1
Lp2, _ = world(g, an, "handslot.l", T)
v0 = np.linalg.norm(np.diff(Lp[A - 2:B + 3], axis=0), axis=1); v1 = np.linalg.norm(np.diff(Lp2[A - 2:B + 3], axis=0), axis=1)
print("%s: retimed f%d-%d (%d samplers); Balance travel %.2f m; handslot.l max step %.3f -> %.3f m/frame" % (an, A, B, sum(done.values()), S, v0.max(), v1.max()), file=rep)
print("  tau " + " ".join("%d:%.1f" % (f, tau[f]) for f in range(A, B + 1)), file=rep)
g.save(sys.argv[2])
