"""wrist_fix.py IN.glb OUT.glb [--clips a,b] -- k41 post-pass for the wrist gate (guardian_lessons 19).
Per clip and hand (only frames over the limits change):
  * swing (flex about hand X, radial/ulnar about hand Z, vs the forearm) clamped softly to FLEX/RAD:
    the hand (and the prop in it) turns toward the forearm line;
  * roll across the wrist: the wrist bone (far forearm skin) takes the hand's roll beyond ROLL,
    so the hand's twist vs the wrist stays <= ROLL; the hand's world roll is unchanged;
  * snaps: D smoothed (+-3 frames) where a step > SNAP remains.
Writes only wrist.<s> / hand.<s> rotation tracks of the clips it changes."""
import argparse, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, os.path.join(H, "..", "k34c", "eg")); sys.path.insert(0, os.path.join(H, "..", "k41"))
from forearm_twist import Glb, clip_times, world, local_rot, qmul, qconj, qang, qslerp, qrot  # noqa: E402
# (k41) clips where the Balance must not move (judgement: turned with the hand the pole crossed his head at yaw 45):
# the hand is eased toward the forearm line about the pole, the pole kept where it was (a diagonal staff grip)
KEEP = {"olivier_judgement", "olivier_death"}
# (k42) the death: the props kept where they were (the eased hands tipped them 2-3 cm under the floor as he lands, f64-79);
# the ledger's right hand: the Balance (taken in the right fist at 0.92) kept where the bake put it from 0.9 on
# (eased with the hand, its butt went 26 cm under the floor at the end); before 0.9 the quill turns with the hand
KEEP_FROM = {("olivier_ledger", "r"): 0.9}


def put_loc(g, an, node, times_acc, vals):
    a = g.anims[an]
    out = g.new_acc(vals, "VEC3")
    sm = g.channel(an, node, "translation")
    if sm is None:
        a["samplers"].append({"input": times_acc, "output": out, "interpolation": "LINEAR"})
        a["channels"].append({"sampler": len(a["samplers"]) - 1, "target": {"node": g.idx[node], "path": "translation"}})
    else:
        sm["input"], sm["output"], sm["interpolation"] = times_acc, out, "LINEAR"
from wrist_gate import rest_world, swing_twist_y, unwrap  # noqa: E402
FLEX, RAD, ROLL, SNAP = 37.0, 22.5, 27.0, 12.0
WCAP = 78.5
WCAPS = {("olivier_ledger", "r"): 79.9}   # (k44) its hand-off f143-144 needed 31 deg roll at 78.5 (rig cap forearm_roll 80)
NOSNAP = {("olivier_slam", "l"): 60}
NOSNAP_k44 = {("olivier_slam", "l"): 60}   # (k41) its smoothing put the left fist 3 deg across (arm_across cap 0) at f18;
# (k43) smoothed only from frame 60 on (the reversed right grip's recovery regrip, f89-90, steps the left fist 20 deg)


def soft(x, lim, knee=6.0):
    """identity below lim-knee, smooth to lim above."""
    a = np.abs(x); o = lim - knee
    y = np.where(a <= o, a, o + knee * np.tanh((a - o) / knee))
    return np.sign(x) * y


def qrv(rv):
    ang = np.radians(np.linalg.norm(rv, axis=1)); ax = rv / np.maximum(np.linalg.norm(rv, axis=1, keepdims=True), 1e-9)
    return np.concatenate([ax * np.sin(ang / 2)[:, None], np.cos(ang / 2)[:, None]], 1)


def qy(deg):
    h = np.radians(deg) / 2
    return np.stack([0 * h, np.sin(h), 0 * h, np.cos(h)], 1)


def fails(g, an, s):
    import wrist_gate as WG
    m = WG.metrics(g, an, s)
    return bool((np.abs(m["flex"]) > WG.LIM["flex"]).any() or (np.abs(m["rad"]) > WG.LIM["rad"]).any()
                or (np.abs(m["roll"]) > WG.LIM["roll"]).any() or (m["snap"] > WG.LIM["snap"]).any())


