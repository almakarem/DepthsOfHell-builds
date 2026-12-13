"""wrap45.py IN.glb OUT.glb [report] -- k45: every hand that holds the Balance's pole or the closed ledger WRAPS it.
k44 root cause: the clips' grip curl is one fixed pose (76/70/54 slam/interest, 93/85/66 hook) not fitted to the prop: the
pole sits 2.4 cm off the palm past the finger roots (Balance mount), so the fixed fist closes on itself above/beside the
pole and from the game camera its first phalanges read as straight fingers lying over the pole.
Here, per frame, per finger, each joint curls about its own curl axis (local +X; thumb (0.81,0,-+0.59)) until that
phalanx touches the held prop's surface (pole: capsule r 2.03 cm; book: its box), so the fingers hug the prop.
Props are placed as the game places them (mob_models mounts, HeldStow away/drawn/swap per clip fraction).
Holding = the prop's surface within reach of the palm (weight eased 5 -> 3.5 cm, then smoothed over time).
Writes finger rotation tracks only."""
import os, sys, json
import numpy as np
sys.path.insert(0, r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k34c/eg")
from forearm_twist import Glb, clip_times, local_rot, local_loc, world, qmul, qconj, qrot, qslerp  # noqa
MM = json.load(open(r"C:/Users/TheAMSA/Documents/Projects/DoH_rigs_ol/data/mob_models.json"))["olivier"]["tripo"]["held"]
RF = float(os.environ.get("RF", 0.0085))         # finger half-thickness
REACH0, REACH1 = 0.05, 0.035
MINC = float(os.environ.get("MINC", 30.0))       # min curl per joint while holding (reads closed)
LIM = {1: (0, 100), 2: (0, 110), 3: (0, 80)}
TLIM = {1: (0, 60), 2: (0, 75), 3: (0, 75)}
TDEF = (35.0, 40.0, 35.0)   # thumb with no contact
FDEF = (85.0, 95.0, 60.0)   # fingers with no contact (a fist)
BOOKR = (0.13, 0.11)
TGTW = float(os.environ.get("TGTW", 2e-5))
IDEAL_W = np.array([0.0, 0.035, -0.02])  # palm centre (hand frame)
WFAR = float(os.environ.get('WFAR', 10.0)); PENW = float(os.environ.get("PENW", 15.0))
BOOKMIN = np.array([55.0, 60.0, 35.0])
SKIP = set(os.environ.get("SKIP", "olivier_death").split(","))


def eul(deg):  # Godot rotation_degrees (YXZ): Basis = Ry * Rx * Rz
    x, y, z = np.radians(deg)
    Rx = np.array([[1, 0, 0], [0, np.cos(x), -np.sin(x)], [0, np.sin(x), np.cos(x)]])
    Ry = np.array([[np.cos(y), 0, np.sin(y)], [0, 1, 0], [-np.sin(y), 0, np.cos(y)]])
    Rz = np.array([[np.cos(z), -np.sin(z), 0], [np.sin(z), np.cos(z), 0], [0, 0, 1]])
    return Ry @ Rx @ Rz


def qmat(q):
    x, y, z, w = q
    return np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]])


def aa(ax, deg):
    ax = np.asarray(ax, float); ax = ax / np.linalg.norm(ax); h = np.radians(deg) / 2
    return np.r_[ax * np.sin(h), np.cos(h)]


GR = np.radians(np.array(np.meshgrid(np.arange(20, 101, 5), np.arange(20, 111, 5), np.arange(10, 81, 10), indexing="ij")).reshape(3, -1))
G1, G2, G3 = GR
TGT = np.array([float(x) for x in os.environ.get("TGT", "80,85,55").split(",")])


def rot_about(ax, v, ang):
    ax = ax / np.linalg.norm(ax); c, s_ = np.cos(ang)[:, None], np.sin(ang)[:, None]
    return v[None] * c + np.cross(ax, v)[None] * s_ + ax[None] * (ax @ v) * (1 - c)


def where(h, an, u):
    """(bone, mount) of held entry h in clip an at fraction u, or None when it is not out (HeldStow)."""
    away, drawn, swap = h.get("away", []), h.get("drawn", []), h.get("swap", {})
    out = True
    if an in away: out = an in swap and u >= swap[an]
    elif drawn: out = an in drawn and not (an in swap and u >= swap[an])
    if out: return h["bone"], h
    st = h.get("stow")
    if st and an in away and st["scale"] > 0.1: return st["bone"], st
    return None


# props: (glb name, kind) -> local collider; Balance shaft capsule along local Y; closed ledger box
POLE = (np.array([0, -1.30, 0]), np.array([0, 0.40, 0]), 0.0172)
BOOK = (np.array([-0.403, -0.212, -0.075]), np.array([0.028, 0.212, 0.06]))


