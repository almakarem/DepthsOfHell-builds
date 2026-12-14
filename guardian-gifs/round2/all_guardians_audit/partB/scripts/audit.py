# Part B all-Guardians mesh audit (READ-ONLY). One Blender run per Guardian:
#   blender -b --factory-startup -P audit.py -- RAW CUR CLIPS GID SCALE OUTDIR [noren]
# Generalised from round2/olivier_ownrig/audit/scripts (extract.py, analyse.py, hands_fu.py,
# coverage.py, vis.py): raw Tripo aligned onto the shipped glb (height scale + ICP), raw faces
# with no shipped surface within 6 mm / 15 mm, classified per arm zone against the wrist plane;
# old-hand shell past the wrist; ray coverage round the upper arm and forearm (body side);
# renders at the clip_shots.gd camera (ortho 8 / scale, pitch -38) at the most-raised clip frame
# and a raised test pose (upperarm 140 from down, elbow 60), close-ups at elbow and armpit,
# each normal / green background / backfaces red.
import bpy, sys, os, json, math
import numpy as np
from mathutils import Vector, Matrix, Quaternion, Euler
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
a = sys.argv[sys.argv.index("--") + 1:]
RAW, CUR, CLIPS, GID, SCALE, OUT = a[0], a[1], a[2], a[3], float(a[4]), a[5]
NOREN = len(a) > 6 and a[6] == "noren"
os.makedirs(OUT, exist_ok=True)
R = {"gid": GID, "scale": SCALE}
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
def imp(p):
    before = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=p)
    return [o for o in bpy.data.objects if o not in before]
def arrays(objs):
    Vs, Ts, TMs, off = [], [], [], 0
    for o in objs:
        me = o.data; me.calc_loop_triangles()
        V = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", V); V = V.reshape(-1, 3)
        M = np.array(o.matrix_world); V = V @ M[:3, :3].T + M[:3, 3]
        T = np.empty(len(me.loop_triangles) * 3, dtype=np.int64); me.loop_triangles.foreach_get("vertices", T)
        TM = np.empty(len(me.loop_triangles), dtype=np.int64); me.loop_triangles.foreach_get("material_index", TM)
        Vs.append(V); Ts.append(T.reshape(-1, 3) + off); TMs.append(TM); off += len(V)
    return np.vstack(Vs), np.vstack(Ts), np.concatenate(TMs)
# ---------------- load
raw_objs = [o for o in imp(RAW) if o.type == "MESH"]
V0, T0, _ = arrays(raw_objs)
for o in raw_objs: bpy.data.objects.remove(o)
cur = imp(CUR)
arm = [o for o in cur if o.type == "ARMATURE"][0]
body = max([o for o in cur if o.type == "MESH" and not o.name.startswith("Icosphere")], key=lambda o: len(o.data.vertices))
for o in cur:
    if o.type == "MESH" and o is not body: bpy.data.objects.remove(o)
V1, T1, TM1 = arrays([body])
mats = [m.name for m in body.data.materials]
R["materials"] = [(m.name, "cull" if m.use_backface_culling else "double-sided") for m in body.data.materials]
HM = mats.index("malakar_hands") if "malakar_hands" in mats else -1
gn = [g.name for g in body.vertex_groups]
Wt = np.zeros((len(V1), len(gn)), np.float32)
for v in body.data.vertices:
    for g in v.groups: Wt[v.index, g.group] = g.weight
dom = np.array([gn[i] for i in Wt.argmax(1)])
B = {b.name: (np.array(b.head_local), np.array(b.tail_local)) for b in arm.data.bones}
H = V1[:, 2].max() - V1[:, 2].min(); k = H / 2.35
R["cur"] = {"verts": len(V1), "tris": len(T1), "height": round(float(H), 3)}
R["raw"] = {"verts": len(V0), "tris": len(T0)}
print("LOADED", GID, R["cur"], R["raw"], R["materials"])
# ---------------- align raw -> cur
kd1 = KDTree(len(V1))
for i, p in enumerate(V1): kd1.insert(Vector(p), i)
kd1.balance()
def score(P, n=4000):
    idx = np.linspace(0, len(P) - 1, n).astype(int)
    return float(np.mean([kd1.find(Vector(P[i]))[2] for i in idx]))
