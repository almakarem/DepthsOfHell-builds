# visor_gp.py -- <rig.glb> <clips.glb> <out.json> [clips] [step]   (armfix_gideon_hoh 2026-12-23, from visor.py)
# The visor gate with cameras that FOLLOW THE HIPS' FACING per frame (coordinator: base = atan2(fw.x, -fw.y), fw = the hips'
# rest-forward (-Y, Blender) turned by the hips' world rotation vs rest, flattened). Views, relative to that facing:
#   gp_face / gp_fl / gp_fr: the game pitch (38 deg down) at facing, -45 and +45; eye_front / eye_fl / eye_fr: eye level.
# Each: prop points nearer the camera than the helm centre vs the helm silhouette (as visor.py), and *_2d: every prop point at
# any depth. Also the fixed world "game" (az 45, 38 deg) and game2d as in visor.py. VFRAME lines with VDBG=1.
import sys, os, json, math
import numpy as np, bpy
from mathutils import Vector, Matrix
A = sys.argv[sys.argv.index("--") + 1:]
R = os.environ.get("R", os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../..")))
sys.path.insert(0, R + "/tools/character_fit"); import gmoves as GM
sys.path.insert(0, R + "/tools/character_fit/gideon_hoh_loco"); from setact import setact
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.fps = 60
bpy.ops.import_scene.gltf(filepath=A[0]); rig = next(o for o in bpy.data.objects if o.type == "ARMATURE")
for a in list(bpy.data.actions): bpy.data.actions.remove(a)
b4 = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=A[1])
for o in set(bpy.data.objects) - b4: bpy.data.objects.remove(o, do_unlink=True)
bodies = [o for o in bpy.data.objects if o.type == "MESH" and o.parent == rig]
mm = json.load(open(R + "/data/mob_models.json", encoding="utf-8"))["gideon_hoh"]["tripo"]["held"]
PROPS = {}
for h_ in mm:
    b4 = set(bpy.data.objects); GM.attach_held(rig, [h_])
    PROPS[os.path.basename(h_["glb"]).replace("gideon_hoh_", "").replace(".glb", "")] = [o for o in set(bpy.data.objects) - b4 if o.type == "MESH"]
HEADV = {}
for o in bodies:
    g = o.vertex_groups.get("head")
    if not g: continue
    HEADV[o.name] = np.array([v.index for v in o.data.vertices for ge in v.groups if ge.group == g.index and ge.weight >= 0.5])
def world_verts(o, idx=None, step=1):
    dg = bpy.context.evaluated_depsgraph_get(); ev = o.evaluated_get(dg); me = ev.to_mesh()
    X = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", X); ev.to_mesh_clear(); X = X.reshape(-1, 3)
    if idx is not None: X = X[idx]
    X = X[::step]; M = np.array(o.matrix_world); return X @ M[:3, :3].T + M[:3, 3]
def rd(z, x): return Matrix.Rotation(math.radians(z), 3, "Z") @ Matrix.Rotation(math.radians(x), 3, "X") @ Vector((0, -1, 0))
VIEWS = {"fl": Vector((-0.7, -0.7, 0)), "fr": Vector((0.7, -0.7, 0)), "game": rd(45, -38), "front": Vector((0, -1, 0)), "gamef": rd(0, -38)}
def hull(P):
    P = sorted(map(tuple, P))
    def half(pts):
        h = []
        for p in pts:
            while len(h) >= 2 and (h[-1][0] - h[-2][0]) * (p[1] - h[-2][1]) - (h[-1][1] - h[-2][1]) * (p[0] - h[-2][0]) <= 0: h.pop()
            h.append(p)
        return h
    lo, up = half(P), half(P[::-1]); return np.array(lo[:-1] + up[:-1])
def sdist(H, Q):
    """signed distance of points Q to convex polygon H (ccw): > 0 outside, < 0 inside"""
    E0 = H; E1 = np.roll(H, -1, 0); e = E1 - E0; L = np.linalg.norm(e, axis=1); n = np.stack([e[:, 1], -e[:, 0]], 1) / L[:, None]
    side = (Q[:, None, :] - E0[None]) @ np.zeros(2) if False else np.einsum("qkd,kd->qk", Q[:, None, :] - E0[None], n)
    inside = (side <= 0).all(1)
    t = np.clip(np.einsum("qkd,kd->qk", Q[:, None, :] - E0[None], e) / (L ** 2)[None], 0, 1)
    C = E0[None] + t[..., None] * e[None]; d = np.linalg.norm(Q[:, None, :] - C, axis=2).min(1)
    return np.where(inside, -side.max(1) * 0 - d, d)
