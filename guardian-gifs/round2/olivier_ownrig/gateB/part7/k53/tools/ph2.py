"""panhead.py CLIPS.glb BALANCE.glb clip [f0 f1]: per frame, each pan (keyed chain end spring_pan_*_3, on the mount where the
game hangs the Balance) vs his head: 3D distance from the head centre, height over the head centre, and the screen
distance at the game camera (pitch 38) for facing yaws in YAWS (character yaw vs the camera: 0 = facing it); 'front' only
when the pan is nearer the camera than the head. Prints frames under thresholds and the per-clip minima."""
import sys, os, numpy as np
src = open(r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k45/wrap45.py").read()
exec(src.split("g = Glb(sys.argv[1])")[0].split('"""', 2)[2])
g = Glb(sys.argv[1]); bg = Glb(sys.argv[2]); an = sys.argv[3]
ti, T = clip_times(g, an); n = len(T); u = T / T[-1]
f0 = int(sys.argv[4]) if len(sys.argv) > 4 else 0; f1 = int(sys.argv[5]) if len(sys.argv) > 5 else n - 1
YAWS = [float(y) for y in os.environ.get("YAWS", "-90,-67.5,-45,-22.5,0,22.5,45,67.5,90").split(",")]
SCR = float(os.environ.get("SCR", 0.28)); bal = MM[0]
hp, hr = world(g, an, "head", T); slots = {s: world(g, an, "handslot." + s, T) for s in "lr"}
ban = "held_" + an; bT = T.copy()
pans = {k + j: world(bg, ban, "spring_pan_%s_%s" % (k, j), bT) for k in "ab" for j in "123"}
c38, s38 = np.cos(np.radians(38)), np.sin(np.radians(38))
worst = {}
for i in range(f0, f1 + 1):
    w_ = where(bal, an, u[i])
    if not w_: continue
    bone, m = w_; sp, sr = slots[bone[-1]]
    Rs = qmat(sr[i]); Rm = eul(m["rot"]) * m["scale"]
    H = hp[i] + qmat(hr[i]) @ np.array([0, 0.09, 0.02])   # head centre (head bone frame: up the skull, a little forward)
    row = []
    PP = {k: sp[i] + Rs @ (Rm @ pans[k][0][i] + np.array(m["pos"])) for k in pans}; PP["bar"] = (PP["a1"] + PP["b1"]) / 2; PP["ca"] = (PP["a1"] + PP["a3"]) / 2; PP["cb"] = (PP["b1"] + PP["b3"]) / 2
    for k in PP:
        p = PP[k]
        r = p - H; d3 = np.linalg.norm(r)
        sd = 9.0
        for y in YAWS:
            a = np.radians(y)
            v = np.array([-np.sin(a) * c38, -s38, -np.cos(a) * c38])   # view dir in the character frame (glTF: he faces +Z)
            if r @ v > 0 and not os.environ.get("NOSKIP"): continue   # pan behind the head for this view
            sd = min(sd, np.linalg.norm(r - (r @ v) * v))
        row.append((k, d3, r[1], sd))
        wk = worst.setdefault(k, [9, 9, -1])
        if sd < wk[1]: wk[1] = sd; wk[2] = i
        wk[0] = min(wk[0], d3)
    if any(sd < SCR for _, _, _, sd in row) or os.environ.get("ALL"):
        row.sort(key=lambda x: x[3]); row = row[:3]
        print("f%3d t=%.3f " % (i, T[i]) + " | ".join("%s d3 %.3f up %+.3f scr %.3f" % x for x in row))
print("MIN", an, " ".join("%s: d3 %.3f scr %.3f @f%d" % (k, *v) for k, v in worst.items()))
