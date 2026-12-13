"""meas49.py GLB CLIP side f0 f1 [step]: pole axis in the hand frame (closest point to palm centre), and the Balance's carrier"""
import sys, os
import numpy as np
src = open(r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k45/wrap45.py").read()
exec(src.split("g = Glb(sys.argv[1])")[0].split('"""', 2)[2])
g = Glb(sys.argv[1]); an = sys.argv[2]; s = sys.argv[3]; f0, f1 = int(sys.argv[4]), int(sys.argv[5]); st = int(sys.argv[6]) if len(sys.argv) > 6 else 1
ti, T = clip_times(g, an); u = T / T[-1]; bal = MM[0]
slots = {k: world(g, an, "handslot." + k, T) for k in "lr"}; hp, hr = world(g, an, "hand." + s, T)
PC = np.array([0.0, 0.035, -0.02]); ID = np.array([0.0, 0.06, -0.047])
for i in range(f0, min(f1 + 1, len(T)), st):
    w_ = where(bal, an, u[i])
    if not w_: print(i, "no balance"); continue
    bone, m = w_; sp, sr = slots[bone[-1]]; Rs = qmat(sr[i]); o = sp[i] + Rs @ np.array(m["pos"]); ax = Rs @ eul(m["rot"]) @ np.array([0, 1.0, 0])
    Rh = qmat(hr[i]); oh = Rh.T @ (o - hp[i]); axh = Rh.T @ ax
    out = []
    for nm, P in (("pc", PC), ("id", ID)):
        k = (P - oh) @ axh; c = oh + k * axh; out.append("%s d=%.1fcm k=%.2f cl=(%.3f,%.3f,%.3f)" % (nm, 100 * np.linalg.norm(P - c), k, *c))
    print("f%d t=%.3f %s ax=(%.2f,%.2f,%.2f) | %s" % (i, T[i], bone, *axh, " | ".join(out)))