h0 = V0[:, 2].max() - V0[:, 2].min(); best = None
for kq in range(4):
    Rm = np.array(Matrix.Rotation(kq * math.pi / 2, 3, "Z")); P = (V0 @ Rm.T) * (H / h0)
    c0 = (P.min(0) + P.max(0)) / 2; c1 = (V1.min(0) + V1.max(0)) / 2
    P = P + np.array([c1[0] - c0[0], c1[1] - c0[1], V1[:, 2].min() - P[:, 2].min()])
    s_ = score(P)
    if best is None or s_ < best[0]: best = (s_, kq, P)
P = best[2]
for it in range(14):
    idx = np.linspace(0, len(P) - 1, 12000).astype(int); src, dst = [], []
    for i in idx:
        q, j, d = kd1.find(Vector(P[i]))
        if d < 0.03 * k: src.append(P[i]); dst.append(V1[j])
    src = np.array(src); dst = np.array(dst)
    ms, md = src.mean(0), dst.mean(0); A = (dst - md).T @ (src - ms) / len(src)
    U, S, Vt = np.linalg.svd(A); D = np.eye(3); D[2, 2] = np.sign(np.linalg.det(U @ Vt))
    Rr = U @ D @ Vt; c = np.trace(np.diag(S) @ D) / (((src - ms) ** 2).sum() / len(src))
    P = (P - ms) @ (c * Rr).T + md
V0 = P; R["align_mean_mm"] = round(score(V0) * 1000, 2); print("ALIGN", R["align_mean_mm"], "mm")
# ---------------- labels
def region(n):
    s = n[-2:] if n[-2:] in (".l", ".r") else ""; S = {".l": "L", ".r": "R"}.get(s, ""); b = n[:-2] if s else n
    if b.startswith("wing"): return S + "_wing"
    if b in ("upperarm", "upperarm_tw", "deltoid", "pit"): return S + "_upperarm"
    if b in ("lowerarm", "forearm_tw", "elbow_h", "sleeve"): return S + "_forearm"
    if b in ("wrist", "hand", "handslot") or b.split("_")[0] in ("index", "middle", "pinky", "ring", "thumb"): return S + "_hand"
    if b == "shoulder": return S + "_shoulder"
    return "body"
lab1 = np.array([region(n) for n in dom])
lab0 = np.empty(len(V0), dtype=object); d0 = np.empty(len(V0))
for i, p in enumerate(V0):
    q, j, dd = kd1.find(Vector(p)); lab0[i] = lab1[j]; d0[i] = dd
def tri_area(V, T):
    Pv = V[T]; cr = np.cross(Pv[:, 1] - Pv[:, 0], Pv[:, 2] - Pv[:, 0]); return np.linalg.norm(cr, axis=1) / 2, Pv.mean(1)
A0, C0 = tri_area(V0, T0); A1, C1 = tri_area(V1, T1)
bvh1 = BVHTree.FromPolygons([tuple(p) for p in V1], [tuple(t) for t in T1], all_triangles=True)
bvh0 = BVHTree.FromPolygons([tuple(p) for p in V0], [tuple(t) for t in T0], all_triangles=True)
def nearest_d(C, bvh, cap):
    out = np.full(len(C), cap)
    for i, c in enumerate(C):
        r = bvh.find_nearest(Vector(c), cap)
        if r[0] is not None: out[i] = r[3]
    return out
dr0 = nearest_d(C0, bvh1, 0.05)        # raw tri -> nearest shipped surface
dr1 = nearest_d(C1, bvh0, 0.05)        # shipped tri -> nearest raw surface
miss6 = dr0 > 0.006; miss15 = dr0 > 0.015
add6 = dr1 > 0.006
# raw islands (welded)
kw = np.round(V0 / 1e-5).astype(np.int64); _, wid = np.unique(kw, axis=0, return_inverse=True); wid = wid.reshape(-1)
par = np.arange(wid.max() + 1)
def find(x):
    while par[x] != x: par[x] = par[par[x]]; x = par[x]
    return x
