"""wrist_gate.py -- guardian_lessons 19 wrist gate on baked clips (Olivier, k41).

  python wrist_gate.py CLIPS.glb [--clips a,b] [--frames] [--json out.json]

Per clip, hand and frame (key times of the clip), relative to the rig's rest:
  D = (lower_rest^-1 hand_rest)^-1 (lower^-1 hand)   the hand's turn vs the forearm, in the hand's frame
  swing-twist about the hand's +Y (along the hand):
    flex  = swing about hand X (across the palm: index -> pinky)  flexion/extension
    rad   = swing about hand Z (palm normal)                     radial/ulnar deviation
    total = twist about Y vs the lowerarm (pronation/supination: carried along the forearm
            by forearm_tw/wrist, the forearm_twist pass)
  roll  = the hand's twist about Y vs the WRIST bone (the far forearm skin): the roll that
          wrings across the wrist joint (candy wrapper)
  snap  = the hand's world-orientation change per frame AND D's change per frame (max)
FAIL frames: |flex| > 40, |rad| > 25, |roll| > 30, snap > 15 deg/frame.
"""
import argparse, json, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "k34c", "eg"))
from forearm_twist import Glb, clip_times, world, qmul, qconj, qang  # noqa: E402

LIM = dict(flex=40.0, rad=25.0, roll=30.0, snap=15.0)


def rest_world(g, node):
    chain = []; i = g.idx[node]
    while i is not None:
        chain.append(g.names[i]); i = g.parent.get(i)
    r = np.array([0, 0, 0, 1.0])
    for nm in reversed(chain):
        r = qmul(r, np.array(g.nodes[g.idx[nm]].get("rotation", [0, 0, 0, 1]), float))
    return r


def rel(a, b):
    return qmul(qconj(a), b)


def swing_twist_y(q):
    q = q * np.where(q[..., 3:4] < 0, -1, 1)
    tw = np.stack([np.zeros(len(q)), q[:, 1], np.zeros(len(q)), q[:, 3]], 1)
    tw /= np.maximum(np.linalg.norm(tw, axis=1, keepdims=True), 1e-12)
    sw = qmul(q, qconj(tw))
    twist = np.degrees(2 * np.arctan2(tw[:, 1], tw[:, 3]))
    sw = sw * np.where(sw[:, 3:4] < 0, -1, 1)
    ang = 2 * np.arccos(np.clip(sw[:, 3], -1, 1))
    s = np.sin(ang / 2)
    ax = sw[:, :3] / np.maximum(s, 1e-9)[:, None]
    rv = np.degrees(ax * ang[:, None])
    return twist, rv


def unwrap(a):
    return np.degrees(np.unwrap(np.radians(a)))


def metrics(g, an, s):
    _, T = clip_times(g, an)
    _, Rl = world(g, an, "lowerarm." + s, T)
    _, Rw = world(g, an, "wrist." + s, T)
    _, Rh = world(g, an, "hand." + s, T)
    Ll, Lw, Lh = (rest_world(g, n + "." + s) for n in ("lowerarm", "wrist", "hand"))
    D = rel(rel(Ll, Lh)[None].repeat(len(T), 0), rel(Rl, Rh))
    E = rel(rel(Lw, Lh)[None].repeat(len(T), 0), rel(Rw, Rh))
    tot, rv = swing_twist_y(D)
    roll, _ = swing_twist_y(E)
    snapD = np.concatenate([[0], qang(D[1:], D[:-1])])
    snapH = np.concatenate([[0], qang(Rh[1:], Rh[:-1])])
    return dict(T=T, flex=rv[:, 0], rad=rv[:, 2], total=unwrap(tot), roll=unwrap(roll), snap=snapD, snapw=snapH)


def segs(fr):
    o = []
    for f in fr:
        if o and f == o[-1][1] + 1: o[-1][1] = f
        else: o.append([f, f])
    return ",".join("%d-%d" % (a, b) if a != b else str(a) for a, b in o)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("glb"); ap.add_argument("--clips", default="")
    ap.add_argument("--frames", action="store_true"); ap.add_argument("--json")
    a = ap.parse_args(); g = Glb(a.glb); cl = [c for c in a.clips.split(",") if c]
    out = {}; nbad = 0
    print("%-20s %s %5s %4s %5s %4s %5s %4s %5s %4s %6s %4s %6s" % ("clip", "h", "flex", "n", "rad", "n", "roll", "n", "snap", "n", "total", "fr", "FAILfr"))
    for an in sorted(g.anims):
        if cl and an not in cl: continue
        for s in "lr":
            m = metrics(g, an, s); n = len(m["T"])
            b = dict(flex=np.abs(m["flex"]) > LIM["flex"], rad=np.abs(m["rad"]) > LIM["rad"],
                     roll=np.abs(m["roll"]) > LIM["roll"], snap=m["snap"] > LIM["snap"])
            anyb = b["flex"] | b["rad"] | b["roll"] | b["snap"]
            nbad += int(anyb.sum())
            r = {k: (float(np.abs(m[k]).max()), int(b[k].sum())) for k in b}
            r["total"] = float(np.abs(m["total"]).max()); r["fail"] = int(anyb.sum()); r["frames"] = n
            r["snapw"] = float(m["snapw"].max())
            out["%s %s" % (an, s)] = r
            print("%-20s %s %5.0f %4d %5.0f %4d %5.0f %4d %5.1f %4d %6.0f %4d %6d" % (an.replace("olivier_", ""), s, r["flex"][0], r["flex"][1], r["rad"][0], r["rad"][1],
                  r["roll"][0], r["roll"][1], r["snap"][0], r["snap"][1], r["total"], n, r["fail"]))
            if a.frames and anyb.any():
                for k in b:
                    if b[k].any(): print("     %s %s: %s" % (s, k, segs(list(np.where(b[k])[0]))))
    print("wrist_gate: %s (%d frame-hands)" % ("FAIL" if nbad else "PASS", nbad))
    if a.json: json.dump(out, open(a.json, "w"), indent=1)


if __name__ == "__main__":
    main()