only = A[3].split(",") if len(A) > 3 and A[3] else None
STEP = int(A[4]) if len(A) > 4 else 2
HIPS = rig.pose.bones["hips"]; HREST = rig.data.bones["hips"].matrix_local.to_3x3()
def facing_base():
    M = rig.matrix_world.to_3x3() @ HIPS.matrix.to_3x3() @ HREST.inverted(); fw = M @ Vector((0, -1, 0))
    return math.degrees(math.atan2(fw.x, -fw.y))
def views_at(base):
    return {"gp_face": rd(base, -38), "gp_fl": rd(base - 45, -38), "gp_fr": rd(base + 45, -38),
            "eye_front": rd(base, 0), "eye_fl": rd(base - 45, 0), "eye_fr": rd(base + 45, 0), "game": VIEWS["game"]}
BASES = {}
res = {}; gmin = 9
for act in bpy.data.actions:
    if only and act.name not in only and act.name.replace("gideon_hoh_", "") not in only: continue
    setact(rig, act); GM.HELD_CLIP[0] = act.name
    f0, f1 = int(act.frame_range[0]), int(act.frame_range[1]); W = {}
    for f in range(f0, f1 + 1, STEP):
        sc.frame_set(f); sc.frame_set(f)
        Hd = np.concatenate([world_verts(o, HEADV[o.name], 2) for o in bodies if o.name in HEADV]); c = Hd.mean(0)
        base = facing_base(); VIEWS = views_at(base); BASES.setdefault(act.name, []).append(round(base, 1))
        for pn, objs in PROPS.items():
            vis = [o for o in objs if o.matrix_world.to_scale().length > 0.2 and not o.hide_get()]
            if not vis: continue
            X = np.concatenate([world_verts(o, step=3) for o in vis])
            if np.ptp(X, 0).max() < 0.05: continue
            for v, d in VIEWS.items():
                d = np.array(d.normalized()); up = np.array([0, 0, 1.0]); r = np.cross(up, d); r /= np.linalg.norm(r); u = np.cross(d, r)
                P = lambda Y: np.stack([Y @ r, Y @ u], 1)
                Hh = hull(P(Hd)); Y = X[(X - c) @ d > 0]
                g = sdist(Hh, P(Y)).min() if len(Y) else 9.0
                w = W.setdefault((pn, v), [9, -1, 0])
                if g < w[0]: w[0] = g; w[1] = f - f0
                if g < 0: w[2] += 1
                if g < 0 and os.environ.get("VDBG"): print("VFRAME %s %s %s f%d %.3f" % (act.name, pn, v, f - f0, g))
                if pn != "halo":
                    # (stage 3 1c) the game camera in 2D: ANY prop point on the helm's screen silhouette, in front of it
                    # or behind it (a haft passing behind the helm still reads as through it on screen)
                    g2 = sdist(Hh, P(X)).min()
                    w2 = W.setdefault((pn, v + "2d"), [9, -1, 0])
                    if g2 < w2[0]: w2[0] = g2; w2[1] = f - f0
                    if g2 < 0: w2[2] += 1
                    if g2 < 0 and os.environ.get("VDBG"): print("VFRAME %s %s %s f%d %.3f" % (act.name, pn, v + "2d", f - f0, g2))
    for (pn, v), w in sorted(W.items()):
        gmin = min(gmin, w[0])
        if True: print("VISOR %s %s %s gap %.3f (f%d, %d crossing frames)" % (act.name, pn, v, w[0], w[1], w[2]))
    res[act.name] = {"%s/%s" % k: {"gap": round(w[0], 4), "at": w[1], "frames": w[2]} for k, w in W.items()}
for k, b in BASES.items(): print("FACING %s base deg min %.1f max %.1f" % (k, min(b), max(b)))
json.dump(res, open(A[2], "w"), indent=1); print("VISOR_MIN %.3f m (any held prop vs the helm silhouette from fl/fr/game/front, < 0 = crosses)" % gmin)
