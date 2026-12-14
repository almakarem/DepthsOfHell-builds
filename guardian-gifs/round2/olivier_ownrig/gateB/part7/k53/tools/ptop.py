import sys, numpy as np
src = open(r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k45/wrap45.py").read()
exec(src.split("g = Glb(sys.argv[1])")[0].split('"""', 2)[2])
g = Glb(sys.argv[1]); an = "olivier_ledger"; ti, T = clip_times(g, an); u = T / T[-1]
sl = {s: world(g, an, "handslot." + s, T) for s in "lr"}; pv = None; st = []; foot = []
for i in range(110, len(T)):
    bone, m = where(MM[0], an, u[i]); sp, sr = sl[bone[-1]]; R = qmat(sr[i]); Rm = eul(m["rot"]) * m["scale"]
    top = sp[i] + R @ (Rm @ np.array([0, 0.4, 0]) + np.array(m["pos"])); ft = sp[i] + R @ (Rm @ np.array([0, -1.3, 0]) + np.array(m["pos"]))
    foot.append((ft[1], i))
    if pv is not None: st.append((max(np.linalg.norm(top - pv[0]), np.linalg.norm(ft - pv[1])), i))
    pv = (top, ft)
st.sort(reverse=True); print("max top/foot step", [("%.3f" % a, b) for a, b in st[:4]], "min foot y %.3f @f%d" % min(foot))
