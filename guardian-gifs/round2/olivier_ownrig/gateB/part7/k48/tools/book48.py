# book.py -- <rig> <clips> <balance.glb> <f0,f1,step> <ref frame>: search open-ledger mounts lying ON the left forearm in tithe
import sys, os, json, math, bpy, numpy as np, itertools
from mathutils import Matrix, Vector, Euler
from mathutils.kdtree import KDTree
A = sys.argv[sys.argv.index("--") + 1:]
R_ = "C:/Users/TheAMSA/Documents/Projects/DoH_rigs_ol"; sys.path.insert(0, R_ + "/tools/character_fit")
import gmoves as GM
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.scene.render.fps = 60
bpy.ops.import_scene.gltf(filepath=A[0]); rig = next(o for o in bpy.data.objects if o.type == "ARMATURE")
me = max((o for o in bpy.data.objects if o.type == "MESH" and o.parent == rig), key=lambda o: len(o.data.vertices))
b4 = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=A[1])
for o in set(bpy.data.objects) - b4: bpy.data.objects.remove(o, do_unlink=True)
mm = json.load(open(R_ + "/data/mob_models.json", encoding="utf-8"))["olivier"]["tripo"]["held"]
hb = dict(next(x for x in mm if x["glb"].endswith("olivier_balance.glb")))
import shutil; shutil.copy(A[2], R_ + "/assets/models/guardian_weapons/_book_balance.glb"); hb["glb"] = "res://assets/models/guardian_weapons/_book_balance.glb"
hk = dict(next(x for x in mm if x["glb"].endswith("olivier_ledger_open.glb")))
b4 = set(bpy.data.objects); GM.attach_held(rig, [hb]); nb = set(bpy.data.objects) - b4
pm = next(o for o in nb if o.type == "MESH" and len(o.data.vertices) > 1000)
b4 = set(bpy.data.objects); GM.attach_held(rig, [hk]); nk = set(bpy.data.objects) - b4
bms = [o for o in nk if o.type == "MESH"]
gi = {g.index: g.name for g in me.vertex_groups}
dom = np.array([gi[max(v.groups, key=lambda g: g.weight).group] if len(v.groups) else "" for v in me.data.vertices]).astype(str)
GR = {"torso": np.isin(dom, ["chest", "spine", "hips", "pit.l", "pit.r"]) | np.char.startswith(dom, "spring_robe") | np.char.startswith(dom, "thigh"),
      "head": (dom == "head") | np.char.startswith(dom, "spring_hair"), "wings": np.char.startswith(dom, "wing"),
      "uarm": dom == "upperarm.l", "farm": np.isin(dom, ["lowerarm.l", "wrist.l", "elbow_h.l", "forearm_tw.l"]),
      "hand": np.char.endswith(dom, ".l") & np.array([any(k in d for k in ("hand", "index", "middle", "ring", "pinky", "thumb")) for d in dom]),
      "rarm": np.char.endswith(dom, ".r") & np.array([any(k in d for k in ("arm", "hand", "wrist", "index", "middle", "ring", "pinky", "thumb")) for d in dom])}
act = {a.name.split("|")[-1]: a for a in bpy.data.actions}["olivier_tithe"]
rig.animation_data_create(); rig.animation_data.action = act
if hasattr(act, "slots") and len(act.slots): rig.animation_data.action_slot = act.slots[0]
GM.HELD_CLIP[0] = "olivier_tithe"; F0 = int(round(act.frame_range[0])); M = rig.matrix_world
fa, fb, fs = (int(x) for x in A[3].split(",")); REF = int(A[4])
def world(o, dg):
    e = o.evaluated_get(dg); X = np.empty(len(e.data.vertices) * 3); e.data.vertices.foreach_get("co", X); X = X.reshape(-1, 3)
    Mo = np.array(o.matrix_world); return X @ Mo[:3, :3].T + Mo[:3, 3]
def kd(P):
    t = KDTree(len(P)); [t.insert(p, i) for i, p in enumerate(P)]; t.balance(); return t
FR = []; B0 = None
for f in list(range(fa, fb + 1, fs)) + [REF]:
    sc = bpy.context.scene; sc.frame_set(f + F0); sc.frame_set(f + F0); dg = bpy.context.evaluated_depsgraph_get()
    C = world(me, dg); X = world(pm, dg); K = np.concatenate([world(o, dg) for o in bms])
    S = np.array(M @ rig.pose.bones["handslot.l"].matrix)
    if B0 is None:
        Si = np.linalg.inv(S); B0 = K @ Si[:3, :3].T + Si[:3, 3]
    el, wr = (np.array(M @ rig.pose.bones[n].head) for n in ("lowerarm.l", "hand.l"))
    if f == REF and len(FR) == len(range(fa, fb + 1, fs)): REFD = (S, el, wr, C); break
    cen = K.mean(0); T = {}
    for g, m in GR.items():
        P = C[m]; P = P[np.linalg.norm(P - cen, axis=1) < 1.2]
        if len(P): T[g] = kd(P[::2])
    Xn = X[np.linalg.norm(X - cen, axis=1) < 1.2]; T["bal"] = kd(Xn[::2])
    FR.append((f, S, T, float((M @ rig.pose.bones["head"].head).z)))
    print("frame", f, flush=True)
