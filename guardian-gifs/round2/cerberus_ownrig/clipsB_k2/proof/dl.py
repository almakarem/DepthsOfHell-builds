# dl.py <raw.glb.json>: death per-frame lowest leg/trunk points (game cm)
import json, sys
c = json.load(open(sys.argv[1]))["clips"]["cerberus_death"]["low_frames_cm_game"]
n = len(c["hips"])
for b, v in c.items():
    if min(v) < -0.5:
        bad = [i for i, z in enumerate(v) if z < -0.5]
        print("%-12s min %6.1f at f%d  under on %d frames (f%d-f%d)  end %.1f" % (b, min(v), v.index(min(v)), len(bad), bad[0], bad[-1], v[-1]))
print("END", {b: v[-1] for b, v in c.items() if b[:2] not in ("ne",)})
