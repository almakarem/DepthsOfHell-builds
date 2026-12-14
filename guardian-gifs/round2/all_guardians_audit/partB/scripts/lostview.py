# Lost-above-wrist raw faces (yellow) over the shipped mesh (grey), rest pose: with the shipped
# mesh shown, and X-ray (shipped hidden, raw kept faces faint blue).
import bpy, sys, json, math, numpy as np
from mathutils import Vector
a = sys.argv[sys.argv.index("--") + 1:]; W = a[0]; jobs = [x.split(":") for x in a[1:]]

for g, S in jobs:
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
    d = np.load(f"{W}/out/{g}/mesh.npz"); J = json.load(open(f"{W}/out/{g}/audit.json")); k = J["cur"]["height"] / 2.35
    V0, T0, V1, T1, z0, m15 = d["V0"], d["T0"], d["V1"], d["T1"], d["zone0"], d["miss15"]
    b = J["arms"][S]["bones"]; E = np.array(b["elbow"]); Wr = np.array(b["wrist"]); af = (Wr - E) / np.linalg.norm(Wr - E)
    C0 = V0[T0].mean(1); tw = (C0 - Wr) @ af
    lost = np.isin(z0, [S + "_forearm", S + "_elbow", S + "_upperarm"]) & m15 & (tw < -0.02 * k)
    keptarm = np.isin(z0, [S + "_forearm", S + "_elbow", S + "_upperarm", S + "_hand"]) & ~m15
    def mk(n, V, T, col, alpha=1.0):
        me = bpy.data.meshes.new(n); me.from_pydata([tuple(p) for p in V], [], [tuple(t) for t in T]); me.update()
        m = bpy.data.materials.new(n); m.use_nodes = True; bs = m.node_tree.nodes["Principled BSDF"]; bs.inputs["Base Color"].default_value = col
        if alpha < 1: bs.inputs["Alpha"].default_value = alpha; m.surface_render_method = "BLENDED"
        me.materials.append(m); o = bpy.data.objects.new(n, me); sc.collection.objects.link(o); return o
    ob1 = mk("ship", V1, T1, (0.6, 0.6, 0.65, 1))
    ol = mk("lost", V0, T0[lost], (1, 0.85, 0, 1))
    ok = mk("keptraw", V0, T0[keptarm], (0.3, 0.5, 1.0, 1), 0.15)
    sc.render.engine = "BLENDER_EEVEE"; sc.view_settings.view_transform = "Standard"; sc.render.resolution_x = sc.render.resolution_y = 520
    w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.25, 0.22, 0.25, 1)
    sun = bpy.data.objects.new("s", bpy.data.lights.new("s", "SUN")); sun.data.energy = 3; sc.collection.objects.link(sun); sun.rotation_euler = (0.8, 0, -0.5)
    cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = "ORTHO"; cam.data.ortho_scale = 0.7 * k
    c = Vector(((E + Wr) / 2).tolist()); sg = -1 if S == "R" else 1
    tiles = []
    for xr in (False, True):
        ob1.hide_render = xr; ok.hide_render = not xr
        for az in (0, 180, sg * 90, -sg * 90):
            d_ = Vector((math.sin(math.radians(az)), -math.cos(math.radians(az)), 0.15)).normalized()
            cam.location = c + d_ * 5; cam.rotation_euler = (-d_).to_track_quat("-Z", "Y").to_euler()
            p = f"{W}/out/{g}/lost_{S}_{int(xr)}_{az}.png"; sc.render.filepath = p; bpy.ops.render.render(write_still=True); tiles.append(p)



