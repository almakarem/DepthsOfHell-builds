"""meas47.py CLIPS.glb: k47 HIGH numbers (slam hook-ledger pose ends, judgement elbow + sway, tithe book vs chest)"""
import sys, json, numpy as np
src = open(r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k45/wrap45.py").read()
exec(src.split("g = Glb(sys.argv[1])")[0].split('"""', 2)[2])
g = Glb(sys.argv[1])
def qm(q): return qmat(q)
def M4(p, q): m = np.eye(4); m[:3, :3] = qm(q); m[:3, 3] = p; return m
def mount(h): m = np.eye(4); m[:3, :3] = eul(h["rot"]) * h["scale"]; m[:3, 3] = h["pos"]; return m
def rot2eul_yxz(R):  # Godot rotation_degrees (Basis = Ry Rx Rz)
    x = np.arcsin(-np.clip(R[1, 2], -1, 1)); y = np.arctan2(R[0, 2], R[2, 2]); z = np.arctan2(R[1, 0], R[1, 1]); return np.degrees([x, y, z])
book = MM[1]; c_loc = (BOOK[0] + BOOK[1]) / 2
def W(an, b, T): p, q = world(g, an, b, T); return [M4(p[i], q[i]) for i in range(len(T))]
if "olivier_slam" in g.anims:
    ti, T = clip_times(g, "olivier_slam"); n = len(T)
    fr = [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else [6, 112]
    S = W("olivier_slam", "handslot.l", T); H = W("olivier_slam", "hips", T); C = W("olivier_slam", "chest", T)
    loc = [np.linalg.inv(H[f]) @ S[f] @ mount(book) for f in fr]
    for f, L in zip(fr, loc):
        sc = np.linalg.norm(L[:3, 0]); R = L[:3, :3] / sc; cw = (H[f] @ L @ np.r_[c_loc, 1])[:3]
        cl = (np.linalg.inv(C[f]) @ np.r_[cw, 1])[:3]
        print("slam f%d n %s book in hips: pos %s rot %s scale %.4f | centre world %s, in chest frame %s" % (f, np.round((H[f][:3,:3] @ R @ np.array([0,0,1.0])), 2).tolist(), np.round(L[:3, 3], 4).tolist(), np.round(rot2eul_yxz(R), 2).tolist(), sc, np.round(cw, 3).tolist(), np.round(cl, 3).tolist()))
    d = np.linalg.norm(loc[0][:3, 3] - loc[1][:3, 3]); R0 = loc[0][:3, :3]; R1 = loc[1][:3, :3]
    ang = np.degrees(np.arccos(np.clip((np.trace(R0.T @ R1) / np.linalg.norm(R0[:, 0]) ** 2 - 1) / 2, -1, 1)))
    print("slam hook-ledger pose: take-back vs hang: %.1f cm, %.1f deg" % (100 * d, ang))
if "olivier_judgement" in g.anims:
    ti, T = clip_times(g, "olivier_judgement"); n = len(T); sel = (T >= 0.5) & (T <= 2.4)
    U, _ = world(g, "olivier_judgement", "upperarm.r", T); L_, _ = world(g, "olivier_judgement", "lowerarm.r", T); Hd, _ = world(g, "olivier_judgement", "hand.r", T)
    a = L_ - U; b = Hd - L_; ang = np.degrees(np.arccos(np.clip((a * b).sum(1) / np.linalg.norm(a, axis=1) / np.linalg.norm(b, axis=1), -1, 1)))
    hs = Hd[sel]; print("judgement 0.5-2.4 s: elbow bend min %.1f max %.1f mean %.1f deg; fist sway range %s cm" % (ang[sel].min(), ang[sel].max(), ang[sel].mean(), np.round(100 * (hs.max(0) - hs.min(0)), 1).tolist()))
    Ch, Cq = world(g, "olivier_judgement", "chest", T); print("  chest sway range %s cm" % np.round(100 * (Ch[sel].max(0) - Ch[sel].min(0)), 1).tolist())
if "olivier_tithe" in g.anims:
    ti, T = clip_times(g, "olivier_tithe"); u = T / T[-1]; ob = MM[2]
    S = W("olivier_tithe", "handslot.l", T); C = W("olivier_tithe", "chest", T); Hh, _ = world(g, "olivier_tithe", "head", T)
    for f in range(0, len(T), 6):
        if not (0.1 <= u[f] <= 0.62): continue
        cw = (S[f] @ mount(ob) @ np.r_[0, 0, 0, 1])[:3]; cl = (np.linalg.inv(C[f]) @ np.r_[cw, 1])[:3]
        print("tithe f%d u %.2f open-book origin: z %.2f m (head %.2f), in chest frame %s" % (f, u[f], cw[1], Hh[f][1], np.round(cl, 3).tolist()))
