"""snap50.py IN.glb OUT.glb [report] -- k50 r6 HIGH (Tithe ledger swap pop): the open ledger goes and the closed one
comes on ONE frame (mob_models swap olivier_tithe S for both). From that frame the left hand slot is keyed so the
closed book starts exactly where the open book was (same frame: spine at the open book's spine, covers on its
left half, its scale shrunk to the open book's page size SNAP_S0) = the right half 'snapped' onto the left, then
over SNAP_N frames it grows (slot scale) and glides into its hand mount (smoothstep). Writes handslot.l
translation/rotation/scale of olivier_tithe only. SNAP_DRY=1 prints, writes nothing."""
import os, sys, json
import numpy as np
src = open(r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k48/tuck48.py").read()
exec(src.split("Mh = mount(book, SC)")[0].split('"""', 2)[2].replace("g = Glb(sys.argv[1]); rep = open(sys.argv[3], \"w\") if len(sys.argv) > 3 else sys.stdout", "g = Glb(sys.argv[1])"))
rep = open(sys.argv[3], "w") if len(sys.argv) > 3 else sys.stdout
S = float(os.environ.get("SNAP_S", 0.6759)); N = int(os.environ.get("SNAP_N", 10)); S0 = float(os.environ.get("SNAP_S0", 0.55))
op = next(h for h in MM if "ledger_open" in h["glb"])
an = "olivier_tithe"
ti, T = clip_times(g, an); n = len(T)
Sp, Sq = world(g, an, "handslot.l", T); Hp, Hq = world(g, an, "hand.l", T)
loc = local_loc(g, an, "handslot.l", T).copy(); rot = local_rot(g, an, "handslot.l", T).copy(); scl = np.ones((n, 3))
fS = int(np.ceil(S * (n - 1) - 1e-6))
Mh = mount(book, SC); Mo = mount(op, op["scale"])
c_open = np.array([0.0, 0.0, -0.01])
prev = None; pc = None; travel = []
for f in range(n):
    B0 = M4(Sp[f], Sq[f]) @ Mh
    O = M4(Sp[f], Sq[f]) @ Mo
    if f < fS:
        if f >= fS - 8: print("f%d hand %s open centre %s closed-in-hand centre %s" % (f, np.round(Hp[f], 3), np.round((O @ np.r_[c_open, 1])[:3], 3), np.round((B0 @ np.r_[c_loc, 1])[:3], 3)), file=rep)
        continue
    w = 1 - ss((f - fS) / max(N, 1))
    # the start pose: the open book's own frame (spine at its origin, pages along -x for the closed book) at scale S0
    Ro = O[:3, :3] / op["scale"]
    Rh = B0[:3, :3] / SC
    q = slerp(m2q(Rh), m2q(Ro), w); R = qmat(q)
    s = (1 - w) * SC + w * S0
    o_start = O[:3, 3]; o_hand = B0[:3, 3]
    c_start = o_start + Ro @ (S0 * c_loc); c_hand = (B0 @ np.r_[c_loc, 1])[:3]
    c = (1 - w) * c_hand + w * c_start
    Bw = np.eye(4); Bw[:3, :3] = R * s; Bw[:3, 3] = c - R @ (s * c_loc)
    L = np.linalg.inv(M4(Hp[f], Hq[f])) @ Bw @ np.linalg.inv(Mh)
    k = np.linalg.norm(L[:3, 0])
    loc[f] = L[:3, 3]; ql = m2q(L[:3, :3] / k); scl[f] = k
    if prev is not None and ql @ prev < 0: ql = -ql
    rot[f] = ql; prev = ql
    if pc is not None: travel.append(np.linalg.norm(c - pc))
    pc = c
    if f <= fS + N + 2: print("f%d w %.2f scale %.3f hand %s book centre %s" % (f, w, s, np.round(Hp[f], 3), np.round(c, 3)), file=rep)
print("%s: swap frame f%d (S %.3f, n %d), fold-in %d frames, start scale %.2f -> %.4f, max centre step %.1f cm/frame" % (an, fS, S, n, N, S0, SC, 100 * max(travel)), file=rep)
# (k50) the game swaps the books at S * length; S is set just under frame fS's time (SNAP_S 0.6759 = f73 - 0.00005 s)
# and an extra key 0.1 ms before fS holds the ORIGINAL slot (the open book rides it up to the swap): no linear
# in-between of the old and the snapped slot (the first trial showed the closed book at his chest for one frame)
T2 = np.insert(np.asarray(T, float), fS, T[fS] - 1e-4)
o_loc = local_loc(g, an, "handslot.l", T); o_rot = local_rot(g, an, "handslot.l", T)
loc2 = np.insert(loc, fS, o_loc[fS], axis=0); rot2 = np.insert(rot, fS, o_rot[fS] * (1 if o_rot[fS] @ rot[fS - 1] >= 0 else -1), axis=0)
scl2 = np.insert(scl, fS, np.ones(3), axis=0)
print("swap at %.5f s (S x length), key %.5f s holds the hand slot, %.5f s the folded book" % (S * (T[-1] - T[0]) + T[0], T2[fS], T2[fS + 1]), file=rep)
if not os.environ.get("SNAP_DRY"):
    ti2 = g.new_acc(T2.reshape(-1, 1), "SCALAR")
    for path, arr, typ in (("translation", loc2, "VEC3"), ("rotation", rot2, "VEC4"), ("scale", scl2, "VEC3")):
        sm_ = g.channel(an, "handslot.l", path); out = g.new_acc(arr, typ)
        if sm_ is None:
            a_ = g.anims[an]; a_["samplers"].append({"input": ti2, "output": out, "interpolation": "LINEAR"})
            a_["channels"].append({"sampler": len(a_["samplers"]) - 1, "target": {"node": g.idx["handslot.l"], "path": path}})
        else:
            sm_["input"], sm_["output"], sm_["interpolation"] = ti2, out, "LINEAR"
    g.save(sys.argv[2])
