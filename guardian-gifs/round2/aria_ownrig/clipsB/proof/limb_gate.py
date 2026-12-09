# limb_gate.py -- <rig.glb> <clips.glb> <out.json> [clip,clip] : Aria's limb gate (she holds no props).
# Every 60 fps frame of every clip: her tail, wings, hands and arms against the rest of her body.
# Vertices are grouped by their dominant bone. A test vertex counts as THROUGH a target region when
# it lies under that region's surface (nearest point, against its normal) deeper than DEPTH and
# within REACH of it, and was not already so at rest (the rest pose's own overlaps are subtracted).
# Pairs: tail -> legs/skirt, trunk; wings -> trunk, head/hair, arms, the other wing;
# hands -> trunk, legs/skirt, head; arms -> trunk. A frame fails a pair at MINV vertices or more.
import sys, os, json, math
import numpy as np
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
A = sys.argv[sys.argv.index("--") + 1:]
GLB, CLIPS, OUT = A[:3]
ONLY = A[3].split(",") if len(A) > 3 and A[3] else None
DEPTH = float(os.environ.get("LG_DEPTH", 0.015)); REACH = 0.06; MINV = int(os.environ.get("LG_MINV", 3))
STEP = int(os.environ.get("LG_STEP", 1))
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.scene.render.fps = 60
bpy.ops.import_scene.gltf(filepath=GLB)
rig = next(o for o in bpy.data.objects if o.type == "ARMATURE")
me = max((o for o in bpy.data.objects if o.type == "MESH" and o.parent == rig), key=lambda o: len(o.data.vertices))
b4 = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=CLIPS)
for o in set(bpy.data.objects) - b4: bpy.data.objects.remove(o, do_unlink=True)
gi = {g.index: g.name for g in me.vertex_groups}
dom = [gi[max(v.groups, key=lambda g: g.weight).group] if len(v.groups) else "" for v in me.data.vertices]


def region(b):
    base = b.split(".")[0]
    if b.startswith("spring_tail_"): return "tail"
    if b.startswith(("wing.", "wing_hand.")): return "wing_" + b.split(".")[1]
    if base in ("hips", "spine", "chest", "lumbar", "scapula", "root"): return "trunk"
    if base == "head" or b.startswith("spring_hair"): return "head"
    if base in ("upperleg", "lowerleg", "knee_h", "thigh_tw", "foot", "toes") or b.startswith(("kilt_", "spring_robe")): return "legs"
    if base in ("shoulder", "upperarm", "upperarm_tw", "deltoid", "pit", "elbow_h", "lowerarm", "forearm_tw", "wrist"): return "arm_" + b.split(".")[-1]
    if base in ("hand", "handslot") or base.split("_")[0] in ("index", "middle", "ring", "pinky", "thumb"): return "hand_" + b.split(".")[-1]
    return "other"


reg = np.array([region(b) for b in dom])
polys = [tuple(p.vertices) for p in me.data.polygons]
PAIRS = [("tail", "legs"), ("tail", "trunk"),
         ("wing_l", "trunk"), ("wing_r", "trunk"), ("wing_l", "head"), ("wing_r", "head"),
         ("wing_l", "arm_l"), ("wing_r", "arm_r"), ("wing_l", "wing_r"),
         ("hand_l", "trunk"), ("hand_r", "trunk"), ("hand_l", "legs"), ("hand_r", "legs"), ("hand_l", "head"), ("hand_r", "head"),
         ("hand_l", "hand_r"), ("arm_l", "trunk"), ("arm_r", "trunk")]
TGT = sorted({t for _, t in PAIRS})
TFACES = {t: [p for p in polys if all(reg[i] == t for i in p)] for t in TGT}
TEST = {s: np.where(reg == s)[0] for s in {s for s, _ in PAIRS}}
# near the root a wing or the tail is grafted into her back: those vertices are left out
pb = rig.pose.bones
REST = np.array([(me.matrix_world @ v.co)[:] for v in me.data.vertices])
# (and the upper arm's skin round the armpit, pressed into her side when the arm is down: a fold, not a limb through her)
for s, root, r in (("tail", "spring_tail_c_1", 0.12), ("wing_l", "wing.l", 0.2), ("wing_r", "wing.r", 0.2),
                   ("arm_l", "upperarm.l", 0.2), ("arm_r", "upperarm.r", 0.2)):
    h = np.array((rig.matrix_world @ rig.data.bones[root].head_local)[:])
    idx = TEST[s]
    TEST[s] = idx[np.linalg.norm(REST[idx] - h, axis=1) > r]
