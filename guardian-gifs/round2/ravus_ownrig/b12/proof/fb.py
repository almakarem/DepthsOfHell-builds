# fb.py -- <rig.glb> <clips.glb> <outdir> <tag>
# Front-band prototype + measure. FB='{json}' applies the band in memory (else the glb's own weights).
# MASK=<npz from rig_a MASKDUMP> gives the coat mask (nearest dumped vertex).
# Renders SHOTS ("clip:frame;...") in VIEWS, and METRIC clips ("walk,run") every STEP frames:
#   free  = pixels of the coat's front-edge pieces outside the rest of the body's silhouette (a free line)
#   width = free pixels / free run length (px) -> thinness
#   poke  = cm the leg's front passes the coat's front, seen from the side (per leg, z 0.35-1.0)
import sys, os, json, math
sys.path.append(os.environ["DOH_PIL"])
import bpy, bmesh
import numpy as np
from mathutils import Vector, Matrix
from mathutils.kdtree import KDTree
A = sys.argv[sys.argv.index("--") + 1:]
GLB, CLIPS, OUT, TAG = A[:4]
R = "C:/Users/TheAMSA/Documents/Projects/DoH_rigs_rv"
sys.path.insert(0, R + "/tools/character_fit")
import helpers_drive as HD, gmoves as GM
from PIL import Image
os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.scene.render.fps = 60
bpy.ops.import_scene.gltf(filepath=GLB)
rig = next(o for o in bpy.data.objects if o.type == "ARMATURE")
me = max((o for o in bpy.data.objects if o.type == "MESH" and o.parent == rig), key=lambda o: len(o.data.vertices))
b4 = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=CLIPS)
for o in set(bpy.data.objects) - b4: bpy.data.objects.remove(o, do_unlink=True)
b4 = set(bpy.data.objects)
GM.attach_held(rig, json.load(open(R + "/data/mob_models.json", encoding="utf-8"))["ravus"]["tripo"]["held"])
props = [o for o in set(bpy.data.objects) - b4 if o.type == "MESH"]
CORR = json.loads(me.data.get("correctives", "{}")) if me.data.get("correctives") else {}
sc = bpy.context.scene
V = me.data.vertices; n = len(V)
co = np.array([tuple(me.matrix_world @ v.co) for v in V])
gn = {g.index: g.name for g in me.vertex_groups}
# coat mask
if os.environ.get("MASK"):
    D = np.load(os.environ["MASK"]); kd = KDTree(len(D["co"]))
    for i, c in enumerate(D["co"]): kd.insert(c, i)
    kd.balance()
    kilt = np.array([bool(D["kilt"][kd.find(c)[1]]) and kd.find(c)[2] < 0.02 for c in co])
else:
    kilt = np.zeros(n, bool)
# loose parts
bm = bmesh.new(); bm.from_mesh(me.data); bm.verts.ensure_lookup_table()
lab = np.full(n, -1); k = 0
for v in bm.verts:
    if lab[v.index] >= 0: continue
    st = [v]; lab[v.index] = k
    while st:
        x = st.pop()
        for e in x.link_edges:
            y = e.other_vert(x)
            if lab[y.index] < 0: lab[y.index] = k; st.append(y)
    k += 1
EDGEP = {"l": [1191, 1236, 1193], "r": [13, 153]}
edge_l = np.isin(lab, EDGEP["l"]); edge_r = np.isin(lab, EDGEP["r"])
if os.environ.get("EDGEREF"):
    if os.environ.get("EDGESAVE"):
        np.savez(os.environ["EDGEREF"], l=co[edge_l], r=co[edge_r])
    else:
        Rf = np.load(os.environ["EDGEREF"]); kd_ = KDTree(n)
        for i, c in enumerate(co): kd_.insert(c, i)
        kd_.balance()
        for nm_ in ("l", "r"):
            hit = set(lab[kd_.find(c)[1]] for c in Rf[nm_] if kd_.find(c)[2] < 0.003)
            m_ = np.isin(lab, list(hit))
            if nm_ == "l": edge_l = m_
            else: edge_r = m_
        print("EDGEREF parts", int(edge_l.sum()), int(edge_r.sum()))
print("coat mask %d, edge pieces l %d r %d, in mask %d %d" % (kilt.sum(), edge_l.sum(), edge_r.sum(), (kilt & edge_l).sum(), (kilt & edge_r).sum()))

def smooth(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)

def getW():
    W = {g.name: np.zeros(n) for g in me.vertex_groups}
    for i, v in enumerate(V):
        for g in v.groups: W[gn[g.group]][i] = g.weight
    return W

def setW(W, idx):
    for b, w in W.items():
        g = me.vertex_groups[b]
        for i in idx:
            if w[i] > 1e-4: g.add([int(i)], float(w[i]), "REPLACE")
            else:
                try: g.remove([int(i)])
                except RuntimeError: pass

