"""delface.py ORIG_k42.glb COLLAPSED_k43.glb OUT.glb R G B -- k44: the Tripo hand shell DELETED, not collapsed.
The vertices k43's hidehand.py collapsed (moved) are found by comparing the two files; every body triangle that uses
any of them is dropped from the index buffer (a new index accessor), and ALL positions are restored to the original
(no degenerate or stretched triangles). The malakar hands' texture is replaced by one smooth even skin tone (R G B,
sRGB, sampled from his face). Nodes, skins, IBMs, vertex attributes are untouched."""
import sys, io, struct, json; sys.path.insert(0, "C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k34c/eg")
from forearm_twist import Glb
import numpy as np
from PIL import Image
A = Glb(sys.argv[1]); Bg = Glb(sys.argv[2]); col = tuple(int(v) for v in sys.argv[4:7])
nd = [n for n in A.nodes if n.get("name") == "olivier" and "skin" in n][0]
p = A.j["meshes"][nd["mesh"]]["primitives"][0]
pb = Bg.j["meshes"][nd["mesh"]]["primitives"][0]
PA = A.acc(p["attributes"]["POSITION"]); PB = Bg.acc(pb["attributes"]["POSITION"])
moved = np.abs(PA - PB).max(1) > 1e-7
ia = A.j["accessors"][p["indices"]]
I = A.acc(p["indices"]).astype(np.int64).reshape(-1, 3)
keep = ~moved[I].any(1)
# (k44 v2) the shell's leftover fragments k43 missed (the open old fingers splayed wider than its 0.09 m zone): every
# body island skinned >= 0.85 to the forearm family (lowerarm, wrist, forearm_tw) with >= 85 % of its vertices past the
# wrist inside the hand zone (hand frame y -0.03..0.25, radius < 0.14) is dropped whole. The sleeve and cuff islands
# reach back up the forearm (y < -0.03) and are kept.
from forearm_twist import qrot, qconj, qmul
def rw(n):
    ch = []; i = A.idx[n]
    while i is not None: ch.append(A.names[i]); i = A.parent.get(i)
    pp = np.zeros(3); r = np.array([0, 0, 0, 1.])
    for nm in reversed(ch):
        nd_ = A.nodes[A.idx[nm]]; pp = pp + qrot(r[None], np.array(nd_.get("translation", [0, 0, 0]), float)[None])[0]; r = qmul(r[None], np.array(nd_.get("rotation", [0, 0, 0, 1]), float)[None])[0]
    return pp, r
import os
ZY, ZR, ZF_ = float(os.environ.get("ZY", -0.03)), float(os.environ.get("ZR", 0.14)), float(os.environ.get("ZF", 0.85))
joints = [A.names[j] for j in A.j["skins"][nd["skin"]]["joints"]]
W8 = np.zeros((len(PA), len(joints)))
for k in (0, 1):
    if "JOINTS_%d" % k in p["attributes"]:
        Jk = A.acc(p["attributes"]["JOINTS_%d" % k]).astype(int); Wk = A.acc(p["attributes"]["WEIGHTS_%d" % k])
        for c in range(4): np.add.at(W8, (np.arange(len(PA)), Jk[:, c]), Wk[:, c])
par = np.arange(len(PA))
def find(a):
    while par[a] != a: par[a] = par[par[a]]; a = par[a]
    return a
for a_, b_, c_ in I[keep]: ra = find(a_); par[find(b_)] = ra; par[find(c_)] = ra
lab = np.array([find(i) for i in range(len(PA))])
used = np.zeros(len(PA), bool); used[I[keep].ravel()] = True
drop = np.zeros(len(PA), bool); nisl = 0
for s in "rl":
    hp, hr = rw("hand." + s)
    WF = sum(W8[:, joints.index(b_ + "." + s)] for b_ in ("lowerarm", "wrist", "forearm_tw") if b_ + "." + s in joints)
    loc = qrot(np.tile(qconj(hr[None]), (len(PA), 1)), PA - hp)
    zone = (loc[:, 1] > ZY) & (loc[:, 1] < 0.25) & (np.linalg.norm(loc[:, [0, 2]], axis=1) < ZR)
    for L in np.unique(lab[used & zone & (WF > 0.5)]):
        isl = (lab == L) & used
        if zone[isl].mean() >= ZF_ and WF[isl].mean() >= 0.85:
            drop |= isl; nisl += 1