# her hair lies over her wing roots at rest (and springs in game): against the head/hair, the wing's
# first 25 cm from its joint is left out too (the wing.* membrane root under the hair)
TEST_H = {}
for s, root in (("wing_l", "wing.l"), ("wing_r", "wing.r")):
    h = np.array((rig.matrix_world @ rig.data.bones[root].head_local)[:])
    TEST_H[s] = TEST[s][np.linalg.norm(REST[TEST[s]] - h, axis=1) > 0.25]
for s in TEST:
    TEST[s] = TEST[s][::2]
for s in TEST_H:
    TEST_H[s] = TEST_H[s][::2]


def coords():
    ev = me.evaluated_get(bpy.context.evaluated_depsgraph_get())
    X = np.empty(len(ev.data.vertices) * 3); ev.data.vertices.foreach_get("co", X)
    M = np.array(me.matrix_world)
    return X.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]


def through(X):
    out = {}
    trees = {t: BVHTree.FromPolygons([tuple(v) for v in X.tolist()], TFACES[t], all_triangles=False) for t in TGT if TFACES[t]}
    for s, t in PAIRS:
        if t not in trees: continue
        bad = []
        for i in (TEST_H[s] if t == "head" and s in TEST_H else TEST[s]):
            p = Vector(X[i])
            hit = trees[t].find_nearest(p, REACH)
            if hit[0] is None: continue
            d = (p - hit[0]).dot(hit[1])
            if d < -DEPTH:
                bad.append((int(i), -d))
        out[(s, t)] = bad
    return out


rig.animation_data_create(); rig.animation_data.action = None
for b in pb:
    b.rotation_mode = "QUATERNION"; b.rotation_quaternion = (1, 0, 0, 0); b.location = (0, 0, 0)
bpy.context.view_layer.update()
base = {k: {i for i, _ in v} for k, v in through(coords()).items()}
print("REST overlaps", {"%s>%s" % k: len(v) for k, v in base.items() if v})
res = {}
for act in sorted(bpy.data.actions, key=lambda a: a.name):
    nm = act.name.split("|")[-1]
    if not nm.startswith("aria_") or (ONLY and nm[5:] not in ONLY): continue
    rig.animation_data.action = act
    if hasattr(act, "slots") and len(act.slots): rig.animation_data.action_slot = act.slots[0]
    f0, f1 = (int(round(x)) for x in act.frame_range)
    worst = {}; fails = {}
    for f in range(f0, f1 + 1, STEP):
        bpy.context.scene.frame_set(f)
        for k, bad in through(coords()).items():
            bad = [(i, d) for i, d in bad if i not in base[k]]
            if not bad: continue
            key = "%s>%s" % k
            dmax = max(d for _, d in bad)
            if len(bad) >= MINV:
                fails.setdefault(key, []).append(f)
            if dmax > worst.get(key, (0, 0, 0))[0]:
                worst[key] = (round(dmax * 100, 1), f, len(bad))
    res[nm] = {"frames": f1 - f0 + 1, "fails": {k: [len(v), v[:6]] for k, v in fails.items()}, "worst": worst}
    nf = sum(len(v) for v in fails.values())
    print("LIMB %-18s %3d frames: %d failing (pair,frame) | %s" % (nm, f1 - f0 + 1, nf,
          "; ".join("%s %d fr (f%s..) worst %.1fcm f%d n%d" % (k, len(v), v[0], worst[k][0], worst[k][1], worst[k][2]) for k, v in fails.items()) or "clean"))
json.dump(res, open(OUT, "w"), indent=1)
print("LIMB_TOTAL", sum(sum(v[0] for v in r["fails"].values()) for r in res.values()))
if os.environ.get("LG_DBG"):
    c_, f_ = os.environ["LG_DBG"].split(":")
    act = next(a for a in bpy.data.actions if a.name.split("|")[-1] == "aria_" + c_)
    rig.animation_data.action = act
    if hasattr(act, "slots") and len(act.slots): rig.animation_data.action_slot = act.slots[0]
    bpy.context.scene.frame_set(int(f_))
    X = coords()
    for k, bad in through(X).items():
        bad = [(i, d) for i, d in bad if i not in base[k]]
        if not bad: continue
        hw = np.array((rig.matrix_world @ rig.data.bones["wing.l"].head_local)[:])
        for i, d in sorted(bad, key=lambda x: -x[1])[:6]:
            print("DBG %s v%d depth %.1fcm dom %s rest %s dist_root %.2f" % (k, i, d * 100, dom[i], np.round(REST[i], 2), np.linalg.norm(REST[i] - hw)))
