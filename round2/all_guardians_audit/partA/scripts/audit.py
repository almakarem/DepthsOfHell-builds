# Part A all-Guardians mesh audit (READ-ONLY). One Blender run per Guardian.
# blender -b --factory-startup -P audit.py -- <gid> <raw.glb> <shipped_tripo.glb> <clips.glb> <game_scale> <outdir>
# Generalised from round2/olivier_ownrig/audit/scripts (extract/analyse/coverage/vis).
import bpy, sys, os, json, math
import numpy as np
from mathutils import Vector, Matrix, Euler
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
a = sys.argv[sys.argv.index("--") + 1:]
GID, RAW, CUR, CLIPS, SCALE, OUT = a[0], a[1], a[2], a[3], float(a[4]), a[5]
RENDER = os.environ.get("NORENDER") is None
os.makedirs(OUT, exist_ok=True)
R = {"gid": GID, "raw": os.path.basename(RAW), "game_scale": SCALE}
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

def imp(p):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=p)
    return [o for o in bpy.data.objects if o not in before]

def arrays(o, evaluated=False):
    if evaluated:
        dg = bpy.context.evaluated_depsgraph_get(); oe = o.evaluated_get(dg); me = oe.to_mesh()
    else:
        me = o.data
    me.calc_loop_triangles()
    V = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", V); V = V.reshape(-1, 3)
    M = np.array(o.matrix_world); V = V @ M[:3, :3].T + M[:3, 3]
    T = np.empty(len(me.loop_triangles) * 3, dtype=np.int64); me.loop_triangles.foreach_get("vertices", T); T = T.reshape(-1, 3)
    TM = np.empty(len(me.loop_triangles), dtype=np.int64); me.loop_triangles.foreach_get("material_index", TM)
    return V, T, TM

def tri_area(V, T):
    P = V[T]; return np.linalg.norm(np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]), axis=1) / 2

# ---------------- import shipped + raw
objs = imp(CUR)
for o in objs:
    if o.type == "MESH" and o.name.startswith("Icosphere"): bpy.data.objects.remove(o)
arm = [o for o in sc.objects if o.type == "ARMATURE"][0]
body = max([o for o in sc.objects if o.type == "MESH" and o.parent == arm], key=lambda o: len(o.data.vertices))
mats = [m.name if m else "" for m in body.data.materials]
R["materials"] = [(m.name, m.use_backface_culling) for m in body.data.materials if m]
hand_mi = [i for i, m in enumerate(mats) if "hands" in m]
V1, T1, TM1 = arrays(body)
H = float(V1[:, 2].max() - V1[:, 2].min()); R["height_glb"] = round(H, 3)
gnames = [g.name for g in body.vertex_groups]
Wt = np.zeros((len(V1), len(gnames)), dtype=np.float32)
for v in body.data.vertices:
    for g in v.groups: Wt[v.index, g.group] = g.weight
dom = np.array(gnames)[Wt.argmax(1)]
MW = arm.matrix_world
BH = {b.name: np.array(MW @ b.head_local) for b in arm.data.bones}
BT = {b.name: np.array(MW @ b.tail_local) for b in arm.data.bones}
keep_names = set(o.name for o in sc.objects)
robjs = imp(RAW)
rmeshes = [o for o in robjs if o.type == "MESH"]
V0s, T0s = [], []; off = 0
for o in rmeshes:
    v, t, _ = arrays(o); V0s.append(v); T0s.append(t + off); off += len(v)
V0 = np.vstack(V0s); T0 = np.vstack(T0s)
for o in robjs: bpy.data.objects.remove(o)
R["raw_tris"] = int(len(T0)); R["cur_tris"] = int(len(T1)); R["cur_hand_tris"] = int(np.isin(TM1, hand_mi).sum())

# ---------------- align raw -> shipped (rotation k*90 + scale + ICP similarity)
kd1 = KDTree(len(V1))
for i, p in enumerate(V1): kd1.insert(Vector(p), i)
kd1.balance()
def score(P, n=4000):
    idx = np.linspace(0, len(P) - 1, n).astype(int); return float(np.mean([kd1.find(Vector(P[i]))[2] for i in idx]))