for t in wid[T0]:
    r0 = find(t[0]); par[find(t[1])] = r0; par[find(t[2])] = r0
isl = np.unique(np.array([find(t[0]) for t in wid[T0]]), return_inverse=True)[1].reshape(-1)
tl0 = lab0[T0[:, 0]]
def segd(C, A_, B_):
    AB = B_ - A_; t = np.clip((C - A_) @ AB / (AB @ AB), 0, 1); return np.linalg.norm(C - A_ - t[:, None] * AB, axis=1), t
R["arms"] = {}
zone0 = np.full(len(T0), "", dtype=object)
for S in "RL":
    s = "." + S.lower()
    Sh = B["upperarm" + s][0]; E = B["lowerarm" + s][0]; Wr = B["wrist" + s][0]
    af = (Wr - E) / np.linalg.norm(Wr - E); Lfa = np.linalg.norm(Wr - E); Lua = np.linalg.norm(E - Sh)
    def zones(C, lab):
        side = (C[:, 0] < 0) if S == "R" else (C[:, 0] > 0)
        tw = (C - Wr) @ af
        rf, tf = segd(C, E, Wr); ru, tu = segd(C, Sh, E)
        armlab = np.isin(lab, [S + "_upperarm", S + "_forearm", S + "_hand", S + "_shoulder"])
        near_arm = armlab | (np.minimum(rf, ru) < 0.07 * k)
        z = np.full(len(C), "", dtype=object)
        rax = np.linalg.norm((C - Wr) - np.outer(tw, af), axis=1)   # radial distance to the forearm axis carried past the wrist
        hand = side & (tw > 0) & (tw < 0.3 * k) & (rax < 0.12 * k) & (armlab | (lab == ""))
        z[hand] = "hand"
        fa = side & (tw <= 0) & (tw >= -Lfa) & (rf < 0.18 * k) & near_arm & (z == "")
        elb = side & (np.linalg.norm(C - E, axis=1) < 0.07 * k) & near_arm & (z == "")
        z[elb] = "elbow"; z[fa & (z == "")] = "forearm"
        ua = side & (ru < 0.2 * k) & (tu > 0) & near_arm & (z == "")
        z[ua] = "upperarm"
        cont = side & (z == "") & (np.minimum(rf, np.linalg.norm(C - Wr, axis=1)) < 0.16 * k) & (C[:, 2] < E[2])
        z[cont] = "contact_body"
        return z, tw, rf, ru, tu
    z0, tw0, rf0, ru0, tu0 = zones(C0, tl0)
    z1, tw1, rf1, ru1, tu1 = zones(C1, lab1[T1[:, 0]])
    zone0[z0 != ""] = np.char.add(S + "_", z0[z0 != ""].astype(str))
    r = {"bones": {"shoulder": Sh.round(3).tolist(), "elbow": E.round(3).tolist(), "wrist": Wr.round(3).tolist(),
                   "forearm_len": round(float(Lfa), 3), "upperarm_len": round(float(Lua), 3)}}
    for zn in ("hand", "forearm", "elbow", "upperarm", "contact_body"):
        m = z0 == zn
        r[zn] = {"raw_cm2": round(float(A0[m].sum()) * 1e4, 1),
                 "removed6_cm2": round(float(A0[m & miss6].sum()) * 1e4, 1),
                 "removed15_cm2": round(float(A0[m & miss15].sum()) * 1e4, 1),
                 "added6_cm2": round(float(A1[(z1 == zn) & add6].sum()) * 1e4, 1),
                 "cur_cm2": round(float(A1[z1 == zn].sum()) * 1e4, 1)}
    # removed above the wrist by forearm quarter (elbow -> wrist) and >2 cm above wrist
    q = []
    for qi in range(4):
        m = (z0 == "forearm") & miss15 & (-tw0 > Lfa * (3 - qi) / 4) & (-tw0 <= Lfa * (4 - qi) / 4)
        q.append(round(float(A0[m].sum()) * 1e4, 1))
    r["forearm_removed15_quarters_elbow_to_wrist_cm2"] = q
    above = np.isin(z0, ["forearm", "elbow", "upperarm"]) & miss15 & (tw0 < -0.02 * k)
    r["removed15_above_wrist_2cm_cm2"] = round(float(A0[above].sum()) * 1e4, 1)
    r["removed15_max_reach_above_wrist_cm"] = round(float(-tw0[above].min()) * 100 / k, 1) if above.any() else 0.0
    # islands that lost faces above the wrist
    rows = []
    for ii in np.unique(isl[above]):
        mI = isl == ii; mr = mI & miss15
        rows.append({"island_tris": int(mI.sum()), "island_cm2": round(float(A0[mI].sum()) * 1e4, 1),
                     "removed_cm2": round(float(A0[mr].sum()) * 1e4, 1), "removed_above_wrist_cm2": round(float(A0[mr & above].sum()) * 1e4, 1),
                     "whole_island": bool(mr.sum() == mI.sum()), "centre": C0[mr & above].mean(0).round(3).tolist()})
    rows.sort(key=lambda x: -x["removed_above_wrist_cm2"]); r["islands_lost_above_wrist"] = rows[:8]
    # old Tripo hand shell left past the wrist (raw-matching shipped faces, not the CC0 hand material)
    past = (z1 == "hand") & (tw1 > 0.02 * k) & (TM1 != HM) & ~add6
    fo = past & ~np.isin(dom[T1[:, 0]], ["wrist" + s, "hand" + s, "handslot" + s]) & ~np.array([n.split("_")[0] in ("index", "middle", "pinky", "ring", "thumb") for n in dom[T1[:, 0]]])
    r["old_shell_past_wrist_2cm_cm2"] = round(float(A1[past].sum()) * 1e4, 1)
    r["old_shell_past_wrist_forearm_skinned_cm2"] = round(float(A1[fo].sum()) * 1e4, 1)
    r["old_shell_max_reach_past_wrist_cm"] = round(float(tw1[past].max()) * 100 / k, 1) if past.any() else 0.0
    r["cc0_hand_cm2"] = round(float(A1[(TM1 == HM) & ((C1[:, 0] < 0) if S == "R" else (C1[:, 0] > 0))].sum()) * 1e4, 1)
    R["arms"][S] = r
    print("ARM", S, json.dumps({kk: vv for kk, vv in r.items() if kk not in ("islands_lost_above_wrist",)}))
