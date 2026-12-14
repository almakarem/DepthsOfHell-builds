"""poled.py CLIPS.glb clip f0 f1: per frame, the Balance pole (mount from mob_models, handslot of its bone) vs each palm
(hand bone + IDEAL_W): distance palm -> pole surface (segment, radius) in cm, and the min of both hands."""
import sys, numpy as np
src = open(r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k45/wrap45.py").read()
exec(src.split("g = Glb(sys.argv[1])")[0].split('"""', 2)[2])
g = Glb(sys.argv[1]); an = sys.argv[2]
ti, T = clip_times(g, an); n = len(T); u = T / T[-1]
f0 = int(sys.argv[3]); f1 = min(int(sys.argv[4]), n - 1)
slots = {s: world(g, an, "handslot." + s, T) for s in "lr"}; hands = {s: world(g, an, "hand." + s, T) for s in "lr"}
a0, a1, rad = POLE; worst = 0
for i in range(f0, f1 + 1):
    w_ = where(MM[0], an, u[i])
    if not w_: print("f%d t=%.3f no mount" % (i, T[i])); continue
    bone, m = w_; sp, sr = slots[bone[-1]]; R = qmat(sr[i]); Rm = eul(m["rot"]) * m["scale"]
    A = sp[i] + R @ (Rm @ a0 + np.array(m["pos"])); Bp = sp[i] + R @ (Rm @ a1 + np.array(m["pos"]))
    d = {}
    for s in "lr":
        H = hands[s][0][i] + qmat(hands[s][1][i]) @ IDEAL_W; ab = Bp - A
        t = np.clip((H - A) @ ab / (ab @ ab), 0, 1); d[s] = np.linalg.norm(H - (A + t * ab)) - rad * m["scale"]
    mn = min(d.values()); worst = max(worst, mn)
    print("f%3d t=%.3f mount %s  l %.1f cm  r %.1f cm  min %.1f%s" % (i, T[i], bone, 100 * d["l"], 100 * d["r"], 100 * mn, "  <-- >4" if mn > 0.04 else ""))
print("WORST min-hand %.1f cm" % (100 * worst))