h0 = V0[:, 2].max() - V0[:, 2].min(); best = None
for k in range(4):
    Rz = np.array(Matrix.Rotation(k * math.pi / 2, 3, "Z")); P = (V0 @ Rz.T) * (H / h0)
    c0 = (P.min(0) + P.max(0)) / 2; c1 = (V1.min(0) + V1.max(0)) / 2
    P = P + np.array([c1[0] - c0[0], c1[1] - c0[1], V1[:, 2].min() - P[:, 2].min()])
    s_ = score(P)
    if best is None or s_ < best[0]: best = (s_, k, P)
P = best[2]
for it in range(14):
    idx = np.linspace(0, len(P) - 1, 12000).astype(int); src = []; dst = []
    for i in idx:
        q, j, d = kd1.find(Vector(P[i]))
        if d < 0.03: src.append(P[i]); dst.append(V1[j])
    src = np.array(src); dst = np.array(dst); ms, md = src.mean(0), dst.mean(0)
    A_ = (dst - md).T @ (src - ms) / len(src); U, S_, Vt = np.linalg.svd(A_); D = np.eye(3); D[2, 2] = np.sign(np.linalg.det(U @ Vt))
    Rr = U @ D @ Vt; c = np.trace(np.diag(S_) @ D) / (((src - ms) ** 2).sum() / len(src)); P = (P - ms) @ (c * Rr).T + md
V0 = P; R["align_mean_mm"] = round(score(V0) * 1000, 2); R["align_rot_k"] = best[1]
print("ALIGN", GID, R["align_mean_mm"])

# ---------------- removed raw faces (no shipped surface within 6 mm)
bvh1 = BVHTree.FromPolygons([tuple(p) for p in V1], [tuple(t) for t in T1], all_triangles=True)
A0 = tri_area(V0, T0); C0 = V0[T0].mean(1)
miss0 = np.array([bvh1.find_nearest(Vector(c), 0.006)[0] is None for c in C0])
R["raw_removed_total_cm2"] = round(float(A0[miss0].sum()) * 1e4, 1)
# raw islands (welded by position)
k = np.round(V0 / 1e-5).astype(np.int64); _, wid = np.unique(k, axis=0, return_inverse=True); wid = wid.reshape(-1)
par = np.arange(wid.max() + 1)
def find(x):
    r = x
    while par[r] != r: r = par[r]
    while par[x] != r: par[x], x = r, par[x]
    return r
for t in wid[T0]:
    ra = find(t[0]); par[find(t[1])] = ra; par[find(t[2])] = ra
isl = np.array([find(t[0]) for t in wid[T0]])
_, isl = np.unique(isl, return_inverse=True); isl = isl.reshape(-1)
isl_area = np.bincount(isl, A0)

def seg_dist(C, A, B):
    AB = B - A; t = np.clip(((C - A) @ AB) / (AB @ AB), 0, 1); return np.linalg.norm(C - (A + np.outer(t, AB)), axis=1), t

