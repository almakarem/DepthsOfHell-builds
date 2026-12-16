"""Blender side of x8_allframes.gd: every bone head at every 60 fps frame of every action in the X8 clips blend
(Godot skeleton space = (x, z, -y)), compared with the Godot probe's "game" (own_clips strip) and "full" poses.
blender -b --factory-startup -P x8_check.py -- <x8_clips.blend> <probe.json> <out.json>"""
import bpy
import json
import sys

A = sys.argv[sys.argv.index("--") + 1:]
bpy.ops.wm.open_mainfile(filepath=A[0])
G = json.load(open(A[1]))
sc = bpy.context.scene
print("XCHK fps", sc.render.fps, sc.render.fps_base)
rig = [o for o in bpy.data.objects if o.type == "ARMATURE"][0]
rig.animation_data_create()
for tr in rig.animation_data.nla_tracks:
    tr.mute = True
bones = G["bones"]
miss = [b for b in bones if b not in rig.pose.bones]
print("XCHK bones godot", len(bones), "missing in blender", miss)
fps = sc.render.fps / sc.render.fps_base
out = {}
for name, rec in sorted(G["clips"].items()):
    act = bpy.data.actions.get(name)
    if act is None:
        print("XCHK missing action", name)
        continue
    rig.animation_data.action = act
    if getattr(act, "slots", None) and len(act.slots):
        rig.animation_data.action_slot = act.slots[0]
    f0, f1 = act.frame_range
    blen = (f1 - f0) / fps
    res = {"len_godot": rec["length"], "len_blender": blen, "max_keys": rec["max_keys"], "stripped": rec["stripped"]}
    for kind in ("game", "full"):
        worst = (0.0, None, None)
        per_bone = {}
        for fi, row in enumerate(rec[kind]):
            f = f0 + fi * fps / 60.0
            sc.frame_set(int(f), subframe=f - int(f))
            for bi, bn in enumerate(bones):
                if bn in miss:
                    continue
                h = rig.pose.bones[bn].head
                b = (h.x, h.z, -h.y)
                g = row[3 * bi:3 * bi + 3]
                d = sum((b[i] - g[i]) ** 2 for i in range(3)) ** 0.5
                if d > per_bone.get(bn, (0, 0))[0]:
                    per_bone[bn] = (d, fi)
                if d > worst[0]:
                    worst = (d, bn, fi)
        top = sorted(per_bone.items(), key=lambda kv: -kv[1][0])[:6]
        res[kind] = {"worst_cm": round(100 * worst[0], 3), "bone": worst[1], "frame": worst[2],
                     "top": [[k, round(100 * v[0], 3), v[1]] for k, v in top]}
    out[name] = res
    print("XCHK %-8s len g %.4f b %.4f keys %d | game worst %.2f cm %s f%s | full worst %.2f cm %s f%s" % (
        name, rec["length"], blen, rec["max_keys"], res["game"]["worst_cm"], res["game"]["bone"], res["game"]["frame"],
        res["full"]["worst_cm"], res["full"]["bone"], res["full"]["frame"]))
json.dump(out, open(A[2], "w"), indent=1)
