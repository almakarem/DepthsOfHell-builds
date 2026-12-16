# fv_mockup.py -- floor-variant mock-up renders (proposal only; nothing here ships to the game)
# Renders the real shipped Tripo body glbs (origin/tripo-mobs) with their game "held" list, posed on a frame of
# their own Idle / Float clip, at the front and at the game camera (ortho, pitch -38, yaw 45), first as they are
# now, then with the proposed floor variant: an albedo-only repaint done as a node multiply / mix in the material
# (masks from the texture's own colour and the undeformed body height), plus at most one crudely blocked-in piece.
# Nothing emissive anywhere (AMSA: no self-lit characters). EEVEE under a neutral white key + grey ambient.
#   blender -b --factory-startup -P fv_mockup.py -- <repo root> <out dir> [variant,variant,...]
import sys, os, math, json
import bpy
from mathutils import Vector, Matrix

A = sys.argv[sys.argv.index("--") + 1:]
ROOT, OUT = A[0], A[1]
ONLY = A[2].split(",") if len(A) > 2 and A[2] else None
sys.path.insert(0, os.path.join(ROOT, "tools", "character_fit"))
import gmoves as GM  # noqa: E402

TILE_W, TILE_H = int(os.environ.get("TW", 300)), int(os.environ.get("TH", 420))
M = "assets/characters/mobs/"