ZONE = 0.09 * H
arms = {}
for S in "LR":
    s = "." + S.lower()
    sh, el, wr = BH["upperarm" + s], BH["lowerarm" + s], BH["wrist" + s]
    ht = BT["hand" + s] if ("hand" + s) in BT else wr + (wr - el) * 0.4
    ext = ht + (ht - wr) * 0.6
    n = (wr - el) / np.linalg.norm(wr - el)
    dU, tU = seg_dist(C0, sh, el); dF, tF = seg_dist(C0, el, wr); dHd, _ = seg_dist(C0, wr, ext)
    # the trunk: keep the zone off the chest by requiring closer to the arm than the trunk line
    zone = np.minimum(np.minimum(dU, dF), dHd) < ZONE
    sw = (C0 - wr) @ n   # signed distance past the wrist plane (+ = into the hand)
    near_el = np.linalg.norm(C0 - el, axis=1) < 0.035 * H
    part = np.where(sw > 0, "hand", np.where(near_el, "elbow", np.where(dU < dF, "upperarm", "forearm")))
    rm = zone & miss0
    out = {}
    for pn in ("upperarm", "elbow", "forearm", "hand"):
        out[pn + "_cm2"] = round(float(A0[rm & (part == pn)].sum()) * 1e4, 1)
    above = rm & (sw < 0)
    out["above_wrist_cm2"] = round(float(A0[above].sum()) * 1e4, 1)
    out["above_wrist_reach_cm"] = round(float(-sw[above].min()) * 100, 1) if above.any() else 0.0
    # islands touched by the above-wrist loss
    il = []
    for i in np.unique(isl[above]):
        m = isl == i
        il.append({"island_cm2": round(float(isl_area[i]) * 1e4, 1), "removed_above_wrist_cm2": round(float(A0[m & above].sum()) * 1e4, 1),
                   "removed_total_cm2": round(float(A0[m & miss0].sum()) * 1e4, 1), "removed_frac": round(float(A0[m & miss0].sum() / isl_area[i]), 2),
                   "reaches_hand": bool((m & (sw > 0)).any()), "reach_above_wrist_cm": round(float(-sw[m & above].min()) * 100, 1),
                   "centre": [round(float(x), 3) for x in C0[m & above].mean(0)]})
    il.sort(key=lambda x: -x["removed_above_wrist_cm2"])
    out["islands_above_wrist"] = il[:6]
    out["island_losses_ge5cm2"] = sum(1 for x in il if x["removed_above_wrist_cm2"] >= 5)
    out["hand_island_above_wrist_cm2"] = round(sum(x["removed_above_wrist_cm2"] for x in il if x["reaches_hand"]), 1)
    # old hand shell left in the shipped mesh: non-CC0 tris past the wrist (>3% H... min 3 cm) skinned to the forearm, not the hand
    C1 = V1[T1].mean(1); sw1 = (C1 - wr) @ n; d1, _ = seg_dist(C1, wr, ext)
    lim = max(0.03, 0.013 * H)
    hz = (sw1 > lim) & (d1 < ZONE) & ~np.isin(TM1, hand_mi)
    dt = dom[T1]
    fore = np.array([all(not any(x.startswith(p) for p in ("hand", "wrist", "index", "middle", "ring", "pinky", "thumb", "handslot", "finger")) for x in r_) for r_ in dt])
    A1 = tri_area(V1, T1)
    out["noncc0_past_wrist_cm2"] = round(float(A1[hz].sum()) * 1e4, 1)
    out["old_shell_forearm_skinned_cm2"] = round(float(A1[hz & fore].sum()) * 1e4, 1)
    out["old_shell_bones"] = sorted(set(dt[hz & fore].ravel().tolist()))[:8]
    arms[S] = out
    arms[S]["_wr"] = wr.tolist(); arms[S]["_el"] = el.tolist(); arms[S]["_sh"] = sh.tolist()
    arms[S]["_zone_mask"] = zone
R["arms"] = {S: {k_: v for k_, v in arms[S].items() if not k_.startswith("_")} for S in arms}
# contact cuts: removed raw faces outside the arm zones within 0.12 H of a hand's rest position
inz = arms["L"]["_zone_mask"] | arms["R"]["_zone_mask"]
cc = {}
for S in "LR":
    hp = BH["hand." + S.lower()]
    m = miss0 & ~inz & (np.linalg.norm(C0 - hp, axis=1) < 0.12 * H)
    cc[S] = {"cm2": round(float(A0[m].sum()) * 1e4, 1), "where": [round(float(x), 2) for x in C0[m].mean(0)] if m.any() else None}
R["contact_zone_removed"] = cc
# other removed area, by coarse cluster
m = miss0 & ~inz
g = np.round(C0[m] / (0.08 * H)).astype(int); keys, inv = np.unique(g, axis=0, return_inverse=True); inv = inv.reshape(-1)
Ac = np.bincount(inv, A0[m]); top = np.argsort(-Ac)[:6]
R["other_removed_clusters"] = [[round(float(Ac[t]) * 1e4, 1), [round(float(x), 2) for x in C0[m][inv == t].mean(0)]] for t in top]
json.dump({S: {"sh": arms[S]["_sh"], "el": arms[S]["_el"], "wr": arms[S]["_wr"]} for S in arms}, open(OUT + "/arm_pts.json", "w"))
np.savez(OUT + "/diff.npz", V0=V0, T0=T0, miss0=miss0, V1=V1, T1=T1)

# ---------------- poses
ad = arm.animation_data or arm.animation_data_create()
acts_before = set(bpy.data.actions)
cobjs = imp(CLIPS)
for o in cobjs: bpy.data.objects.remove(o)
acts = {x.name: x for x in bpy.data.actions if x not in acts_before and x.name.startswith(GID + "_")}
R["clips"] = sorted(acts)
def setact(nm):
    ac = acts[nm]; ad.action = ac
    if hasattr(ad, "action_slot") and len(getattr(ac, "slots", [])):
        try: ad.action_slot = ac.slots[0]
        except Exception: pass
    return [int(x) for x in ac.frame_range]
