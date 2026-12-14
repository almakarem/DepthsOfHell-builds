"""grip53.py IN.glb OUT.glb [report] -- (k53, coordinator: at the ledger flick exit the pole touched neither hand ~f123-f149)
The Balance (stowed on handslot.l) is held RIGID in the left fist from GF0 (its pose relative to hand.l frozen at GREF), and
from GA it turns ABOUT THE LEFT PALM (smoothstep to GB) so its axis passes through the right palm too: both fists on the
pole up to the swap (swap52 then carries it in the right fist). Writes handslot.l of olivier_ledger only (GF0..GF1)."""
import os, sys, numpy as np
src = open(r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k45/wrap45.py").read()
exec(src.split("g = Glb(sys.argv[1])")[0].split('"""', 2)[2])
tk = open(r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k52/tuck52.py").read()
exec("def M4(p, q)" + tk.split("def M4(p, q)")[1].split("Mh = mount(book, SC)")[0])
E = lambda k, d: int(os.environ.get(k, d))
g = Glb(sys.argv[1]); rep = open(sys.argv[3], "w") if len(sys.argv) > 3 else sys.stdout
an = "olivier_ledger"; ti, T = clip_times(g, an); n = len(T)
TRACK = E("TRACK", 0); TRAMP = E("TRAMP", 6); TLO, THI = float(os.environ.get("TLO", -1.15)), float(os.environ.get("THI", 0.25))
GREF, GF0, GA, GB, GF1 = E("GREF", 120), E("GF0", 121), E("GA", 131), E("GB", 138), E("GF1", 143)
bal = MM[0]; Ml = mount(bal["stow"], bal["stow"]["scale"])
H = {s: world(g, an, "hand." + s, T) for s in "lr"}; Lp, Lq = world(g, an, "handslot.l", T)
loc = local_loc(g, an, "handslot.l", T).copy(); rot = local_rot(g, an, "handslot.l", T).copy()
off = np.linalg.inv(M4(*[x[GREF] for x in H["l"]])) @ M4(Lp[GREF], Lq[GREF]) @ Ml   # Balance in the left hand frame
palm = lambda s, i: H[s][0][i] + qmat(H[s][1][i]) @ IDEAL_W
def rotm(a, b):
    a = a / np.linalg.norm(a); b = b / np.linalg.norm(b); v = np.cross(a, b); c = a @ b; s = np.linalg.norm(v)
    if s < 1e-9: return np.eye(3)
    K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]) / s; th = np.arctan2(s, c)
    return np.eye(3) + np.sin(th) * K + (1 - np.cos(th)) * K @ K
def axang(R): return np.degrees(np.arccos(np.clip((np.trace(R) - 1) / 2, -1, 1)))
prev = None; pc = None; mx = 0
# (k53) twist about the pole's own axis + slide along it (both keep the left palm on the axis), eased over TW0..GF1, so that at
# the swap the Balance matches the generator's pose (= the right-hand mount): no 143 deg spin / 0.33 m slide after the swap
TW0 = E("TW0", 122); TWIST = E("TWIST", 1)
Brig1 = M4(*[x[GF1] for x in H["l"]]) @ off; Bg1 = M4(Lp[GF1], Lq[GF1]) @ Ml
D = np.linalg.inv(Brig1) @ Bg1; Dr = D[:3, :3] / np.linalg.norm(D[:3, 0])
phi = np.arctan2(Dr[0, 2] - Dr[2, 0], Dr[0, 0] + Dr[2, 2])   # twist about local y (swing-twist)
dy = D[1, 3]
print("twist to the generator pose at f%d: %.1f deg, slide %.3f (mount units)" % (GF1, np.degrees(phi), dy), file=rep)
def twist(f):
    k = ss((f - TW0) / max(1, GF1 - TW0)) if TWIST else 0.0
    c, s_ = np.cos(k * phi), np.sin(k * phi); M = np.eye(4); M[:3, :3] = [[c, 0, s_], [0, 1, 0], [-s_, 0, c]]; M[1, 3] = k * dy; return M