R["totals"] = {"raw_removed15_cm2": round(float(A0[miss15].sum()) * 1e4, 1), "raw_removed6_cm2": round(float(A0[miss6].sum()) * 1e4, 1),
               "cur_added6_cm2": round(float(A1[add6].sum()) * 1e4, 1)}
# ---------------- coverage round the limb axes (rest pose), body side
NA = 72; ANG = np.arange(NA) * 2 * np.pi / NA
def cover(V, T, lab_t, S, A_, B_):
    n = (B_ - A_) / np.linalg.norm(B_ - A_); keep = np.isin(lab_t, [S + "_upperarm", S + "_forearm", S + "_hand", S + "_shoulder"])
    e1 = np.array([0, -1.0, 0]); e1 = e1 - (e1 @ n) * n; e1 /= np.linalg.norm(e1); e2 = np.cross(n, e1)
    if S == "R": e2 = -e2
    rows = []
    for t in (0.2, 0.35, 0.5, 0.65, 0.8):
        Pp = A_ + t * (B_ - A_); s_ = (V - Pp) @ n; st = s_[T]
        cr = keep & (st.min(1) < 0) & (st.max(1) > 0); segs = []
        for tt in T[cr]:
            pts = []
            for i, j in ((0, 1), (1, 2), (2, 0)):
                si, sj = s_[tt[i]], s_[tt[j]]
                if (si < 0) != (sj < 0):
                    u = si / (si - sj); p = V[tt[i]] + u * (V[tt[j]] - V[tt[i]]); pts.append(((p - Pp) @ e1, (p - Pp) @ e2))
            if len(pts) == 2: segs.append(pts)
        segs = np.array(segs).reshape(-1, 2, 2); hits = np.zeros(NA, int)
        if len(segs):
            A2 = segs[:, 0]; Dd = segs[:, 1] - A2
            for kk, th in enumerate(ANG):
                rr = np.array([np.cos(th), np.sin(th)]); den = rr[0] * (-Dd[:, 1]) - rr[1] * (-Dd[:, 0]); ok = np.abs(den) > 1e-12
                tq = (A2[:, 0] * (-Dd[:, 1]) - A2[:, 1] * (-Dd[:, 0])) / np.where(ok, den, 1)
                uq = (rr[0] * A2[:, 1] - rr[1] * A2[:, 0]) / np.where(ok, den, 1)
                hits[kk] = int((ok & (tq > 0) & (tq < 0.2 * k) & (uq >= 0) & (uq <= 1)).sum())
        deg = np.degrees(ANG); bs = (deg >= 45) & (deg < 180)
        rows.append({"t": t, "all": round(float((hits > 0).mean()), 3), "body_side": round(float((hits[bs] > 0).mean()), 3),
                     "layers": round(float(hits.mean()), 2), "hits": hits.tolist()})
    return rows
