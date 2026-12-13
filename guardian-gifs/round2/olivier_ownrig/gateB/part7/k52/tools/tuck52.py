"""tuck52.py (= tuck50 + CHEST start, k52)
tuck50.py IN.glb OUT.glb [report] -- (k50: = tuck48, plus CARRY clips: from b0 the book is carried RIGIDLY
with the hand that reached down to it (gen ci_take), easing into its hand mount by b1; coordinator: Interest teleport)
tuck48: k48 HIGH 1 (slam book pop): the closed ledger stays on handslot.l through
Slam and Interest (no HeldStow swap, no hip mount). Per frame the slot is keyed so the book's world pose goes from
the cradle (the hand mount, = idle) to a tuck against his left flank socketed to the CHEST (TUCK: chest-frame pose
of the book's mount) over frames a0..a1 (smoothstep, the book's centre lerped, rotation slerped), stays tucked, and
goes back to the hand over b0..b1. Writes handslot.l translation + rotation tracks of those clips only."""
import os, sys, json
import numpy as np
src = open(r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k45/wrap45.py").read()
exec(src.split("g = Glb(sys.argv[1])")[0].split('"""', 2)[2])
TUCK = json.loads(os.environ.get("TUCK", '{"pos": [0.34, -0.36, 0.0], "rot": [0, 100, 0]}'))
WIN = json.loads(os.environ.get("TWIN", '{"olivier_slam": [2, 14, 105, 117], "olivier_interest": [2, 14, 134, 143]}'))
CARRY = set(os.environ.get("TCARRY", "olivier_interest").split(","))
# (k52) CHEST clips: over the transfer (f<=a1) the book starts from its f0 hand-mount pose carried by the CHEST, not by the
# moving hand (the hand turning to the pole swung the book up to 7.2 cm off his skull at slam f3)
CHEST = set(os.environ.get("TCHEST", "olivier_slam").split(","))
g = Glb(sys.argv[1]); rep = open(sys.argv[3], "w") if len(sys.argv) > 3 else sys.stdout
book = MM[1]; SC = book["scale"]; c_loc = (np.array(BOOK[0]) + np.array(BOOK[1])) / 2
def M4(p, q): m = np.eye(4); m[:3, :3] = qmat(q); m[:3, 3] = p; return m
def mount(h, sc): m = np.eye(4); m[:3, :3] = eul(h["rot"]) * sc; m[:3, 3] = h["pos"]; return m
def m2q(R):
    t = np.trace(R)
    if t > 0:
        s = np.sqrt(t + 1) * 2; w = s / 4; x = (R[2, 1] - R[1, 2]) / s; y = (R[0, 2] - R[2, 0]) / s; z = (R[1, 0] - R[0, 1]) / s
    else:
        i = int(np.argmax(np.diag(R)))
        if i == 0:
            s = np.sqrt(1 + R[0, 0] - R[1, 1] - R[2, 2]) * 2; w = (R[2, 1] - R[1, 2]) / s; x = s / 4; y = (R[0, 1] + R[1, 0]) / s; z = (R[0, 2] + R[2, 0]) / s
        elif i == 1:
            s = np.sqrt(1 + R[1, 1] - R[0, 0] - R[2, 2]) * 2; w = (R[0, 2] - R[2, 0]) / s; x = (R[0, 1] + R[1, 0]) / s; y = s / 4; z = (R[1, 2] + R[2, 1]) / s
        else:
            s = np.sqrt(1 + R[2, 2] - R[0, 0] - R[1, 1]) * 2; w = (R[1, 0] - R[0, 1]) / s; x = (R[0, 2] + R[2, 0]) / s; y = (R[1, 2] + R[2, 1]) / s; z = s / 4
    q = np.array([x, y, z, w]); return q / np.linalg.norm(q)
def slerp(a, b, t):
    if a @ b < 0: b = -b
    d = np.clip(a @ b, -1, 1)
    if d > 0.9995: q = a + t * (b - a); return q / np.linalg.norm(q)
    th = np.arccos(d); return (np.sin((1 - t) * th) * a + np.sin(t * th) * b) / np.sin(th)
def ss(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
Mh = mount(book, SC); Mt = mount(TUCK, SC)
for an, (a0, a1, b0, b1) in WIN.items():
    if an not in g.anims: continue
    ti, T = clip_times(g, an); n = len(T)
    Sp, Sq = world(g, an, "handslot.l", T); Hp, Hq = world(g, an, "hand.l", T); Cp, Cq = world(g, an, "chest", T)
    loc = local_loc(g, an, "handslot.l", T).copy(); rot = local_rot(g, an, "handslot.l", T).copy()
    prev = None; travel = 0.0; pc = None
    for f in range(n):
        w = ss((f - a0) / (a1 - a0)) * (1 - ss((f - b0) / (b1 - b0))) if an not in CARRY else ss((f - a0) / (a1 - a0))
        B0 = M4(Sp[f], Sq[f]) @ Mh; B1 = M4(Cp[f], Cq[f]) @ Mt
        if an in CHEST and f <= a1:
            B0 = M4(Cp[f], Cq[f]) @ np.linalg.inv(M4(Cp[0], Cq[0])) @ M4(Sp[0], Sq[0]) @ Mh
        if an in CARRY and f >= b0:
            # carried: the book's pose in the hand frame, from where the hand took it (the tuck at b0) to the mount
            H = M4(Hp[f], Hq[f]); Hi = np.linalg.inv(H)
            Q0 = np.linalg.inv(M4(Hp[b0], Hq[b0])) @ (M4(Cp[b0], Cq[b0]) @ Mt); Qm = Hi @ B0
            e = ss((f - b0) / max(1, b1 - b0))
            q = slerp(m2q(Q0[:3, :3] / SC), m2q(Qm[:3, :3] / SC), e)
            cl = (1 - e) * (Q0 @ np.r_[c_loc, 1])[:3] + e * (Qm @ np.r_[c_loc, 1])[:3]
            R = H[:3, :3] @ qmat(q); c = (H @ np.r_[cl, 1])[:3]
        else:
            q = slerp(m2q(B0[:3, :3] / SC), m2q(B1[:3, :3] / SC), w if an not in CARRY or f < b0 else 1.0); R = qmat(q)
            c = (1 - w) * (B0 @ np.r_[c_loc, 1])[:3] + w * (B1 @ np.r_[c_loc, 1])[:3]
        Bw = np.eye(4); Bw[:3, :3] = R * SC; Bw[:3, 3] = c - R @ (SC * c_loc)
        L = np.linalg.inv(M4(Hp[f], Hq[f])) @ Bw @ np.linalg.inv(Mh)
        loc[f] = L[:3, 3]; ql = m2q(L[:3, :3] / np.linalg.norm(L[:3, 0]))
        if prev is not None and ql @ prev < 0: ql = -ql
        rot[f] = ql; prev = ql
        if pc is not None: travel = max(travel, np.linalg.norm(c - pc))
        pc = c
    for path, arr, typ in (("translation", loc, "VEC3"), ("rotation", rot, "VEC4")):
        sm_ = g.channel(an, "handslot.l", path); out = g.new_acc(arr, typ)
        sm_["input"], sm_["output"], sm_["interpolation"] = ti, out, "LINEAR"
    print("%s: ledger tucked f%d-%d (transfer %d-%d, %s %d-%d), max book-centre step %.1f cm/frame; hand-book centre at b0 %.1f cm" % (an, a1, b0, a0, a1, "carried" if an in CARRY else "glide", b0, b1, 100 * travel, 100 * np.linalg.norm(Hp[b0] - (M4(Cp[b0], Cq[b0]) @ Mt @ np.r_[c_loc, 1])[:3])), file=rep)
g.save(sys.argv[2])