keep2 = keep & ~drop[I].any(1)
print("v2: %d leftover shell islands (%d verts) dropped: triangles %d -> %d" % (nisl, drop.sum(), keep.sum(), keep2.sum()))
keep = keep2
# (k47, mesh audit: delface removed the bare forearm inside each sleeve, ~400 cm2 per arm) the raw forearm+hand skin was
# ONE island: every triangle of the islands holding a moved vertex is now kept when none of its vertices lies more than
# PAST (3 cm) past the wrist plane (hand frame y), and dropped otherwise (that also removes the pale fragments past
# the wrist that the moved set missed). All other triangles as before (v5).
PAST = float(os.environ.get("PAST", 0.03))
par2 = np.arange(len(PA))
def f2(a):
    while par2[a] != a: par2[a] = par2[par2[a]]; a = par2[a]
    return a
_, wl = np.unique(np.round(PA / 1e-5).astype(np.int64), axis=0, return_inverse=True); wl = wl.reshape(-1)
for a_, b_, c_ in wl[I]: ra = f2(a_); par2[f2(b_)] = ra; par2[f2(c_)] = ra
for i_ in range(len(PA)): par2[f2(i_)] = par2[f2(i_)]
lab2 = np.array([f2(wl[i]) for i in range(len(PA))])
piece_v = np.isin(lab2, np.unique(lab2[moved]))
piece_t = piece_v[I[:, 0]]
ys, ds = [], []
for s_ in "rl":
    hp, hr = rw("hand." + s_)
    loc = qrot(np.tile(qconj(hr[None]), (len(PA), 1)), PA - hp); ys.append(loc[:, 1]); ds.append(np.linalg.norm(PA - hp, axis=1))
ys, ds = np.array(ys), np.array(ds); yh = np.where(ds[0] <= ds[1], ys[0], ys[1])
past_t = (yh[I] > PAST).any(1)
kp = piece_t & ~past_t

# (k49, coordinator: the restored skin stuck out of the cuff as torn flaps) per side, along the forearm axis (lowerarm ->
# hand at rest): the sleeve's cuff opening = the far end of the body's own sleeve vertices round that axis; the restored
# island is cut CUTIN before it (its edge then sits inside the sleeve), and its triangles that flare past RMAX from the
# axis are dropped.
CUTIN = float(os.environ.get("CUTIN", 0.035)); RMAX = float(os.environ.get("RMAX", 0.06)); AN = os.environ.get("ANALYZE")
body_v = np.zeros(len(PA), bool); body_v[I[keep & ~piece_t].ravel()] = True
cut_t = np.zeros(len(I), bool)
for s_ in "rl":
    a0, _ = rw("lowerarm." + s_); a1, _ = rw("hand." + s_); ax = a1 - a0; Lx = np.linalg.norm(ax); ax /= Lx
    tt = (PA - a0) @ ax; rr = np.linalg.norm((PA - a0) - tt[:, None] * ax, axis=1)
    WF = sum(W8[:, joints.index(b_ + "." + s_)] for b_ in ("lowerarm", "wrist", "forearm_tw") if b_ + "." + s_ in joints)
    sl = body_v & (rr < 0.2) & (tt > 0.3 * Lx) & (tt < Lx + 0.05) & (WF > 0.5)
    cuff = np.percentile(tt[sl], 99.5)
    side_v = piece_v & (np.linalg.norm(PA - a1, axis=1) < np.linalg.norm(PA - rw("hand." + ("l" if s_ == "r" else "r"))[0], axis=1))
    st = side_v[I[:, 0]] & piece_t
    far = (tt[I] > cuff - CUTIN).any(1); wide = (rr[I] > RMAX).any(1) & (tt[I] > 0.5 * Lx).any(1)
    cut_t |= st & (far | wide)
    print("k49 %s: forearm %.3f m, cuff opening at t %.3f (%.3f before the wrist); restored island t %.3f..%.3f r p50/p95/max %.3f/%.3f/%.3f; cut %d far + %d wide of %d kept" % (
        s_, Lx, cuff, Lx - cuff, tt[side_v].min(), tt[side_v & kp[I].any(1).repeat(1) [0:0].any() if False else side_v].max(), *np.percentile(rr[side_v], [50, 95]), rr[side_v].max(), (st & kp & far).sum(), (st & kp & wide & ~far).sum(), (st & kp).sum()))
    if AN:
        kv = np.zeros(len(PA), bool); kv[I[st & kp].ravel()] = True
        for t0 in np.arange(0.5 * Lx, Lx + 0.04, 0.02):
            m_ = kv & (tt >= t0) & (tt < t0 + 0.02); m2 = sl & (tt >= t0) & (tt < t0 + 0.02)
            if m_.any() or m2.any(): print("   t %.3f skin n %4d r p50 %.3f max %.3f | sleeve n %4d r min %.3f p50 %.3f" % (t0, m_.sum(), np.median(rr[m_]) if m_.any() else 0, rr[m_].max() if m_.any() else 0, m2.sum(), rr[m2].min() if m2.any() else 0, np.median(rr[m2]) if m2.any() else 0))
