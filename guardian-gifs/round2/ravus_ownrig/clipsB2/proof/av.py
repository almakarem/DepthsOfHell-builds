# av.py -- <rig.glb> <clips.glb> : every frame of every clip: arm bones' turn per frame (spikes
# > 3x the clip median and > 6 deg), sabre tip speed spikes, loop seam, and the arm caps (HD.measure)
import sys, os, json, math
import bpy
from mathutils import Vector
A = sys.argv[sys.argv.index("--") + 1:]
GLB, CLIPS = A[:2]
R = "C:/Users/TheAMSA/Documents/Projects/DoH_rigs_rv"
sys.path.insert(0, R + "/tools/character_fit")
import helpers_drive as HD, gmoves as GM
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.scene.render.fps = 60
bpy.ops.import_scene.gltf(filepath=GLB)
rig = next(o for o in bpy.data.objects if o.type == "ARMATURE")
b4 = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=CLIPS)
for o in set(bpy.data.objects) - b4: bpy.data.objects.remove(o, do_unlink=True)
caps = json.loads(rig.data.get("caps", "{}")) if rig.data.get("caps") else {}
sc = bpy.context.scene; pb = rig.pose.bones
BON = ["upperarm.r", "lowerarm.r", "hand.r", "handslot.r", "upperarm.l", "lowerarm.l", "hand.l"]
tot = 0
for act in sorted((a for a in bpy.data.actions if a.name.startswith("ravus_")), key=lambda a: a.name):
    rig.animation_data_create(); rig.animation_data.action = act
    if hasattr(act, "slots") and len(act.slots): rig.animation_data.action_slot = act.slots[0]
    f0, f1 = (int(round(x)) for x in act.frame_range)
    Q, mx = [], {}
    for f in range(f0, f1 + 1):
        sc.frame_set(f); bpy.context.view_layer.update()
        Q.append({b: (rig.matrix_world @ pb[b].matrix).to_quaternion() for b in BON})
        for k, v in HD.measure(pb).items():
            if k.endswith(".r") or k.endswith(".l"):
                mx[k] = max(mx.get(k, -1e9), v)
    flags = []
    for b in BON:
        d = [math.degrees(Q[i][b].rotation_difference(Q[i + 1][b]).angle) for i in range(len(Q) - 1)]
        d = [min(x, 360 - x) for x in d]
        med = sorted(d)[len(d) // 2] if d else 0
        acc = [abs(d[i + 1] - d[i]) for i in range(len(d) - 1)]
        for i, x in enumerate(acc):
            if x > max(6.0, 3 * max(med, 0.5)):
                flags.append("%s f%d jerk %.1f deg/f (median %.1f)" % (b, i + 1, x, med))
    loop = act.name in ("ravus_idle", "ravus_walk", "ravus_run", "ravus_dash")
    seam = max(math.degrees(Q[0][b].rotation_difference(Q[-1][b]).angle) for b in BON) if loop else 0.0
    tot += len(flags)
    print("AV %-14s frames %3d  jerk flags %d  loop seam %.1f deg  max elbow r %.0f l %.0f wrist r %.0f roll r %.0f raise r %.0f" % (
        act.name, len(Q), len(flags), seam, mx.get("elbow.r", 0), mx.get("elbow.l", 0), mx.get("wrist.r", 0), mx.get("forearm_roll.r", 0), mx.get("shoulder_raise.r", 0)))
    for fl in flags[:8]: print("   ", fl)
print("AV_TOTAL jerk flags", tot)