def bw(nm): pb = arm.pose.bones[nm]; return arm.matrix_world @ pb.head, arm.matrix_world @ pb.tail
def raise_deg(s):
    h, t = bw("upperarm." + s); v = (t - h).normalized(); return math.degrees(math.acos(max(-1, min(1, -v.z))))
def elbow_deg(s):
    h, t = bw("upperarm." + s); h2, t2 = bw("lowerarm." + s); return math.degrees((t - h).angle(t2 - h2))
best = None
for nm in sorted(acts):
    if any(x in nm for x in ("death", "lie", "rise", "dead", "fall")): continue
    f0, f1 = setact(nm)
    for f in range(f0, f1 + 1, 1):
        sc.frame_set(f)
        for s in "lr":
            r_ = raise_deg(s)
            if best is None or r_ > best[0]: best = (r_, nm, f, s, elbow_deg(s))
R["pick"] = {"clip": best[1], "frame": best[2], "side": best[3], "raise_deg": round(best[0], 1), "elbow_deg": round(best[4], 1)}
print("PICK", R["pick"])

def test_pose(s):
    ad.action = None
    for pb in arm.pose.bones: pb.matrix_basis = Matrix.Identity(4)
    bpy.context.view_layer.update()
    ua = arm.pose.bones["upperarm." + s]; la = arm.pose.bones["lowerarm." + s]
    sgn = 1 if s == "l" else -1
    h = Vector(ua.head); d = (Vector(ua.tail) - h).normalized()
    raise_ = math.radians(140); tgt = Vector((sgn * math.sin(raise_), 0, -math.cos(raise_))).normalized()
    q = d.rotation_difference(tgt).to_matrix().to_4x4()
    ua.matrix = Matrix.Translation(h) @ q @ Matrix.Translation(-h) @ ua.matrix
    bpy.context.view_layer.update()
    h2 = Vector(la.head); u = (Vector(la.tail) - h2).normalized(); fwd = Vector((0, -1, 0))
    ax = u.cross(fwd).normalized(); q2 = Matrix.Rotation(math.radians(90), 4, ax)
    la.matrix = Matrix.Translation(h2) @ q2 @ Matrix.Translation(-h2) @ la.matrix
    bpy.context.view_layer.update()

# ---------------- coverage of the posed arm (rays from the bone axis, RMAX)
NA = 48
def coverage(s):
    V, T, _ = arrays(body, evaluated=True)
    bvh = BVHTree.FromPolygons([tuple(p) for p in V], [tuple(t) for t in T], all_triangles=True)
    chest = None
    for cn in ("chest", "spine", "spine.002", "torso", "upperchest"):
        if cn in arm.pose.bones: chest = arm.matrix_world @ arm.pose.bones[cn].head; break
    if chest is None: chest = Vector((0, 0, 0.7 * H))
    res = {}
    for seg, (b0, b1) in (("upperarm", ("upperarm." + s, "lowerarm." + s)), ("forearm", ("lowerarm." + s, "wrist." + s))):
        A_ = bw(b0)[0]; B_ = bw(b1)[0]; ax = (B_ - A_).normalized()
        e1 = ax.orthogonal().normalized(); e2 = ax.cross(e1)
        rows = []
        for t in (0.3, 0.5, 0.7):
            p = A_.lerp(B_, t); tb = chest - p; tb = (tb - ax * tb.dot(ax)).normalized()
            hit = []; bodyside = []; inward = 0
            for k in range(NA):
                th = 2 * math.pi * k / NA; dv = (e1 * math.cos(th) + e2 * math.sin(th))
                loc, nrm, idx, dist = bvh.ray_cast(p, dv, 0.08 * H)
                ok = loc is not None; hit.append(ok); bodyside.append(dv.dot(tb) > 0.35)
                if ok and nrm.dot(dv) < 0: inward += 1
            hit = np.array(hit); bs = np.array(bodyside)
            rows.append({"t": t, "all_pct": round(100 * hit.mean(), 0), "body_side_pct": round(100 * hit[bs].mean(), 0), "first_hit_facing_axis": inward})
        res[seg] = rows
    return res
def _rd(s): return round(raise_deg(s),1), round(elbow_deg(s),1)
cov = {}
for s in "lr":
    test_pose(s); R["test_pose_" + s] = _rd(s); cov["test140_" + s] = coverage(s)