def segd(p, a, b):
    a = np.array(a); b = np.array(b); ab = b - a; t = np.clip(((p - a) @ ab) / (ab @ ab), 0, 1)
    return np.linalg.norm(p - (a + t[:, None] * ab), axis=1)
legm = {}
for s, sg in (("l", 1), ("r", -1)):
    h_, k_, a_ = (0.11 * sg, 0.02, 1.12), (0.165 * sg, 0.0, 0.64), (0.19 * sg, 0.05, 0.13)
    legm[s] = (np.minimum(segd(co, h_, k_), segd(co, k_, a_)) < 0.115) & ~kilt & (sg * co[:, 0] > 0.02)
FB = json.loads(os.environ["FB"]) if os.environ.get("FB") else None
if FB:
    W = getW()
    W0 = {b: w.copy() for b, w in W.items()}
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import fbcore
    fbcore.front_band(co, W, kilt, FB, smooth, KDTree, legm['l'] | legm['r'])
    ch = np.nonzero(sum(np.abs(W[b] - W0[b]) for b in W) > 1e-4)[0]
    setW(W, ch); print("FB changed %d vertices" % len(ch))
    LEGB = [b for b in W if b.split(".")[0] in ("upperleg", "lowerleg", "thigh_tw", "knee_h")]
    for nm_, m_ in (("edge_l", edge_l), ("edge_r", edge_r)):
        print("  %s mean leg %.2f -> %.2f, hips %.2f -> %.2f" % (nm_, sum(W0[b][m_] for b in LEGB).mean(), sum(W[b][m_] for b in LEGB).mean(), W0["hips"][m_].mean(), W["hips"][m_].mean()))

sc.render.engine = "BLENDER_WORKBENCH"; sc.display.shading.light = "STUDIO"; sc.display.shading.color_type = "TEXTURE"
sc.view_settings.exposure = 0.4; sc.display.shading.show_backface_culling = True
RES = int(os.environ.get("RES", 600)); sc.render.resolution_x = sc.render.resolution_y = RES
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = "ORTHO"; cam.data.clip_end = 40
P38 = Matrix.Rotation(math.radians(-38), 3, "X") @ Vector((0, 1, 0))
DIRS = {"gl": Matrix.Rotation(math.radians(45), 3, "Z") @ P38, "gr": Matrix.Rotation(math.radians(-45), 3, "Z") @ P38,
        "gf": P38, "front": Vector((0, 1, 0)), "sl": Vector((-1, 0, 0)), "sr": Vector((1, 0, 0))}
P52 = Matrix.Rotation(math.radians(-52), 3, "X") @ Vector((0, 1, 0))
DIRS.update({"Gl": Matrix.Rotation(math.radians(45), 3, "Z") @ P52, "Gr": Matrix.Rotation(math.radians(-45), 3, "Z") @ P52, "Gf": P52})
# gl: camera off his left front (the game's "front-right" still: shows his LEFT skirt); gr: off his right front
bpy.ops.mesh.primitive_plane_add(size=12, location=(0, 0, 0))
fl = bpy.context.active_object; fm = bpy.data.materials.new("floor"); fm.diffuse_color = (0.18, 0.17, 0.16, 1); fl.data.materials.append(fm)
def correctives():
    if not CORR or not me.data.shape_keys: return
    m_ = HD.measure(rig.pose.bones); kb = me.data.shape_keys.key_blocks
    for name, c in CORR.items():
        if name in kb:
            a_ = m_.get(c["joint"], 0.0); kb[name].value = max(0.0, min(1.0, (a_ - c["from"]) / (c["to"] - c["from"])))
acts = {a.name[6:]: a for a in bpy.data.actions if a.name.startswith("ravus_")}
pb = rig.pose.bones; Wm = rig.matrix_world
def pose(nm, fr):
    act = acts[nm]; GM.HELD_CLIP[0] = act.name
    rig.animation_data_create(); rig.animation_data.action = act
    if hasattr(act, "slots") and len(act.slots): rig.animation_data.action_slot = act.slots[0]
    f0, f1 = (int(round(x)) for x in act.frame_range); f = f1 if int(fr) < 0 else int(fr)
    sc.frame_set(f); sc.frame_set(f); correctives(); bpy.context.view_layer.update(); return f
def aim(v, ortho=None):
    hip = Wm @ pb["hips"].head; head = Wm @ pb["head"].head
    c_ = Vector(((hip.x + head.x) / 2, (hip.y + head.y) / 2, (hip.z + head.z) / 2 - 0.15)) if ortho or not os.environ.get("CZ") else Vector((hip.x, hip.y, hip.z + float(os.environ["CZ"]))); d = DIRS[v].normalized()
    cam.data.ortho_scale = ortho or float(os.environ.get("ORTHO", 2.8)); cam.location = c_ - d * 8
    cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler(); bpy.context.view_layer.update(); return d