for f in range(GF0, GF1 + 1):
    Bw = M4(*[x[f] for x in H["l"]]) @ off @ twist(f)          # rigid in the left fist (+ the axis twist/slide)
    if TRACK:   # (k53 trial, not adopted: same slant, pole-top step 23.7 cm/frame) keep the generator's pole direction (slanting up to his right), slid so its axis runs through the left palm
        Bg = M4(Lp[f], Lq[f]) @ Ml; axg = Bg[:3, :3] @ np.array([0, 1.0, 0]); axg /= np.linalg.norm(axg); og = Bg[:3, 3]; pl_ = palm("l", f)
        sc_ = np.linalg.norm(Bg[:3, 0]); tt = (pl_ - og) @ axg; tc = np.clip(tt, TLO * sc_, THI * sc_)
        wt = ss((f - GF0 + 1) / max(1, TRAMP))   # ease from the rigid grip into the tracked one
        Bt = Bg.copy(); Bt[:3, 3] = og + (pl_ - og) - tc * axg
        q_ = slerp(m2q(Bw[:3, :3] / sc_), m2q(Bt[:3, :3] / sc_), wt); Bw = Bw.copy(); Bw[:3, :3] = qmat(q_) * sc_
        # pivot: keep the left palm at the same pole coordinate (along the axis) as in the tracked pose
        loc_p = np.linalg.inv(Bt[:3, :3]) @ (pl_ - Bt[:3, 3]); loc_p[0] = 0; loc_p[2] = 0
        Bw[:3, 3] = pl_ - Bw[:3, :3] @ loc_p
    w = ss((f - GA) / max(1, GB - GA))
    if w > 0:
        pl, pr = palm("l", f), palm("r", f); ax = Bw[:3, :3] @ np.array([0, 1.0, 0]); ax /= np.linalg.norm(ax)
        # foot of the left palm on the axis = pivot; target axis direction: towards the right palm, same sense as ax
        o = Bw[:3, 3]; piv = o + ((pl - o) @ ax) * ax; tgt = pr - piv
        if tgt @ ax < 0: tgt = -tgt
        Rf = rotm(ax, tgt); R_ = Rf if w >= 1 else None
        if w < 1:   # partial turn
            th = np.radians(axang(Rf)) * w; v = np.cross(ax, tgt); v /= max(np.linalg.norm(v), 1e-9)
            K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); R_ = np.eye(3) + np.sin(th) * K + (1 - np.cos(th)) * K @ K
        Bw = Bw.copy(); Bw[:3, :3] = R_ @ Bw[:3, :3]; Bw[:3, 3] = piv + R_ @ (o - piv)
        if f in (GA, (GA + GB) // 2, GB, GF1): print("f%d w %.2f turn %.1f deg" % (f, w, axang(Rf) * w), file=rep)
    L = np.linalg.inv(M4(*[x[f] for x in H["l"]])) @ Bw @ np.linalg.inv(Ml)
    loc[f] = L[:3, 3]; ql = m2q(L[:3, :3] / np.linalg.norm(L[:3, 0]))
    if prev is not None and ql @ prev < 0: ql = -ql
    rot[f] = ql; prev = ql
    c = Bw @ np.r_[0, 0.4, 0, 1]
    if pc is not None: mx = max(mx, np.linalg.norm(c[:3] - pc))
    pc = c[:3]
for path, arr, typ in (("translation", loc, "VEC3"), ("rotation", rot, "VEC4")):
    sm_ = g.channel(an, "handslot.l", path); out = g.new_acc(arr, typ)
    sm_["input"], sm_["output"], sm_["interpolation"] = ti, out, "LINEAR"
print("%s: Balance rigid in the left fist f%d-%d, turned about the left palm onto the right f%d-%d; max pole-top step %.1f cm/frame" % (an, GF0, GF1, GA, GB, 100 * mx), file=rep)
g.save(sys.argv[2])