setact(best[1]); sc.frame_set(best[2]); cov["clip_" + best[3]] = coverage(best[3])
R["coverage"] = cov
json.dump(R, open(OUT + "/audit.json", "w"), indent=1)
print("JSON", OUT + "/audit.json")
if not RENDER: sys.exit(0)

# ---------------- renders (game camera: ortho size 8/scale, pitch -38)
sc.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items] else "BLENDER_EEVEE"
sc.view_settings.view_transform = "Standard"
world = bpy.data.worlds.new("w"); sc.world = world; world.use_nodes = True
nt = world.node_tree; bg = nt.nodes["Background"]
amb = nt.nodes.new("ShaderNodeBackground"); amb.inputs["Color"].default_value = (0.55, 0.5, 0.6, 1); amb.inputs["Strength"].default_value = 0.6
lp = nt.nodes.new("ShaderNodeLightPath"); mx = nt.nodes.new("ShaderNodeMixShader"); wo = nt.nodes["World Output"]
nt.links.new(lp.outputs["Is Camera Ray"], mx.inputs[0]); nt.links.new(amb.outputs[0], mx.inputs[1]); nt.links.new(bg.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], wo.inputs["Surface"])
sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); sun.data.energy = 3.0; sc.collection.objects.link(sun)
sun.rotation_euler = Euler((math.radians(50), 0, math.radians(-30)))
for o in sc.objects:
    if o.type == "MESH" and o != body: o.hide_render = True
for m in body.data.materials:
    if m: m.use_backface_culling = False   # double-sided, as in game
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = "ORTHO"; cam.data.clip_start = 0.01; cam.data.clip_end = 100
def place(target, azim_deg, pitch_deg, size):
    az = math.radians(azim_deg); el = math.radians(pitch_deg)
    d = Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el)))
    cam.location = target + d * 20; cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler(); cam.data.ortho_scale = size
def render(path, green, res=480):
    sc.render.resolution_x = sc.render.resolution_y = res
    bg.inputs["Color"].default_value = (0.0, 1.0, 0.0, 1) if green else (0.09, 0.07, 0.08, 1)
    sc.render.filepath = path; bpy.ops.render.render(write_still=True)
s = best[3]
setact(best[1]); sc.frame_set(best[2])
mid = Vector((0, 0, 1.3 / SCALE))
for tag, az in (("facing", 0), ("FL", 45), ("FR", -45)):
    place(mid, az, 38, 8 / SCALE); render(f"{OUT}/z8_{tag}.png", False, 1080); render(f"{OUT}/z8_{tag}_g.png", True, 1080)
def closeups(prefix, s):
    sh = bw("upperarm." + s)[0]; el = bw("lowerarm." + s)[0]
    sgn = 1 if s == "l" else -1
    for tag, tgt, az, pt in (("elbow", el, 0, 38), ("elbow_side", el, sgn * 70, 20), ("pit", sh, sgn * 60, 10), ("pit_low", sh, sgn * 35, -25)):
        place(tgt, az, pt, 0.18 * H)
        for gr in (False, True): render(f"{OUT}/{prefix}_{tag}_{'g' if gr else 'n'}.png", gr, 420)
    # forearm and upper arm seen from the body side (camera between arm and trunk, trunk clipped away)
    ch = Vector((0, 0, 0.72 * H))
    for cn in ("chest", "spine"):
        if cn in arm.pose.bones: ch = arm.matrix_world @ arm.pose.bones[cn].head; break
    wr = bw("wrist." + s)[0]
    for tag, a_, b_ in (("fore_in", el, wr), ("upper_in", sh, el)):
        fm = (a_ + b_) / 2; ax = (b_ - a_).normalized(); dv = ch - fm; dv = (dv - ax * dv.dot(ax)).normalized()
        cam.location = fm + dv * 0.22; cam.rotation_euler = (-dv).to_track_quat("-Z", "Y").to_euler(); cam.data.ortho_scale = 0.18 * H
        for gr in (False, True): render(f"{OUT}/{prefix}_{tag}_{'g' if gr else 'n'}.png", gr, 420)
closeups("clip", s)
test_pose(s); closeups("test", s)
o_ = "l" if s == "r" else "r"; test_pose(o_); closeups("test2", o_)
print("RENDERED", OUT)
