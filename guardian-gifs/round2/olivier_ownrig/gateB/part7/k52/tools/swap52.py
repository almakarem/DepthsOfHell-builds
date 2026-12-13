"""swap52.py IN.glb OUT.glb [report] -- (k52, blocker 4) Ledger flick exit: the Balance passes from the left fist (its stow on
handslot.l) to the right (its mount on handslot.r) at the swap fraction (0.92). The two poses were ~17 cm apart at the swap
frame, so the whole Balance (and its pans) jumped. Here handslot.r is keyed from SWF0 so that, up to SWE0 (just past the swap),
the Balance on the right slot sits exactly where the stowed one sat in the left fist, then eases (smoothstep) to the right-hand
mount by the clip end. Writes handslot.r translation + rotation of olivier_ledger only."""
import os, sys
import numpy as np
src = open(r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k45/wrap45.py").read()
exec(src.split("g = Glb(sys.argv[1])")[0].split('"""', 2)[2])
tk = open(r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k52/tuck52.py").read()
exec("def M4(p, q)" + tk.split("def M4(p, q)")[1].split("Mh = mount(book, SC)")[0])   # M4, mount, m2q, slerp, ss
g = Glb(sys.argv[1]); rep = open(sys.argv[3], "w") if len(sys.argv) > 3 else sys.stdout
an = os.environ.get("SWCLIP", "olivier_ledger"); F0 = int(os.environ.get("SWF0", 143)); E0 = int(os.environ.get("SWE0", 144)); E1 = int(os.environ.get("SWE1", -1))
bal = MM[0]; SC = bal["scale"]; Mr = mount(bal, SC); Ml = mount(bal["stow"], bal["stow"]["scale"])
ti, T = clip_times(g, an); n = len(T); E1 = n - 1 if E1 < 0 else E1
Lp, Lq = world(g, an, "handslot.l", T); Rp, Rq = world(g, an, "handslot.r", T); Hp, Hq = world(g, an, "hand.r", T)
loc = local_loc(g, an, "handslot.r", T).copy(); rot = local_rot(g, an, "handslot.r", T).copy(); prev = None; mx = 0; pc = None
# carried: from F0 the Balance rides RIGIDLY in the right fist where the left fist held it (both fists on the pole at
# different points), then slides through the right fist to its mount over E0..E1 (smoothstep)
Q0 = np.linalg.inv(M4(Rp[F0], Rq[F0])) @ (M4(Lp[F0], Lq[F0]) @ Ml)
d0 = np.linalg.inv(Mr) @ Q0; print("offset at F0 in the mount frame: %.3f m, %.1f deg; along the pole %.3f m" % (np.linalg.norm(Q0[:3, 3] - Mr[:3, 3]),
    np.degrees(np.arccos(np.clip((np.trace(d0[:3, :3] / np.linalg.norm(d0[:3, 0])) - 1) / 2, -1, 1))), abs((Q0[:3, 3] - Mr[:3, 3]) @ (Mr[:3, :3] @ np.array([0, 1.0, 0]) / SC))), file=rep)
for f in range(F0, n):
    w = ss((f - E0) / max(1, E1 - E0))
    Bl = M4(Lp[f], Lq[f]) @ Ml; Br = M4(Rp[f], Rq[f]) @ Mr; Sr = M4(Rp[f], Rq[f])
    q = slerp(m2q(Q0[:3, :3] / SC), m2q(Mr[:3, :3] / SC), w); cl = (1 - w) * Q0[:3, 3] + w * Mr[:3, 3]
    Bw = Sr @ np.r_[np.c_[qmat(q) * SC, cl], [[0, 0, 0, 1]]]; c = Bw[:3, 3]
    L = np.linalg.inv(M4(Hp[f], Hq[f])) @ Bw @ np.linalg.inv(Mr)
    loc[f] = L[:3, 3]; ql = m2q(L[:3, :3] / np.linalg.norm(L[:3, 0]))
    if prev is not None and ql @ prev < 0: ql = -ql
    rot[f] = ql; prev = ql
    if pc is not None: mx = max(mx, np.linalg.norm(c - pc))
    pc = c
    if f in (F0, E0 - 1, E0, E0 + 1, (E0 + E1) // 2, E1): print("f%d w %.2f origin gap l-r %.3f m" % (f, w, np.linalg.norm(Bl[:3, 3] - Br[:3, 3])), file=rep)
# (k52d pops: the empty right slot jumped 0.17 m at F0) the right slot eases into the carry over FB..F0 (the quill is
# stowed at 0.9 = f140.4, the slot carries nothing visible there)
FB = int(os.environ.get("SWFB", 141))
for f in range(FB, F0):
    w2 = (f - FB + 1) / (F0 - FB + 1); Sr = M4(Rp[f], Rq[f])
    L = np.linalg.inv(M4(Hp[f], Hq[f])) @ (Sr @ Q0) @ np.linalg.inv(Mr)
    qc = m2q(L[:3, :3] / np.linalg.norm(L[:3, 0])); q0 = rot[f] / np.linalg.norm(rot[f])
    loc[f] = (1 - w2) * loc[f] + w2 * L[:3, 3]; rot[f] = slerp(q0, qc, w2)
for path, arr, typ in (("translation", loc, "VEC3"), ("rotation", rot, "VEC4")):
    sm_ = g.channel(an, "handslot.r", path); out = g.new_acc(arr, typ)
    sm_["input"], sm_["output"], sm_["interpolation"] = ti, out, "LINEAR"
print("%s: Balance handed l->r f%d-%d (held at the stow pose to f%d), max origin step %.1f cm/frame" % (an, F0, E1, E0, 100 * mx), file=rep)
g.save(sys.argv[2])