R["coverage"] = {}
for S in "RL":
    s = "." + S.lower()
    for limb, A_, B_ in (("upperarm", B["upperarm" + s][0], B["lowerarm" + s][0]), ("forearm", B["lowerarm" + s][0], B["wrist" + s][0])):
        for nm, V, T, lt in (("raw", V0, T0, tl0), ("cur", V1, T1, lab1[T1[:, 0]])):
            R["coverage"][f"{S}_{limb}_{nm}"] = cover(V, T, lt, S, A_, B_)
        print("COV", S, limb, "raw", [r["body_side"] for r in R["coverage"][f"{S}_{limb}_raw"]], "cur", [r["body_side"] for r in R["coverage"][f"{S}_{limb}_cur"]],
              "layers cur", [r["layers"] for r in R["coverage"][f"{S}_{limb}_cur"]])
np.savez(OUT + "/mesh.npz", V0=V0, T0=T0, miss6=miss6, miss15=miss15, zone0=zone0.astype(str), V1=V1, T1=T1, add6=add6)
json.dump(R, open(OUT + "/audit.json", "w"), indent=1)
if NOREN: sys.exit(0)
# ---------------- diff mesh (raw arms, removed faces yellow) for detail pages
def mkobj(name, V, T, colidx, cols):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in V], [], [tuple(t) for t in T]); me.update()
    for c in cols:
        m = bpy.data.materials.new(name + str(len(me.materials))); m.use_nodes = True
        bsdf = m.node_tree.nodes["Principled BSDF"]; bsdf.inputs["Base Color"].default_value = c; m.use_backface_culling = False; me.materials.append(m)
    me.polygons.foreach_set("material_index", colidx.astype(np.int32)); me.update()
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); return o
armz = np.char.find(zone0.astype(str), "_") >= 0
keepT = armz
ci = np.where(miss15[keepT], 1, np.where(miss6[keepT], 2, 0))
diffo = mkobj("rawdiff", V0, T0[keepT], ci, [(0.55, 0.55, 0.6, 1), (1.0, 0.85, 0.0, 1), (1.0, 0.45, 0.0, 1)])
diffo.hide_render = True
# ---------------- clips
keep = set(sc.objects); na = set(bpy.data.actions)
bpy.ops.import_scene.gltf(filepath=CLIPS)
for o in list(sc.objects):
    if o not in keep: bpy.data.objects.remove(o)
acts = {x.name: x for x in bpy.data.actions if x not in na}
ad = arm.animation_data or arm.animation_data_create()
def setact(n):
    ac = acts[n]; ad.action = ac
    if hasattr(ad, "action_slot") and len(getattr(ac, "slots", [])): ad.action_slot = ac.slots[0]
    return [int(x) for x in ac.frame_range]