# --- paint helpers (node graph on each body material: base colour = f(texture colour)) ---------------------------
def rgb(h):
    """'#rrggbb' (sRGB, as a painter picks it) -> the linear RGBA Blender's colour sockets take"""
    def lin(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return tuple(lin(int(h[i:i + 2], 16) / 255.0) for i in (1, 3, 5)) + (1.0,)


def base_link(mat):
    nt = mat.node_tree
    bsdf = next((n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"), None)
    if bsdf is None:
        return None, None, None
    inp = bsdf.inputs["Base Color"]
    src = inp.links[0].from_socket if inp.links else None
    return nt, bsdf, src


def mix(nt, a, b, fac, mode="MIX"):
    n = nt.nodes.new("ShaderNodeMix")
    n.data_type = "RGBA"
    n.blend_type = mode
    if isinstance(fac, (int, float)):
        n.inputs[0].default_value = fac
    else:
        nt.links.new(fac, n.inputs[0])
    for s, v in ((6, a), (7, b)):
        if isinstance(v, tuple):
            n.inputs[s].default_value = v
        else:
            nt.links.new(v, n.inputs[s])
    return n.outputs[2]


def hsv(nt, c):
    n = nt.nodes.new("ShaderNodeSeparateColor")
    n.mode = "HSV"
    nt.links.new(c, n.inputs[0])
    return n.outputs  # H, S, V


def ramp(nt, x, a, b, inv=False):
    """smoothstep of x from a to b (0..1), as a map range"""
    n = nt.nodes.new("ShaderNodeMapRange")
    n.interpolation_type = "SMOOTHSTEP"
    nt.links.new(x, n.inputs[0])
    n.inputs[1].default_value, n.inputs[2].default_value = a, b
    n.inputs[3].default_value, n.inputs[4].default_value = (1.0, 0.0) if inv else (0.0, 1.0)
    return n.outputs[0]


def math_(nt, op, a, b=None):
    n = nt.nodes.new("ShaderNodeMath")
    n.operation = op
    for i, v in enumerate((a, b)):
        if v is None:
            continue
        if isinstance(v, (int, float)):
            n.inputs[i].default_value = v
        else:
            nt.links.new(v, n.inputs[i])
    return n.outputs[0]


def height(nt):
    """the undeformed body's height share 0 (feet) .. 1 (top): Generated coordinates' Z"""
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sp = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sp.inputs[0])
    return sp.outputs  # X, Y, Z


def noise(nt, scale, detail=4.0):
    tc = nt.nodes.new("ShaderNodeTexCoord")
    n = nt.nodes.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value = scale
    n.inputs["Detail"].default_value = detail
    nt.links.new(tc.outputs["Generated"], n.inputs["Vector"])
    return n.outputs["Fac"]


def gray(nt, c):
    n = nt.nodes.new("ShaderNodeRGBToBW")
    nt.links.new(c, n.inputs[0])
    return n.outputs[0]


def gradient_map(nt, v, stops):
    """a value 0..1 through a colour ramp (stops: [(pos, '#rrggbb'), ...])"""
    n = nt.nodes.new("ShaderNodeValToRGB")
    el = n.color_ramp.elements
    while len(el) > 1:
        el.remove(el[-1])
    el[0].position, el[0].color = stops[0][0], rgb(stops[0][1])
    for p, c in stops[1:]:
        e = el.new(p)
        e.color = rgb(c)
    nt.links.new(v, n.inputs[0])
    return n.outputs[0]


def set_base(nt, bsdf, out):
    nt.links.new(out, bsdf.inputs["Base Color"])


def paint(objs, fn, name_has=None):
    """fn(nt, src) -> new colour socket, on every material of objs (name filter optional)"""
    done = set()
    for o in objs:
        for s in o.material_slots:
            m = s.material
            if m is None or m.name in done or (name_has and not any(k in m.name for k in name_has)):
                continue
            nt, bsdf, src = base_link(m)
            if bsdf is None:
                continue
            if src is None:
                c = nt.nodes.new("ShaderNodeRGB")
                c.outputs[0].default_value = bsdf.inputs["Base Color"].default_value[:]
                src = c.outputs[0]
            set_base(nt, bsdf, fn(nt, src))
            done.add(m.name)


def tint_keep_value(nt, src, color, sat=1.0, lift=1.0):
    """recolour: the texture's own light and shade (its value) times a new hue"""
    v = gray(nt, src)
    v = math_(nt, "MULTIPLY", v, 2.2 * lift)
    out = mix(nt, color, (1, 1, 1, 1), 0.0)
    return mix(nt, mix(nt, (0, 0, 0, 1), color, v), src, 1.0 - sat) if sat < 1 else mix(nt, (0, 0, 0, 1), color, v)


# --- pieces (crude block-ins, parented to a bone) -------------------------------------------------------------
def solid_mat(name, col, rough=0.7, metal=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = rgb(col)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    return m


def on_bone(o, rig, bone):
    """parent o (built in world space at the rest pose) to a pose bone, keeping where it is"""
    bpy.context.view_layer.update()
    mw = o.matrix_world.copy()
    o.parent = rig
    o.parent_type = "BONE"
    o.parent_bone = bone
    bpy.context.view_layer.update()
    o.matrix_world = mw


def head_of(rig, bone):
    return rig.matrix_world @ rig.pose.bones[bone].head


def tail_of(rig, bone):
    return rig.matrix_world @ rig.pose.bones[bone].tail


def torus(loc, major, minor, mat, rot=(0, 0, 0), scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_torus_add(location=loc, major_radius=major, minor_radius=minor, rotation=rot,
                                     major_segments=20, minor_segments=8)
    o = bpy.context.object
    o.scale = scale
    o.data.materials.append(mat)
    return o


def box(loc, size, mat, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot)
    o = bpy.context.object
    o.scale = (size[0] / 2, size[1] / 2, size[2] / 2)
    o.data.materials.append(mat)
    return o


def cyl(loc, r, depth, mat, rot=(0, 0, 0), verts=14):
    bpy.ops.mesh.primitive_cylinder_add(location=loc, radius=r, depth=depth, rotation=rot, vertices=verts)
    o = bpy.context.object
    o.data.materials.append(mat)
    return o


def chain(p0, p1, link_r, mat, n=None):
    """a row of alternating torus links from p0 to p1"""
    d = p1 - p0
    L = d.length
    n = n or max(2, int(L / (link_r * 2.6)))
    q = d.normalized().to_track_quat("Z", "Y")
    out = []
    for i in range(n):
        p = p0 + d * ((i + 0.5) / n)
        bpy.ops.mesh.primitive_torus_add(location=p, major_radius=link_r, minor_radius=link_r * 0.28,
                                         major_segments=10, minor_segments=5)
        o = bpy.context.object
        e = q.to_euler()
        o.rotation_euler = e
        o.rotation_mode = "QUATERNION"
        o.rotation_quaternion = q @ Matrix.Rotation(math.pi / 2 * (i % 2), 4, "Z").to_quaternion() @ Matrix.Rotation(math.pi / 2, 4, "Y").to_quaternion()
        o.scale = (1.0, 0.62, 1.0)
        o.data.materials.append(mat)
        out.append(o)
    return out


# --- the variants ------------------------------------------------------------------------------------------------
# each fn(body objs, all held objs, rig): repaints in the material (albedo only) and blocks in at most one piece.

def keep_value(nt, src, color, gain=1.6):
    """the texture's own light and shade (its value) times a new colour"""
    v = math_(nt, "MULTIPLY", hsv(nt, src)[2], gain)
    return mix(nt, (0, 0, 0, 1), color, math_(nt, "MINIMUM", v, 1.0))


def band_front(objs, z0, z1, xh=0.2):
    """the body's front (smallest y) between heights z0..z1 within |x| < xh, posed"""
    dg = bpy.context.evaluated_depsgraph_get()
    ys, yb = [], []
    for o in objs:
        ev = o.evaluated_get(dg)
        me = ev.to_mesh()
        for v in me.vertices:
            p = o.matrix_world @ v.co
            if z0 <= p.z <= z1 and abs(p.x) < xh:
                ys.append(p.y)
        ev.to_mesh_clear()
    return min(ys), max(ys)


def panel(name, x0, x1, ztop, zbot, y, mat, teeth=5, tooth=0.06, bow=0.0):
    """a flat cloth panel (a tabard half) from ztop down to a torn, toothed hem at zbot, in the plane y"""
    import bmesh
    bm = bmesh.new()
    cols = teeth * 2 + 1
    top = [bm.verts.new((x0 + (x1 - x0) * i / (cols - 1), y, ztop)) for i in range(cols)]
    bot = []
    for i in range(cols):
        x = x0 + (x1 - x0) * i / (cols - 1)
        z = zbot - (tooth if i % 2 else 0.0) - 0.02 * ((i * 7) % 3)
        bot.append(bm.verts.new((x, y + bow * (1 - (2 * i / (cols - 1) - 1) ** 2), z)))
    for i in range(cols - 1):
        bm.faces.new((top[i], top[i + 1], bot[i + 1], bot[i]))
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    o.data.materials.append(mat)
    sol = o.modifiers.new("t", "SOLIDIFY")
    sol.thickness = 0.012
    return o


def v_warrior_c2(objs, held, rig):
    # 2-1 The Condemned Cells (cells: flags_cold + dirt_wet, cold blue storm light). Bone washed to cold wet
    # slate, darker at the feet; the rusted kettle helm and pauldron repainted dark blued gaol iron.
    # Piece: a prisoner's iron collar with a short chain and a blank verdict plate.
    def bone(nt, src):
        z = height(nt)[2]
        c = keep_value(nt, src, rgb("#b9c3d1"), 1.15)
        wet = math_(nt, "MULTIPLY", ramp(nt, z, 0.28, 0.04), 0.6)
        return mix(nt, c, mix(nt, c, rgb("#384150"), 1.0, "MULTIPLY"), wet)
    paint(objs, bone)

    def iron(nt, src):
        return keep_value(nt, src, rgb("#7a889e"), 1.25)
    paint(held, iron, ["helm", "pauldron"])
    m = solid_mat("collar_iron", "#4e5662", 0.5, 0.4)
    h = head_of(rig, "head")
    h = h + Vector((0, -0.04, -0.13))
    c = torus(h, 0.13, 0.032, m, scale=(1.0, 1.0, 1.7))
    on_bone(c, rig, "chest")
    for o in chain(h + Vector((0, -0.15, -0.04)), h + Vector((0, -0.17, -0.13)), 0.02, m, 3):
        on_bone(o, rig, "chest")
    t = box(h + Vector((0, -0.18, -0.21)), (0.11, 0.016, 0.13), solid_mat("tag", "#3a4049", 0.6, 0.4))
    on_bone(t, rig, "chest")


def v_rogue_c2(objs, held, rig):
    # 2-2 The Archive of Oaths: the same C2 slate bone as the warrior (one shared jpg), hood and scarf ink-dyed
    def bone(nt, src):
        z = height(nt)[2]
        c = keep_value(nt, src, rgb("#b9c3d1"), 1.15)
        wet = math_(nt, "MULTIPLY", ramp(nt, z, 0.28, 0.04), 0.6)
        return mix(nt, c, mix(nt, c, rgb("#384150"), 1.0, "MULTIPLY"), wet)
    paint(objs, bone)
    paint(held, lambda nt, src: keep_value(nt, src, rgb("#4a5c9a"), 2.6), ["rag"])


def v_knight_c2(objs, held, rig):
    # 2-1 The Condemned Cells (the knight's one C2 floor): an oathbreaker held for sentence. Plate darkened to
    # storm-blued iron (skin and leather left alone: only low-saturation texels), the round shield's face the same.
    # Piece: the torn black tabard MAPPING always meant him to have, a pale struck-through bar down the front
    # (the broken oath), front and back panels.
    def plate(nt, src):
        h, s, v = hsv(nt, src)
        steel = keep_value(nt, src, rgb("#a3b0c8"), 1.0)
        m = ramp(nt, s, 0.20, 0.10)
        return mix(nt, src, steel, m)
    paint(objs, plate, ["mob_mb4"])
    paint(held, lambda nt, src: keep_value(nt, src, rgb("#7d8aa3"), 1.1), ["shield"])
    cloth = solid_mat("tabard_ink", "#1d2028", 0.9)
    bar = solid_mat("tabard_bar", "#8e8f8c", 0.9)
    zc = head_of(rig, "chest").z
    zh = head_of(rig, "hips").z
    yf, yb = band_front(objs, zh - 0.05, zc + 0.05, 0.12)
    f = panel("tab_f", -0.19, 0.19, zc + 0.12, zh - 0.42, yf - 0.03, cloth, 5, 0.07, -0.02)
    bk = panel("tab_b", -0.2, 0.2, zc + 0.12, zh - 0.40, yb + 0.03, cloth, 5, 0.07, 0.02)
    st = box(Vector((0, yf - 0.045, (zc + 0.12 + zh - 0.40) / 2)), (0.05, 0.006, zc + 0.12 - zh + 0.38), bar)
    for o in (f, bk, st):
        on_bone(o, rig, "spine")


def v_cultist_c2(objs, held, rig):
    # 2-2 The Archive of Oaths (shrine_sepia floors, archive shelves): the blood-red robe re-dyed oak-gall ink,
    # blue-black, its folds and soaked hem near black. Piece: a sealed oath scroll on a cord at his left hip.
    def robe(nt, src):
        h, s, v = hsv(nt, src)
        d = math_(nt, "SUBTRACT", 0.5, math_(nt, "ABSOLUTE", math_(nt, "SUBTRACT", h, 0.5)))  # hue distance from red
        m = math_(nt, "MULTIPLY", ramp(nt, d, 0.07, 0.035), ramp(nt, s, 0.32, 0.5))
        ink = keep_value(nt, src, rgb("#38466e"), 1.35)
        return mix(nt, src, ink, m)
    paint(objs, robe, ["mob_mb2", "sleeve"])
    parch = solid_mat("parchment", "#cdbb92", 0.85)
    wax = solid_mat("wax", "#7c1a1a", 0.5)
    cord = solid_mat("cord", "#4a3a28", 0.9)
    hp = head_of(rig, "hips")
    yf, _ = band_front(objs, hp.z - 0.05, hp.z + 0.05, 0.25)
    at = Vector((0.17, yf + 0.03, hp.z - 0.12))
    s = cyl(at, 0.032, 0.24, parch, rot=(0, 0, 0))
    w = cyl(at + Vector((0, -0.035, 0)), 0.024, 0.012, wax, rot=(math.pi / 2, 0, 0))
    cd = cyl(at + Vector((0, 0, 0.14)), 0.006, 0.09, cord)
    for o in (s, w, cd):
        on_bone(o, rig, "hips")


def v_tormentor_c3(objs, held, rig):
    # 3-1 The Sleet Fields (mire: mud_field + cracked_mud, rain always open, grey cold light): the gaoler come down
    # with the rain. Mud caked to the knees, leather and shirt greyed and grease-dark. Piece: the MB6 huntsman's
    # hood (already built, variant_props.py) repainted as a sodden oilcloth hood, up against the sleet.
    def mud(nt, src):
        z = height(nt)[2]
        n = noise(nt, 9.0)
        edge = math_(nt, "ADD", z, math_(nt, "MULTIPLY", math_(nt, "SUBTRACT", n, 0.5), 0.12))
        m = ramp(nt, edge, 0.33, 0.24)
        grim = mix(nt, src, mix(nt, src, rgb("#a7a596"), 1.0, "MULTIPLY"), 0.8)
        grim = mix(nt, grim, keep_value(nt, grim, rgb("#8d8a7c"), 1.2), 0.35)
        caked = mix(nt, rgb("#8c7856"), keep_value(nt, src, rgb("#9a8660"), 2.4), 0.35)
        caked = mix(nt, caked, rgb("#57452f"), math_(nt, "MULTIPLY", noise(nt, 30.0), 0.6))
        return mix(nt, grim, caked, math_(nt, "MULTIPLY", m, 0.92))
    paint(objs, mud, ["mob_mb6"])
    # the hood: lifted out of the huntsman's glb (same rig, same rest), its own faces only
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=os.path.join(ROOT, M + "mb6/mb6_hunt_tripo.glb"))
    new = set(bpy.data.objects) - before
    hood = None
    for o in new:
        if o.type == "MESH" and any(m and "hood" in m.name for m in o.data.materials):
            hood = o
    for o in new:
        if o is not hood and o.type != "MESH":
            pass
    if hood:
        import bmesh
        hi = [i for i, m in enumerate(hood.data.materials) if m and "hood" in m.name][0]
        bm = bmesh.new()
        bm.from_mesh(hood.data)
        bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.material_index != hi], context="FACES")
        bm.to_mesh(hood.data)
        hood.data.update()
        mw = hood.matrix_world.copy()
        hood.parent = rig
        hood.matrix_world = mw
        for md in hood.modifiers:
            if md.type == "ARMATURE":
                md.object = rig
        paint([hood], lambda nt, src: keep_value(nt, src, rgb("#8a8a70"), 2.6), ["hood"])
        print("HOOD", len(hood.data.polygons), [m.type for m in hood.modifiers], hood.dimensions[:])
    for o in new:
        if o is not hood:
            bpy.data.objects.remove(o, do_unlink=True)


def v_lost_c2(objs, held, rig):
    # 2-3 The Drowned Cloister (cloister: cracked_wet + puddles, the storm's water stayed): a soul drowned in the
    # lovers' storm. Cold blue-green skin, wet dark hair, the shroud soaking darker to deep water teal at the hem.
    def f(nt, src):
        z = height(nt)[2]
        skin = keep_value(nt, src, rgb("#a9c2c4"), 1.05)
        wet = keep_value(nt, src, rgb("#2f5560"), 1.1)
        m = ramp(nt, z, 0.62, 0.12)
        c = mix(nt, skin, wet, math_(nt, "MULTIPLY", m, 0.95))
        hair = ramp(nt, z, 0.90, 0.97)
        return mix(nt, c, keep_value(nt, src, rgb("#2b3a40"), 0.9), math_(nt, "MULTIPLY", hair, 0.8))
    paint(objs, f)


def v_lost_c3(objs, held, rig):
    # 3-1 The Sleet Fields (mud_field ground, olive/umber rain light): a soul pulled up out of the mire. Sallow
    # grey-olive skin; the shroud caked in umber mud from the hem to the waist, a ragged tide line.
    def f(nt, src):
        z = height(nt)[2]
        n = noise(nt, 7.0)
        edge = math_(nt, "ADD", z, math_(nt, "MULTIPLY", math_(nt, "SUBTRACT", n, 0.5), 0.16))
        skin = keep_value(nt, src, rgb("#b4ae92"), 1.0)
        caked = mix(nt, rgb("#6a553a"), keep_value(nt, src, rgb("#6e583c"), 1.05), 0.5)
        caked = mix(nt, caked, rgb("#3f3222"), math_(nt, "MULTIPLY", noise(nt, 26.0), 0.45))
        return mix(nt, skin, caked, math_(nt, "MULTIPLY", ramp(nt, edge, 0.50, 0.36), 0.95))
    paint(objs, f)


VARIANTS = [
    {"id": "warrior_c2", "label": "skel_warrior  C2 (2-1 Condemned Cells)", "mob": "skel_warrior",
     "body": M + "mb1/mb1_tripo.glb", "clips": M + "mb1/mb1_clips.glb", "pose": ("Idle", 0.3), "fn": v_warrior_c2},
    {"id": "rogue_c2", "label": "skel_rogue  C2 (2-2 Archive of Oaths)", "mob": "skel_rogue",
     "body": M + "mb1/mb1_tripo.glb", "clips": M + "mb1/mb1_clips.glb", "pose": ("Idle", 0.3), "fn": v_rogue_c2},
    {"id": "knight_c2", "label": "knight  C2 (2-1 Condemned Cells)", "mob": "knight",
     "body": M + "mb4/mb4_tripo.glb", "clips": M + "mb4/mb4_clips.glb", "pose": ("Idle", 0.3), "fn": v_knight_c2},
    {"id": "cultist_c2", "label": "cultist  C2 (2-2 Archive of Oaths)", "mob": "cultist",
     "body": M + "mb2/mb2_cultist.glb", "clips": M + "mb2/mb2_clips.glb", "pose": ("Idle", 0.3), "fn": v_cultist_c2},
    {"id": "tormentor_c3", "label": "tormentor  C3 (3-1 Sleet Fields)", "mob": "tormentor",
     "body": M + "mb6/mb6_torm_tripo.glb", "clips": M + "mb6/mb6_clips.glb", "pose": ("IdleT", 0.3), "fn": v_tormentor_c3},
    {"id": "lost_c2", "label": "lost_soul  C2 (2-3 Drowned Cloister)", "mob": "lost_soul",
     "body": M + "mb7/mb7_tripo.glb", "clips": M + "mb7/mb7_clips.glb", "pose": ("Float", 0.3), "fn": v_lost_c2},
    {"id": "lost_c3", "label": "lost_soul  C3 (3-1 Sleet Fields)", "mob": "lost_soul",
     "body": M + "mb7/mb7_tripo.glb", "clips": M + "mb7/mb7_clips.glb", "pose": ("Float", 0.3), "fn": v_lost_c3},
]


ALL_CURRENT = [
    ("skel_warrior", M + "mb1/mb1_tripo.glb", M + "mb1/mb1_clips.glb", "Idle"),
    ("skel_rogue", M + "mb1/mb1_tripo.glb", M + "mb1/mb1_clips.glb", "Idle"),
    ("knight", M + "mb4/mb4_tripo.glb", M + "mb4/mb4_clips.glb", "Idle"),
    ("soldier", M + "mb4/mb4_tripo.glb", M + "mb4/mb4_spear_clips.glb", "Idle"),
    ("cultist", M + "mb2/mb2_cultist.glb", M + "mb2/mb2_clips.glb", "Idle"),
    ("tormentor", M + "mb6/mb6_torm_tripo.glb", M + "mb6/mb6_clips.glb", "IdleT"),
    ("lost_soul", M + "mb7/mb7_tripo.glb", M + "mb7/mb7_clips.glb", "Float"),
    ("gloom", M + "mb7/mb7_gloom.glb", M + "mb7/mb7_clips.glb", "Float"),
    ("rain_wraith", M + "mb7/mb7_rain_wraith.glb", M + "mb7/mb7_clips.glb", "Float"),
]


# --- scene ---------------------------------------------------------------------------------------------------------
def fresh():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    for h in list(bpy.app.handlers.frame_change_post):
        bpy.app.handlers.frame_change_post.remove(h)
    sc = bpy.context.scene
    sc.render.fps = 60
    sc.render.engine = "BLENDER_EEVEE"
    sc.render.resolution_x, sc.render.resolution_y = TILE_W, TILE_H
    sc.view_settings.view_transform = "Standard"
    sc.render.film_transparent = False
    w = bpy.data.worlds.new("w")
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (0.30, 0.30, 0.31, 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = 1.0
    sc.world = w
    key = bpy.data.objects.new("key", bpy.data.lights.new("key", "SUN"))
    key.data.energy = 2.6
    key.rotation_euler = (math.radians(50), 0, math.radians(-30))
    sc.collection.objects.link(key)
    rim = bpy.data.objects.new("rim", bpy.data.lights.new("rim", "SUN"))
    rim.data.energy = 0.8
    rim.rotation_euler = (math.radians(60), 0, math.radians(160))
    sc.collection.objects.link(rim)
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    cam.data.type = "ORTHO"
    sc.collection.objects.link(cam)
    sc.camera = cam
    return sc, cam


def load(mob, body, clips, clip, share):
    sc, cam = fresh()
    bpy.ops.import_scene.gltf(filepath=os.path.join(ROOT, body))
    rig = next(o for o in bpy.data.objects if o.type == "ARMATURE")
    for o in list(bpy.data.objects):
        if o.type == "MESH" and o.parent is None:
            bpy.data.objects.remove(o, do_unlink=True)
    for ac in list(bpy.data.actions):
        bpy.data.actions.remove(ac)
    body_objs = [o for o in bpy.data.objects if o.type == "MESH"]
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=os.path.join(ROOT, clips))
    for o in set(bpy.data.objects) - before:
        bpy.data.objects.remove(o, do_unlink=True)
    acts = {a.name.split("|")[-1]: a for a in bpy.data.actions}
    held = GM.tripo_entry(mob).get("held", [])
    before = set(bpy.data.objects)
    GM.attach_held(rig, held)
    held_objs = [o for o in set(bpy.data.objects) - before if o.type == "MESH"]
    if clip in acts:
        ac = acts[clip]
        rig.animation_data_create()
        rig.animation_data.action = ac
        if len(getattr(ac, "slots", [])):
            rig.animation_data.action_slot = ac.slots[0]
        f0, f1 = ac.frame_range
        GM.HELD_CLIP[0] = clip
        f = int(round(f0 + share * (f1 - f0)))
    else:
        print("NOCLIP", clip, list(acts))
        f = 0
    sc.frame_set(f)
    sc.frame_set(f)
    return sc, cam, rig, body_objs, held_objs, f


def bounds():
    dg = bpy.context.evaluated_depsgraph_get()
    lo, hi = Vector((1e9,) * 3), Vector((-1e9,) * 3)
    for o in bpy.data.objects:
        if o.type != "MESH" or not o.visible_get():
            continue
        ev = o.evaluated_get(dg)
        me = ev.to_mesh()
        for v in me.vertices:
            p = o.matrix_world @ v.co
            lo = Vector(map(min, lo, p))
            hi = Vector(map(max, hi, p))
        ev.to_mesh_clear()
    return lo, hi


DIRS = {"front": Vector((0, -1, 0)),
        "game": Vector((math.cos(math.radians(38)) * 0.7071, -math.cos(math.radians(38)) * 0.7071, math.sin(math.radians(38))))}


def shoot(sc, cam, path, frame=None):
    lo, hi = frame or bounds()
    c = (lo + hi) / 2
    span = max(hi.z - lo.z, (hi.x - lo.x) * TILE_H / TILE_W, (hi.y - lo.y) * TILE_H / TILE_W) * 1.08
    outs = []
    for v, d in DIRS.items():
        cam.location = c + d.normalized() * 8
        cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
        cam.data.ortho_scale = span
        p = "%s_%s.png" % (path, v)
        sc.render.filepath = p
        bpy.ops.render.render(write_still=True)
        outs.append(p)
    return outs, (lo, hi)


os.makedirs(OUT, exist_ok=True)
if os.environ.get("CURRENT_ONLY"):
    for mob, body, clips, clip in ALL_CURRENT:
        if ONLY and mob not in ONLY:
            continue
        sc, cam, rig, bo, ho, f = load(mob, body, clips, clip, 0.3)
        print("HELD", mob, [m.name for o in ho for m in o.data.materials], [m.name for o in bo for m in o.data.materials])
        shoot(sc, cam, os.path.join(OUT, "cur_" + mob))
else:
    for V in VARIANTS:
        if ONLY and V["id"] not in ONLY:
            continue
        sc, cam, rig, bo, ho, f = load(V["mob"], V["body"], V["clips"], *V["pose"])
        _, fr = shoot(sc, cam, os.path.join(OUT, V["id"] + "_cur"))
        V["fn"](bo, ho, rig)
        sc.frame_set(f)
        if os.environ.get("DEBUG_CLOSE"):
            bpy.context.view_layer.update()
            for o in bpy.data.objects:
                if o.type == "MESH" and o.parent_type == "BONE":
                    print("PIECE", o.name, o.parent_bone, tuple(round(x, 3) for x in o.matrix_world.translation), tuple(round(x, 3) for x in o.matrix_world.to_scale()), o.visible_get())
            print("HEAD", head_of(rig, "head"), "CHEST", head_of(rig, "chest"))
            if os.environ.get("HIDE_BODY"):
                for o in bo:
                    o.hide_render = True
                    o.hide_set(True)
                for o in bpy.data.objects:
                    if o.type == "MESH" and o.parent_type == "BONE":
                        dg = bpy.context.evaluated_depsgraph_get()
                        ev = o.evaluated_get(dg)
                        print("EVAL", o.name, len(ev.data.vertices), [tuple(round(c, 2) for c in (o.matrix_world @ Vector(b))) for b in o.bound_box][:2], o.hide_render, [c.name for c in o.users_collection])
        shoot(sc, cam, os.path.join(OUT, V["id"] + "_var"), fr)
        if os.environ.get("DEBUG_CLOSE"):
            lo, hi = fr
            shoot(sc, cam, os.path.join(OUT, V["id"] + "_close"), (Vector((lo.x, lo.y, hi.z - (hi.z - lo.z) * 0.45)), hi))
        print("DONE", V["id"])