# the book's own axes (slot-local): thin = normal, long = width across the open pages, mid = height (along the spine)
c0 = B0.mean(0); U, s_, Vt = np.linalg.svd(B0 - c0, full_matrices=False); E = Vt.T  # columns: long, mid, thin
S_, el_, wr_, C_ = REFD
if (S_[:3, :3] @ E[:, 2])[2] < 0: E[:, 2] *= -1   # pages up as mounted now
if np.linalg.det(E) < 0: E[:, 0] *= -1
print("BOOK thin axis world (as mounted) %s" % np.round(S_[:3, :3] @ E[:, 2], 2))
ext = (B0 - c0) @ E; print("BOOK extents long %.3f mid %.3f thin %.3f" % tuple(ext.max(0) - ext.min(0)))
rng = np.random.default_rng(1); SUB = (B0 - c0) @ E
idx = np.unique(np.concatenate([np.argmax(SUB, 0), np.argmin(SUB, 0), rng.choice(len(SUB), 70, replace=False)])); SC = float(os.environ.get("BK_SC", 1.0)); SUBp = SUB[idx] * SC
S, el, wr, Cref = REFD; Si = np.linalg.inv(S)
fwd = (wr - el); L = np.linalg.norm(fwd); fwd /= L; up = np.array([0, 0, 1.0]); lat = np.cross(up, fwd); lat /= np.linalg.norm(lat)  # lat: + to his left (outboard)
up2 = np.cross(fwd, lat)
res = []; FAIL = {}
NEED = {"bal": 0.03, "torso": 0.02, "head": 0.08, "wings": 0.03, "uarm": 0.01, "rarm": 0.02}; TOPMAX = float(os.environ.get("TOPMAX", -0.28))
GRID = json.loads(os.environ.get("BK_GRID", "[[0.25, 0.4, 0.55, 0.7, 0.85], [-0.08, -0.04, 0.0, 0.04], [0.06, 0.08, 0.1], [-20, 0, 20], [-25, -10, 0, 15]]"))
for s, w, h, yw, tl in itertools.product(*GRID):
    c = el + fwd * s * L + lat * w + up2 * h
    Rz = Matrix.Rotation(math.radians(yw), 3, Vector(up2)); Rt = Matrix.Rotation(math.radians(tl), 3, Vector(fwd))
    R = np.array(Rt @ Rz) @ np.stack([np.cross(fwd, up2), fwd, up2], 1)  # long -> across the forearm, mid -> along it, thin -> up
    Pw = SUBp @ R.T + c; Pl = Pw @ Si[:3, :3].T + Si[:3, 3]  # slot-local at REF
    worst = {}; ok = True
    top = -9
    for f, Sf, T, hz in FR:
        Q = Pl @ Sf[:3, :3].T + Sf[:3, 3]
        top = max(top, Q[:, 2].max() - hz)
        if top > TOPMAX: ok = False; break
        for g, t in T.items():
            d = min(t.find(p)[2] for p in Q)
            if d < worst.get(g, 9): worst[g] = d
        if any(worst.get(g, 9) < v - 0.08 for g, v in NEED.items()): ok = False; break
    if top > TOPMAX: FAIL["top"] = FAIL.get("top", 0) + 1; continue
    lim = min(NEED, key=lambda g: worst.get(g, 9) - NEED[g]); FAIL[lim] = FAIL.get(lim, 0) + 1
    if ok and all(worst.get(g, 9) >= v for g, v in NEED.items()):
        res.append((min(worst.get(g, 9) - v for g, v in NEED.items()), worst.get("farm", 9), (s, w, h, yw, tl), dict({g: round(v, 3) for g, v in worst.items()}, top=round(top, 3)), R.tolist(), c.tolist()))
print("OK candidates", len(res), "limiting", FAIL)
res.sort(key=lambda r: (r[1] > 0.05, -r[0]))
for r in res[:12]: print("CAND margin %.3f farm %.3f %s %s" % (r[0], r[1], r[2], r[3]))
if res:
    r = res[0]; R = np.array(r[4]); c = np.array(r[5])
    # mount: L' = Mt @ L0 with Mt (slot-local) = Si(REF) @ [R E^T | c - R E^T c0_world]... built in slot-local coords
    R = R * SC; Rl = Si[:3, :3] @ R @ E.T; cl = Si[:3, :3] @ c + Si[:3, 3]
    Mt = np.eye(4); Mt[:3, :3] = Rl; Mt[:3, 3] = cl - Rl @ c0
    p0 = np.array(hk["pos"]); r0 = [math.radians(v) for v in hk["rot"]]; R0 = np.array(Euler(r0, "ZXY").to_matrix())
    p1 = Mt[:3, :3] @ p0 + Mt[:3, 3]; R1 = Mt[:3, :3] @ R0
    e1 = Matrix((R1 / SC).tolist()).to_euler("ZXY")
    h2 = dict(hk); h2["pos"] = [round(float(v), 4) for v in p1]; h2["rot"] = [round(math.degrees(v), 2) for v in e1]; h2["scale"] = round(hk["scale"] * SC, 4)
    print("MOUNT pos %s rot %s scale %s" % (h2["pos"], h2["rot"], h2["scale"]))
    # verify: the new mount as attach_held draws it, vs the intended points at REF
    b4 = set(bpy.data.objects); GM.attach_held(rig, [h2]); nk2 = [o for o in set(bpy.data.objects) - b4 if o.type == "MESH"]
    sc = bpy.context.scene; sc.frame_set(REF + F0); sc.frame_set(REF + F0); dg = bpy.context.evaluated_depsgraph_get()
    K2 = np.concatenate([world(o, dg) for o in nk2]); Kin = (B0 - c0) @ E @ (R / SC * SC).T + c
    print("VERIFY centre new %s intended %s extents %s" % (np.round(K2.mean(0), 3), np.round(Kin.mean(0), 3), np.round(K2.max(0) - K2.min(0), 3)))
os.remove(R_ + "/assets/models/guardian_weapons/_book_balance.glb")
print("BOOK_END")