def bw(n): return arm.matrix_world @ arm.pose.bones[n].head, arm.matrix_world @ arm.pose.bones[n].tail
def raise_deg(s):
    h, t = bw("upperarm." + s); v = (t - h).normalized(); return math.degrees(math.acos(max(-1, min(1, -v.z))))
def elbow_deg(s):
    h, t = bw("upperarm." + s); h2, t2 = bw("lowerarm." + s); return math.degrees((t - h).angle(t2 - h2))
pk = None; per = {}
for n in sorted(acts):
    f0, f1 = setact(n); b_ = None
    for f in range(f0, f1 + 1):
        sc.frame_set(f)
        for s in "rl":
            r_ = raise_deg(s)
            if b_ is None or r_ > b_[0]: b_ = (r_, f, s, elbow_deg(s))
    per[n] = {"raise": round(b_[0], 1), "frame": b_[1], "side": b_[2], "elbow": round(b_[3], 1)}
    if pk is None or b_[0] > pk[0]: pk = (b_[0], b_[1], b_[2], b_[3], n)
R["clip_raise"] = per; R["pick"] = {"clip": pk[4], "frame": pk[1], "side": pk[2], "raise_deg": round(pk[0], 1), "elbow_deg": round(pk[3], 1)}
print("PICK", R["pick"])
# ---------------- render setup
sc.render.engine = "BLENDER_EEVEE"; sc.view_settings.view_transform = "Standard"
world = bpy.data.worlds.new("w"); sc.world = world; world.use_nodes = True
nt = world.node_tree; bg = nt.nodes["Background"]
amb = nt.nodes.new("ShaderNodeBackground"); amb.inputs["Color"].default_value = (0.55, 0.5, 0.6, 1); amb.inputs["Strength"].default_value = 0.6
lp = nt.nodes.new("ShaderNodeLightPath"); mx = nt.nodes.new("ShaderNodeMixShader"); wo = nt.nodes["World Output"]
nt.links.new(lp.outputs["Is Camera Ray"], mx.inputs[0]); nt.links.new(amb.outputs[0], mx.inputs[1]); nt.links.new(bg.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], wo.inputs["Surface"])
sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); sun.data.energy = 3.0; sc.collection.objects.link(sun)
sun.rotation_euler = Euler((math.radians(50), 0, math.radians(-30)))
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = "ORTHO"; cam.data.clip_start = 0.01; cam.data.clip_end = 100
# backfaces red switch on every body material
FLAGS = []
for m in body.data.materials:
    if not m.use_nodes: continue
    t_ = m.node_tree; out = [n for n in t_.nodes if n.type == "OUTPUT_MATERIAL"][0]
    if not out.inputs["Surface"].links: continue
    src = out.inputs["Surface"].links[0].from_socket
    geo = t_.nodes.new("ShaderNodeNewGeometry"); mul = t_.nodes.new("ShaderNodeMath"); mul.operation = "MULTIPLY"; mul.inputs[1].default_value = 0
    em = t_.nodes.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (1, 0, 0, 1); em.inputs["Strength"].default_value = 1.5
    mxs = t_.nodes.new("ShaderNodeMixShader")
    t_.links.new(geo.outputs["Backfacing"], mul.inputs[0]); t_.links.new(mul.outputs[0], mxs.inputs[0])
    t_.links.new(src, mxs.inputs[1]); t_.links.new(em.outputs[0], mxs.inputs[2]); t_.links.new(mxs.outputs[0], out.inputs["Surface"])
    FLAGS.append(mul)
def place(target, az_deg, pitch_deg, size):
    az = math.radians(az_deg); el = math.radians(pitch_deg)
    d = Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el)))
    cam.location = target + d * 20; cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler(); cam.data.ortho_scale = size
def render(path, mode, res):
    sc.render.resolution_x = sc.render.resolution_y = res
    bg.inputs["Color"].default_value = (0.0, 1.0, 0.0, 1) if mode == "g" else (0.09, 0.07, 0.08, 1)
    for f in FLAGS: f.inputs[1].default_value = 1.0 if mode == "r" else 0.0
    sc.render.filepath = path; bpy.ops.render.render(write_still=True)
