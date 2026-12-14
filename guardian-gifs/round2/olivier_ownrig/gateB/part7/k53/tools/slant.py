import sys, numpy as np
src = open(r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k45/wrap45.py").read()
exec(src.split("g = Glb(sys.argv[1])")[0].split('"""', 2)[2])
g = Glb(sys.argv[1]); an = "olivier_ledger"; ti, T = clip_times(g, an); u = T / T[-1]; out = []
sl = {s: world(g, an, "handslot." + s, T) for s in "lr"}
for i in range(118, 157, 3):
    bone, m = where(MM[0], an, u[i]); sp, sr = sl[bone[-1]]; ax = qmat(sr[i]) @ eul(m["rot"]) @ np.array([0, 1.0, 0])
    out.append("f%d %+.0f" % (i, np.degrees(np.arcsin(ax[1]))))
print(" ".join(out))