VIEWS = os.environ.get("VIEWS", "gl,gr,sl,sr").split(",")
for sh in filter(None, os.environ.get("SHOTS", "").split(";")):
    c_, f_ = sh.split(":"); f = pose(c_, f_)
    for v in VIEWS:
        aim(v); sc.render.filepath = os.path.join(OUT, "%s_%s_f%d_%s.png" % (TAG, c_, f, v)); bpy.ops.render.render(write_still=True)

# ---- metrics: ID masks by flat colour (red = edge pieces of the side the view shows, white = rest of body)
if os.environ.get("METRIC"):
    from bpy_extras.object_utils import world_to_camera_view
    MR = 300
    red = bpy.data.materials.new("R"); red.diffuse_color = (1, 0, 0, 1)
    wht = bpy.data.materials.new("Wt"); wht.diffuse_color = (1, 1, 1, 1)
    me.data.materials.append(red); ri = len(me.data.materials) - 1
    me.data.materials.append(wht); wi = len(me.data.materials) - 1
    orig = np.zeros(len(me.data.polygons), int); me.data.polygons.foreach_get("material_index", orig)
    for o in props: o.hide_render = True
    fl.hide_render = True
    sc.display.shading.light = "FLAT"; sc.display.shading.color_type = "MATERIAL"
    sc.view_settings.view_transform = "Standard"; sc.view_settings.exposure = 0
    sc.render.film_transparent = True
    sc.render.resolution_x = sc.render.resolution_y = MR
    pv = np.zeros(len(me.data.polygons) * 0, int)
    polyv = [tuple(p.vertices) for p in me.data.polygons]
    def paint(sel):
        mi = np.array([ri if all(sel[i] for i in pv_) else wi for pv_ in polyv])
        me.data.polygons.foreach_set("material_index", mi); me.data.update()
    def grab(nm_="_m"):
        p = os.path.join(OUT, (nm_ if os.environ.get("MDUMP") else "_m_" + TAG) + ".png"); sc.render.filepath = p; bpy.ops.render.render(write_still=True)
        a = np.asarray(Image.open(p).convert("RGBA")).astype(int)
        al = a[:, :, 3] > 128; r_ = al & (a[:, :, 0] > 150) & (a[:, :, 1] < 80); return r_, al & ~r_
    def runlen(m):
        ys, xs = np.nonzero(m)
        if len(ys) < 3: return 0.0
        P = np.stack([xs, ys], 1).astype(float); P -= P.mean(0)
        u, s, vt = np.linalg.svd(P, full_matrices=False); t = P @ vt[0]
        return float(t.max() - t.min() + 1)
    # leg/coat masks for the side poke (glb space): leg = not coat, mostly that leg's weights
    W = getW()
    print("leg masks", {s: int(m.sum()) for s, m in legm.items()})
    armw = sum(W[b] for b in W if b.split(".")[0] in ("upperarm", "lowerarm", "hand", "wrist", "forearm_tw", "upperarm_tw", "elbow_h", "pit", "deltoid") or b.startswith(("thumb", "index", "middle", "ring", "pinky", "f_")))
    coat_side = {}
    for s, sg in (("l", 1), ("r", -1)):
        coat_side[s] = ~legm["l"] & ~legm["r"] & (armw < 0.2) & (co[:, 2] < 1.25) & (co[:, 2] > 0.15) & (sg * co[:, 0] > 0.03) & (co[:, 1] < 0.02) & (np.abs(co[:, 0]) < 0.55)
    print("coat side masks", {s: int(m.sum()) for s, m in coat_side.items()})
    res = {}
    STEP = int(os.environ.get("STEP", 4))
    for clip in os.environ["METRIC"].split(","):
        act = acts[clip]; f0, f1 = (int(round(x)) for x in act.frame_range)
        rows = []
        for f in range(f0, f1 + 1, STEP):
            pose(clip, f)
            dg = bpy.context.evaluated_depsgraph_get(); ev = me.evaluated_get(dg); em = ev.to_mesh()
            P = np.array([tuple(ev.matrix_world @ v.co) for v in em.vertices]); ev.to_mesh_clear()
            hip = Wm @ pb["hips"].head
            row = {"f": f}
            for v, side in (("gl", "l"), ("gl", "r"), ("gr", "l"), ("gr", "r"), ("gf", "l"), ("gf", "r")):
                aim(v, 2.8); paint(coat_side[side] if os.environ.get("SIDEM") else (edge_l if side == "l" else edge_r))
                rm, bm_ = grab("m_%s_%s_f%d_%s%s" % (TAG, clip, f, v, side))
                # slivers: red horizontal runs of <= 3 px (edge-on coat, ~1 cm/px); "free" ones touch background
                sl_ = fr_ = 0; thin = 0
                zs_ = [world_to_camera_view(sc, cam, Vector((hip.x, hip.y, z_))).y for z_ in (0.45, 1.15)]
                r0_, r1_ = sorted(int((1 - t) * MR) for t in zs_)
                for yy in range(rm.shape[0]):
                    r_ = rm[yy]
                    if not r_.any(): continue
                    d_ = np.diff(np.concatenate([[0], r_.astype(int), [0]])); st_ = np.nonzero(d_ == 1)[0]; en_ = np.nonzero(d_ == -1)[0]
                    ln_ = en_ - st_
                    if ln_.max() <= 3: thin += 1
                    for a0, a1 in zip(st_, en_):
                        if a1 - a0 > 6: continue
                        sl_ += a1 - a0
                        lft = bm_[yy, max(0, a0 - 2):a0].any(); rgt = bm_[yy, a1:a1 + 2].any()
                        if (not lft or not rgt) and r0_ <= yy < r1_: fr_ += a1 - a0
                row["%s_%s_sliver" % (v, side)] = int(sl_); row["%s_%s_free" % (v, side)] = int(fr_)
                row["%s_%s_thin" % (v, side)] = thin
            # side poke (render): leg faces red, the rest white; per image row (z 0.35-0.95) the visible leg's
            # frontmost pixel against the rest's frontmost pixel, in his facing direction (cm, + = leg ahead)
            for v, s in (("sl", "l"), ("sr", "r")):
                aim(v, 2.8); paint(legm[s]); rm, bm_ = grab()
                fwd = Vector(tuple(Wm.to_3x3() @ (pb["hips"].matrix.to_3x3() @ Vector((0, 0, 0))))) if False else None
                # facing: sl -> screen left (-y), sr -> screen right
                sgn = -1 if v == "sl" else 1
                zs = [world_to_camera_view(sc, cam, Vector((hip.x, hip.y, z_))).y for z_ in (float(os.environ.get("PZ0", 0.5)), 0.95)]
                r0, r1 = sorted(int((1 - t) * MR) for t in zs)
                worst = -99.0; nrows = 0
                for yy in range(r0, r1):
                    lx = np.nonzero(rm[yy])[0]; cx = np.nonzero(bm_[yy])[0]
                    if not len(lx) or not len(cx): continue
                    ahead = (lx.max() - cx.max()) if sgn > 0 else (cx.min() - lx.min())
                    worst = max(worst, ahead * 2.8 / MR * 100)
                    if ahead >= 2: nrows += 1
                row["poke_" + s] = round(worst, 1); row["pokerows_" + s] = nrows
            rows.append(row)
            print("MROW", clip, json.dumps(row))
        res[clip] = rows
    me.data.polygons.foreach_set("material_index", orig)
    json.dump(res, open(os.path.join(OUT, "metric_%s.json" % TAG), "w"), indent=0)
    for clip, rows in res.items():
        keys = [k_ for k_ in rows[0] if k_ != "f"]
        print("METRIC", TAG, clip, " ".join("%s=%s" % (k_, max(r[k_] for r in rows)) for k_ in keys))