def views(tag, sides):
    mid = Vector((0, 0, 1.3 / SCALE))
    for vt, az in (("facing", 0), ("FL", 45), ("FR", -45)):
        place(mid, az, 38, 8 / SCALE)
        for md in ("n", "g"): render(f"{OUT}/{tag}_{vt}_{md}.png", md, 1080)
    for s in sides:
        sg = 1 if s == "l" else -1
        E = bw("lowerarm." + s)[0]; Sh = bw("upperarm." + s)[0]
        place(E, 0, 38, 0.9 * k); [render(f"{OUT}/{tag}_elbow{s}_{md}.png", md, 640) for md in ("n", "g", "r")]
        place(E, sg * 75, 10, 0.9 * k); [render(f"{OUT}/{tag}_elbowside{s}_{md}.png", md, 640) for md in ("n", "g", "r")]
        pit = Sh + Vector((0, 0, -0.06 * k))
        place(pit, sg * 35, -15, 0.9 * k); [render(f"{OUT}/{tag}_pit{s}_{md}.png", md, 640) for md in ("n", "g", "r")]
        place(pit, sg * 90, 20, 0.9 * k); [render(f"{OUT}/{tag}_pitside{s}_{md}.png", md, 640) for md in ("n", "g", "r")]
# 1. most raised clip frame
setact(pk[4]); sc.frame_set(pk[1]); views("clip", [pk[2]])
# 2. raised test pose: upperarm 140 deg from straight down (out to the side), elbow bent 60 forward
ad.action = None
for pb in arm.pose.bones:
    pb.location = (0, 0, 0); pb.rotation_quaternion = (1, 0, 0, 0); pb.rotation_euler = (0, 0, 0); pb.scale = (1, 1, 1)
bpy.context.view_layer.update()
def rot_bone(name, q):
    pb = arm.pose.bones[name]; h = pb.head.copy()
    pb.matrix = Matrix.Translation(h) @ q.to_matrix().to_4x4() @ Matrix.Translation(-h) @ pb.matrix
    bpy.context.view_layer.update()
def desc(a_, b_):
    p = arm.pose.bones[b_].parent
    while p:
        if p.name == a_: return True
        p = p.parent
    return False
for s in "lr":
    sg = 1 if s == "l" else -1
    pb = arm.pose.bones["upperarm." + s]; d = (pb.tail - pb.head).normalized()
    t = Vector((sg * math.sin(math.radians(140)), 0, -math.cos(math.radians(140)))).normalized()
    q = d.rotation_difference(t)
    rot_bone("upperarm." + s, q)
    for hb, fr in (("deltoid." + s, 1.0), ("pit." + s, 0.5)):
        if hb in arm.pose.bones and not desc("upperarm." + s, hb): rot_bone(hb, Quaternion(q.axis, q.angle * fr))
    pl = arm.pose.bones["lowerarm." + s]; d2 = (pl.tail - pl.head).normalized()
    ax = d2.cross(Vector((0, -1, 0))).normalized(); q2 = Quaternion(ax, math.radians(60))
    rot_bone("lowerarm." + s, q2)
R["test_pose"] = {s: {"raise_deg": round(raise_deg(s), 1), "elbow_deg": round(elbow_deg(s), 1)} for s in "lr"}
print("TEST", R["test_pose"])
views("test", ["r", "l"])
json.dump(R, open(OUT + "/audit.json", "w"), indent=1)
# 3. raw-vs-shipped diff views of the arms (rest pose; yellow = gone >15 mm, orange = moved 6-15 mm)
body.hide_render = True; diffo.hide_render = False
for s in "rl":
    sg = 1 if s == "l" else -1
    c = Vector(B["lowerarm." + s][0].tolist())
    for vt, az, el in (("front", 0, 5), ("back", 180, 5), ("out", sg * 90, 5)):
        place(c, az, el, 1.5 * k); render(f"{OUT}/diff_{s}_{vt}_n.png", "n", 560)
print("ALLDONE")