kp = kp & ~cut_t
print("k49: restored island now %d tris" % kp.sum())
if AN: sys.exit(0)
print("yh piece verts pct", np.round(np.percentile(yh[piece_v], [5, 25, 50, 75, 95]), 3), "moved", np.round(np.percentile(yh[moved], [5, 50, 95]), 3))
print("k47 restore: piece islands %d (%d tris): kept %d (<= %.0f cm past the wrist), dropped %d; was kept %d" % (len(np.unique(lab2[moved])), piece_t.sum(), kp.sum(), 100 * PAST, (piece_t & past_t).sum(), (keep & piece_t).sum()))
keep = keep & ~piece_t   # (k48) the body keeps none of the piece; the restored forearm (kp) is its own primitive in the
                          # hands' skin material (the raw island is the Tripo's white: its cut wrist end read as pale slivers)
print("moved verts %d; triangles %d -> %d (dropped %d)" % (moved.sum(), len(I), keep.sum(), (~keep).sum()))
I2 = I[keep].reshape(-1)
dt = {5125: "<u4", 5123: "<u2"}[ia["componentType"]]
data = np.ascontiguousarray(I2, dtype=dt).tobytes()
def add_bv(b, target=None):
    while len(A.bin) % 4: A.bin.append(0)
    bv = {"buffer": 0, "byteOffset": len(A.bin), "byteLength": len(b)}
    if target: bv["target"] = target
    A.j["bufferViews"].append(bv); A.bin.extend(b); return len(A.j["bufferViews"]) - 1
na = dict(ia); na["bufferView"] = add_bv(data, 34963); na["byteOffset"] = 0; na["count"] = int(len(I2))
na.pop("min", None); na.pop("max", None)
A.j["accessors"].append(na); p["indices"] = len(A.j["accessors"]) - 1
I3 = I[kp].reshape(-1); nb = dict(ia); nb["bufferView"] = add_bv(np.ascontiguousarray(I3, dtype=dt).tobytes(), 34963); nb["byteOffset"] = 0; nb["count"] = int(len(I3))
nb.pop("min", None); nb.pop("max", None); A.j["accessors"].append(nb)
# the hands' texture: one even skin tone
mat = [i for i, m in enumerate(A.j["materials"]) if m.get("name") == "malakar_hands"][0]
tex = A.j["materials"][mat]["pbrMetallicRoughness"]["baseColorTexture"]["index"]
p2 = {k: v for k, v in p.items() if k != "indices"}; p2["attributes"] = dict(p["attributes"]); p2["indices"] = len(A.j["accessors"]) - 1; p2["material"] = mat
A.j["meshes"][nd["mesh"]]["primitives"].append(p2); print("k48: restored forearm %d tris as a skin primitive (material %d)" % (len(I3) // 3, mat))
img = A.j["textures"][tex]["source"]
buf = io.BytesIO(); Image.new("RGB", (64, 64), col).save(buf, "PNG")
A.j["images"][img]["bufferView"] = add_bv(buf.getvalue())
A.buffers_fix = True
A.j["buffers"][0]["byteLength"] = len(A.bin)
A.save(sys.argv[3])
# verify: nodes, skins, IBMs, vertex attributes byte-identical to the original
C = Glb(sys.argv[3])
assert C.j["nodes"] == json.loads(json.dumps(Glb(sys.argv[1]).j["nodes"])), "nodes"
assert C.j["skins"] == Glb(sys.argv[1]).j["skins"]
O = Glb(sys.argv[1])
for sk in O.j["skins"]:
    assert O.acc_bytes(sk["inverseBindMatrices"]) == C.acc_bytes(sk["inverseBindMatrices"]), "ibm"
for me_o, me_c in zip(O.j["meshes"], C.j["meshes"]):
    for po, pc in zip(me_o["primitives"], me_c["primitives"]):
        for k, v in po["attributes"].items():
            assert O.acc_bytes(v) == C.acc_bytes(pc["attributes"][k]), k
print("verified: nodes, skins, IBMs and every vertex attribute byte-identical to", sys.argv[1])
