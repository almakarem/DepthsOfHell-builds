"""seatq.py CLIPS.glb FREF f0 f1: the Balance held RIGID in the left fist (its stow pose relative to hand.l frozen at FREF):
per frame the right palm's distance to that pole, and the hands' palm-palm distance."""
import sys, numpy as np
src = open(r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k45/wrap45.py").read()
exec(src.split("g = Glb(sys.argv[1])")[0].split('"""', 2)[2])
tk = open(r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k52/tuck52.py").read()
exec("def M4(p, q)" + tk.split("def M4(p, q)")[1].split("Mh = mount(book, SC)")[0])
g = Glb(sys.argv[1]); an = "olivier_ledger"; ti, T = clip_times(g, an); FR = int(sys.argv[2])
bal = MM[0]; Ml = mount(bal["stow"], bal["stow"]["scale"]); Mr = mount(bal, bal["scale"])
Lp, Lq = world(g, an, "handslot.l", T); H = {s: world(g, an, "hand." + s, T) for s in "lr"}
off = np.linalg.inv(M4(*[x[FR] for x in H["l"]])) @ M4(Lp[FR], Lq[FR])
a0, a1, rad = POLE
def pd(Bw, s, i):
    A = Bw @ np.r_[a0, 1]; Bp = Bw @ np.r_[a1, 1]; A, Bp = A[:3], Bp[:3]
    Hh = H[s][0][i] + qmat(H[s][1][i]) @ IDEAL_W; ab = Bp - A; t = np.clip((Hh - A) @ ab / (ab @ ab), 0, 1)
    return np.linalg.norm(Hh - (A + t * ab)) - rad * bal["stow"]["scale"]
for i in range(int(sys.argv[3]), int(sys.argv[4]) + 1):
    Bw = M4(*[x[i] for x in H["l"]]) @ off @ Ml
    print("f%d l %.1f r %.1f cm" % (i, 100 * pd(Bw, "l", i), 100 * pd(Bw, "r", i)))