def fix(g, an, s, log):
    if not fails(g, an, s):
        return False
    ti, T = clip_times(g, an)
    _, Rl = world(g, an, "lowerarm." + s, T)
    Qw = local_rot(g, an, "wrist." + s, T)
    Qh = local_rot(g, an, "hand." + s, T)
    Ll, Lh = rest_world(g, "lowerarm." + s), rest_world(g, "hand." + s)
    rr = qmul(qconj(Ll), Lh)
    Rrel = qmul(Qw, Qh)                                  # hand vs lowerarm (wrist under lowerarm)
    D = qmul(qconj(rr)[None].repeat(len(T), 0), Rrel)
    tw, rv = swing_twist_y(D)
    tw = unwrap(tw)
    rv2 = rv.copy(); rv2[:, 0] = soft(rv[:, 0], FLEX); rv2[:, 2] = soft(rv[:, 2], RAD); rv2[:, 1] = 0
    D2 = qmul(qrv(rv2), qy(tw))
    # snaps: smooth D2 where it still steps
    for it in range(int(os.environ.get("WF_IT", 12))):
        st = np.concatenate([[0], qang(D2[1:], D2[:-1])])
        bad = np.where(st > SNAP)[0]
        bad = bad[bad >= NOSNAP.get((an, s), 0)]
        if not len(bad): break
        D3 = D2.copy()
        for f in bad:
            for k in range(max(1, f - 4), min(len(T) - 1, f + 4)):
                D3[k] = qslerp(D2[k - 1:k], D2[k + 1:k + 2], 0.5)[0]
                D3[k] = qslerp(D3[k:k + 1], D2[k:k + 1], 0.0)[0]
        D2 = D3
    # wrist roll: the wrist bone's twist about the forearm (its own Y) w0; the hand keeps |tw - w| <= ROLL
    w0 = unwrap(np.degrees(2 * np.arctan2(Qw[:, 1], Qw[:, 3])))
    lo, hi = tw - ROLL, tw + ROLL
    w = np.clip(w0, lo, hi)
    # (k41) never past the rig's proven forearm roll (joint_caps forearm_roll 80, olgate): the hand keeps the rest
    w = np.clip(w, -WCAPS.get((an, s), WCAP), WCAPS.get((an, s), WCAP))
    dw = w - w0
    Qw2 = qmul(Qw, qy(dw))
    Rrel2 = qmul(rr[None].repeat(len(T), 0), D2)
    Qh2 = qmul(qconj(Qw2), Rrel2)
    ch = float(qang(Qh2, Qh).max()), float(np.abs(dw).max())
    if ch[0] < 0.05 and ch[1] < 0.05:
        return False
    nfr = int(((qang(Qh2, Qh) > 0.05) | (np.abs(dw) > 0.05)).sum())
    log("%s %s: hand changed %d/%d frames, max %.1f deg (swing clamp + smoothing); wrist twist added max %.1f deg" % (an, s, nfr, len(T), ch[0], ch[1]))
    if an in KEEP or (an, s) in KEEP_FROM:
        Ps, Rs = world(g, an, "handslot." + s, T)
        Ph, _ = world(g, an, "hand." + s, T)
        Rh2 = qmul(Rl, qmul(Qw2, Qh2))
        ls_r = qmul(qconj(Rh2), Rs)
        ls_p = qrot(qconj(Rh2), Ps - Ph)
        if (an, s) in KEEP_FROM:
            Rh0 = qmul(Rl, qmul(Qw, Qh))
            m = (np.asarray(T) - T[0]) / max(1e-9, T[-1] - T[0]) < KEEP_FROM[(an, s)]
            ls_r[m] = qmul(qconj(Rh0), Rs)[m]
            ls_p[m] = qrot(qconj(Rh0), Ps - Ph)[m]
        g.put_track(an, "handslot." + s, ti, ls_r)
        put_loc(g, an, "handslot." + s, ti, ls_p)
        log("%s %s: Balance kept in place (handslot re-keyed under the eased hand)" % (an, s))
    g.put_track(an, "wrist." + s, ti, Qw2)
    g.put_track(an, "hand." + s, ti, Qh2)
    return True


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("inp"); ap.add_argument("out"); ap.add_argument("--clips", default="")
    ap.add_argument("--sides", default="lr")
    a = ap.parse_args(); g = Glb(a.inp); cl = [c for c in a.clips.split(",") if c]
    for an in sorted(g.anims):
        if cl and an not in cl: continue
        for s in a.sides:
            fix(g, an, s, print)
    g.save(a.out)


if __name__ == "__main__":
    main()