def sdf_factory(kind, M, s):
    """M: 4x4 prop->hand frame (rotation+translation), s: uniform scale; returns sdf(points Nx3) in hand frame (m)."""
    R, t = M[:3, :3], M[:3, 3]
    if kind == "pole":
        a = R @ (POLE[0] * s) + t; b = R @ (POLE[1] * s) + t; r = POLE[2] * s
        def f(P):
            ab = b - a; k = np.clip(((P - a) @ ab) / (ab @ ab), 0, 1)
            return np.linalg.norm(P - (a + k[:, None] * ab), axis=1) - r
        f.seg = (a, b, r)
        return f
    lo, hi = BOOK[0] * s, BOOK[1] * s; c, e = (lo + hi) / 2, (hi - lo) / 2
    def f(P):
        L = (P - t) @ R - c; q = np.abs(L) - e
        return np.linalg.norm(np.maximum(q, 0), axis=1) + np.minimum(q.max(1), 0)
    return f


g = Glb(sys.argv[1]); rep = open(sys.argv[3], "w") if len(sys.argv) > 3 else sys.stdout
FING = ("index", "middle", "ring", "pinky")
for an in sorted(g.anims):
    if an in SKIP: continue
    ti, T = clip_times(g, an); n = len(T); u = T / T[-1]
    slots = {s: world(g, an, "handslot." + s, T) for s in "lr"}
    for s in "lr":
        hp, hr = world(g, an, "hand." + s, T)
        chains = {}
        for fn in FING:
            names = ["%s_%d.%s" % (fn, k, s) for k in (1, 2, 3)]
            chains[fn] = names
        # per frame: prop colliders in the hand frame
        sdfs = []
        for i in range(n):
            Hinv_R = qmat(hr[i]).T; Hinv_t = -Hinv_R @ hp[i]
            fs = []
            for h in MM:
                gl = os.path.basename(h["glb"])
                kind = "pole" if "balance" in gl else ("book" if gl == "olivier_ledger.glb" else None)
                if kind is None: continue
                w_ = where(h, an, u[i])
                if w_ is None or not w_[0].startswith("handslot"): continue
                bone, m = w_
                sp, sr = slots[bone[-1]]
                Ms = np.eye(4); Ms[:3, :3] = qmat(sr[i]); Ms[:3, 3] = sp[i]
                Mm = np.eye(4); Mm[:3, :3] = eul(m["rot"]); Mm[:3, 3] = m["pos"]
                Mh = np.eye(4); Mh[:3, :3] = Hinv_R; Mh[:3, 3] = Hinv_t
                fs.append((kind, sdf_factory(kind, Mh @ Ms @ Mm, m["scale"])))
            # the quill in this hand: a pen grip, leave it
            quill = any(os.path.basename(h["glb"]) == "olivier_quill.glb" and where(h, an, u[i]) and where(h, an, u[i])[0] == "handslot." + s for h in MM)
            sdfs.append((fs, quill))
        # rest chains (hand frame)
        def fk(names, angs, axis):
            p = None; R = np.eye(3); pts = []
            for k, nm in enumerate(names):
                nd = g.nodes[g.idx[nm]]
                tr = np.array(nd.get("translation", [0, 0, 0])); r0 = np.array(nd.get("rotation", [0, 0, 0, 1]))
                if p is None:  # parent = hand (or a metacarpal under it)
                    par = g.parent.get(g.idx[nm]); Rp = np.eye(3); pp = np.zeros(3)
                    chain = []
                    while par is not None and g.names[par] != "hand." + s:
                        chain.append(par); par = g.parent.get(par)
                    for c_ in reversed(chain):
                        ndc = g.nodes[c_]; pp = pp + Rp @ np.array(ndc.get("translation", [0, 0, 0])); Rp = Rp @ qmat(np.array(ndc.get("rotation", [0, 0, 0, 1])))
                    p, R = pp, Rp
                p = p + R @ tr; R = R @ qmat(qmul(r0[None], aa(axis, angs[k])[None])[0])
                pts.append(p.copy())
                if k < 2:
                    nxt = np.array(g.nodes[g.idx[names[k + 1]]].get("translation"))
                else:
                    nxt = np.array(g.nodes[g.idx[names[1]]].get("translation")) * 0 + np.array([0, 0.8 * np.linalg.norm(np.array(g.nodes[g.idx[names[2]]].get("translation"))), 0])
                pts.append(p + R @ nxt)
            return pts  # [j1, e1, j2, e2, j3, tip]
        GRIP = np.array([0.0, 0.07, -0.035])
        GEO, Y0 = {}, {}
        for fn in FING:
            nm = chains[fn]; nd = [g.nodes[g.idx[x]] for x in nm]
            R1 = qmat(np.array(nd[0].get("rotation", [0, 0, 0, 1])))
            A = np.array(nd[0]["translation"])
            Lp = [np.linalg.norm(nd[1]["translation"]), np.linalg.norm(nd[2]["translation"]), 0.8 * np.linalg.norm(nd[2]["translation"])]
            GEO[fn] = (A, Lp, R1 @ np.array([1.0, 0, 0])); Y0[fn] = R1 @ np.array([0, 1.0, 0])
        W8 = np.zeros(n); ANG = {fn: np.zeros((n, 3)) for fn in FING}
        for i in range(n):
            fs, quill = sdfs[i]
            if quill or not fs: continue
            d = min(f(GRIP[None])[0] - (BOOKR[1] - REACH1 if k_ == "book" else 0) for k_, f in fs)
            if os.environ.get("DBG"): print(an, s, i, [(k_, round(float(f(GRIP[None])[0]), 3)) for k_, f in fs], file=rep)
            W8[i] = np.clip((REACH0 - d) / (REACH0 - REACH1), 0, 1)
            if W8[i] <= 0: continue
            sdf = lambda P: np.min([f(P) for _, f in fs], axis=0)
            FAR = None
            near = min(fs, key=lambda kf: kf[1](GRIP[None])[0] - (BOOKR[1] - REACH1 if kf[0] == "book" else 0))
            fs = [near]; sdf = near[1]
            poles = [near[1]] if near[0] == "pole" else []
            if poles:
                pa, pb, pr = poles[0].seg; ab = pb - pa; kk = np.clip(((IDEAL_W - pa) @ ab) / (ab @ ab), 0, 1); c = pa + kk * ab
                nrm = c - IDEAL_W + np.array([0, 0.03, 0]); nrm -= (nrm @ ab) / (ab @ ab) * ab; nrm /= max(np.linalg.norm(nrm), 1e-9)
                FAR = c + nrm * (pr + RF) * 0.7 - np.array([0, 0.03, 0]) * 0  # past the pole, a little inside its far skin
            for fn in FING:
                A, Lp, axis_h = GEO[fn]
                pts = [A]
                # vectorised grid: joint positions for every (t1, t2, t3)
                c1, s1 = np.cos(G1), np.sin(G1)
                P = []
                ang = np.zeros(len(G1)); base = np.zeros((len(G1), 3)) + A
                for k, t in enumerate((G1, G2, G3)):
                    ang = ang + t
                    d = rot_about(axis_h, Y0[fn], ang)  # direction of phalanx k
                    for f_ in (0.5, 1.0):
                        P.append(base + f_ * Lp[k] * d)
                    base = base + Lp[k] * d
                P = np.stack(P, 1)  # combos x 6 x 3
                sd = sdf(P.reshape(-1, 3)).reshape(P.shape[:2]) - RF
                pen = np.minimum(sd, 0)
                far = 0.0
                if FAR is not None:  # the tip reaches round to the pole's far side (wrapped, not draped)
                    far = WFAR * ((P[:, 5] - FAR) ** 2).sum(1)
                cost = far + PENW * (pen ** 2).sum(1) + (sd[:, 3] ** 2 + sd[:, 5] ** 2 + 0.5 * sd[:, 1] ** 2) + TGTW * ((np.degrees(np.c_[G1, G2, G3]) - TGT) ** 2).sum(1)
                b = int(np.argmin(cost))
                ANG[fn][i] = np.degrees([G1[b], G2[b], G3[b]])
                if FAR is None:  # the closed ledger: fingers curl round its edge (a closed hand; any sink hides in the book)
                    ANG[fn][i] = np.maximum(ANG[fn][i], BOOKMIN)
        # time smoothing (5 frames) of weight and angles
        ker = np.array([1, 2, 3, 2, 1], float); ker /= ker.sum()
        def sm(x):
            xp = np.r_[x[:1].repeat(2, 0), x, x[-1:].repeat(2, 0)]
            return np.array([np.tensordot(ker, xp[i:i + 5], 1) for i in range(len(x))])
        hold = W8 > 0
        for fn in FING:  # fill non-holding frames with the nearest holding angles (so the blend in/out has a target)
            if hold.any():
                idx = np.where(hold)[0]
                for i in np.where(~hold)[0]:
                    ANG[fn][i] = ANG[fn][idx[np.argmin(np.abs(idx - i))]]
            ANG[fn] = sm(ANG[fn])
        Ws = sm(W8)
        if Ws.max() <= 0:
            continue
        for fn in FING:
            axis = np.array([1.0, 0, 0]) if fn != "thumb" else np.array([0.81, 0, -0.59 if s == "l" else 0.59])
            for k, nm in enumerate(chains[fn]):
                r0 = np.array(g.nodes[g.idx[nm]].get("rotation", [0, 0, 0, 1]))
                q0 = local_rot(g, an, nm, T)
                q1 = np.array([qmul(r0[None], aa(axis, ANG[fn][i, k])[None])[0] for i in range(n)])
                q = np.array([qslerp(q0[i:i + 1], q1[i:i + 1], np.array([Ws[i]]))[0] for i in range(n)])
                g.put_track(an, nm, ti, q)
        hf = np.where(Ws > 0.5)[0]
        if len(hf):
            m = {fn: ANG[fn][hf].mean(0).round(0).astype(int).tolist() for fn in ("index", "middle", "pinky")}
            print("%s %s: holding %d/%d frames (%.2f-%.2f); mean curl %s" % (an, s, len(hf), n, u[hf[0]], u[hf[-1]], m), file=rep)
g.save(sys.argv[2])