# ---- HLP="1191,1236;1193" : textured renders with each group of loose parts tinted red (SHOTS x VIEWS)
if os.environ.get("HLP"):
    red2 = bpy.data.materials.new("R2"); red2.diffuse_color = (1, 0.1, 0.1, 1)
    me.data.materials.append(red2); r2 = len(me.data.materials) - 1
    orig2 = np.zeros(len(me.data.polygons), int); me.data.polygons.foreach_get("material_index", orig2)
    sc.display.shading.color_type = "MATERIAL" if os.environ.get("HLFLAT") else "TEXTURE"
    for grp in os.environ["HLP"].split(";"):
        sel = np.isin(lab, [int(x) for x in grp.split(",")])
        mi = orig2.copy()
        for k_, p_ in enumerate(me.data.polygons):
            if sel[p_.vertices[0]]: mi[k_] = r2
        me.data.polygons.foreach_set("material_index", mi); me.data.update()
        for sh in os.environ.get("SHOTS", "").split(";"):
            c_, f_ = sh.split(":"); f = pose(c_, f_)
            for v in VIEWS:
                aim(v); sc.render.filepath = os.path.join(OUT, "hl_%s_%s_%s_f%d_%s.png" % (TAG, grp.replace(",", "-"), c_, f, v)); bpy.ops.render.render(write_still=True)
    me.data.polygons.foreach_set("material_index", orig2)
