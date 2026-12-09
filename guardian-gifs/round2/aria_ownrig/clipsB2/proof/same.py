# same.py -- <a.glb> <b.glb>: per clip, max difference of every keyed channel (all keys) between two clip files
import bpy, sys
import numpy as np
A = sys.argv[sys.argv.index("--") + 1:]
def load(p):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=p)
    out = {}
    for act in bpy.data.actions:
        nm = act.name.split("|")[-1]
        fcs = list(act.fcurves) if hasattr(act, "fcurves") and len(act.fcurves) else [fc for l in act.layers for s in l.strips for cb in s.channelbags for fc in cb.fcurves]
        d = {}
        for fc in fcs:
            k = np.empty(len(fc.keyframe_points) * 2); fc.keyframe_points.foreach_get("co", k)
            d[(fc.data_path, fc.array_index)] = k
        out[nm] = d
    return out
a, b = load(A[0]), load(A[1])
for nm in sorted(set(a) | set(b)):
    if nm not in a or nm not in b: print("SAME %-18s MISSING in %s" % (nm, "a" if nm not in a else "b")); continue
    ka, kb = a[nm], b[nm]
    if set(ka) != set(kb): print("SAME %-18s channel sets differ" % nm); continue
    diff = 0.0; nk = 0
    for c in ka:
        if ka[c].shape != kb[c].shape: diff = float("inf"); break
        diff = max(diff, float(np.abs(ka[c] - kb[c]).max()) if ka[c].size else 0.0); nk += ka[c].size // 2
    print("SAME %-18s channels %4d keys %6d max diff %.3g %s" % (nm, len(ka), nk, diff, "IDENTICAL" if diff == 0 else "CHANGED"))
