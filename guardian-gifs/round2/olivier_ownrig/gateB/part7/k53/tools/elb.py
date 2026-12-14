import sys, numpy as np
src = open(r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k45/wrap45.py").read()
exec(src.split("g = Glb(sys.argv[1])")[0].split('"""', 2)[2])
g = Glb(sys.argv[1]); an = "olivier_judgement"; ti, T = clip_times(g, an)
U = world(g, an, "upperarm.r", T)[0]; Fh = world(g, an, "lowerarm.r", T)[0]; H = world(g, an, "hand.r", T)[0]; Hd = world(g, an, "head", T)[0]; S = world(g, an, "upperarm.l", T)[0]
b = [np.degrees(np.arccos(np.clip(((Fh[i]-U[i])/np.linalg.norm(Fh[i]-U[i])) @ ((H[i]-Fh[i])/np.linalg.norm(H[i]-Fh[i])), -1, 1))) for i in range(len(T))]
fr = range(36, 140); print("elbow bend f36-140: %.1f-%.1f deg" % (min(b[i] for i in fr), max(b[i] for i in fr)))
for i in (30, 60, 100, 130): print("f%d hand %s shoulder %s head %s" % (i, np.round(H[i], 2), np.round(U[i], 2), np.round(Hd[i], 2)))
P = np.array([H[i] for i in fr]); print("fist sway range cm", np.round(100 * (P.max(0) - P.min(0)), 1))
