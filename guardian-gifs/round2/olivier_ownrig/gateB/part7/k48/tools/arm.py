import sys, numpy as np
src = open(r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k45/wrap45.py").read()
exec(src.split("g = Glb(sys.argv[1])")[0].split('"""', 2)[2])
g = Glb(sys.argv[1])
for an in ("olivier_slam", "olivier_interest"):
    ti, T = clip_times(g, an); n = len(T)
    U, _ = world(g, an, "upperarm.l", T); L, _ = world(g, an, "lowerarm.l", T); C, Cq = world(g, an, "chest", T); H, _ = world(g, an, "hand.l", T)
    for f in range(0, n, 8):
        R = qmat(Cq[f]); d = R.T @ (L[f] - U[f]); d /= np.linalg.norm(d)
        print(an, f, "%.2fs" % T[f], "uarm dir in chest", np.round(d, 2), "abd from chest-down %.0f" % np.degrees(np.arccos(np.clip(-d[1], -1, 1))), "hand in chest", np.round(R.T @ (H[f] - C[f]), 2))
