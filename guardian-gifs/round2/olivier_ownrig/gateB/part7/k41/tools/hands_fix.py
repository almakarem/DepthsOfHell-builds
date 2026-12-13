"""hands_fix.py IN.glb OUT.glb -- k41: the open-reading fists closed (r3 MEDs): the ledger flick's LEFT fist on the
pole top (every frame its fingers are closed round the pole) and the hook's RIGHT fist at the blow (0.80-1.0 of the
clip). The fingers' curl (about their own X) deepened x FK and the thumb's x TK, on the fist frames only (ramped
by the index_1 curl 60->70 deg and, for the hook, the clip time)."""
import os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "k34c", "eg"))
from forearm_twist import Glb, clip_times, local_rot, qmul, qconj, qang  # noqa: E402
FK, TK = 1.22, 1.6
JOBS = [("olivier_ledger", "l", None), ("olivier_hook", "r", (0.80, 0.86))]


def qpow(d, k):
    d = d * np.where(d[:, 3:4] < 0, -1, 1)
    ang = 2 * np.arccos(np.clip(d[:, 3], -1, 1)); s = np.sin(ang / 2)
    ax = d[:, :3] / np.maximum(s, 1e-9)[:, None]
    a2 = ang * k
    return np.concatenate([ax * np.sin(a2 / 2)[:, None], np.cos(a2 / 2)[:, None]], 1)


g = Glb(sys.argv[1])
for an, s, win in JOBS:
    ti, T = clip_times(g, an)
    r0 = np.array(g.nodes[g.idx["index_1." + s]].get("rotation", [0, 0, 0, 1]))
    cur = qang(local_rot(g, an, "index_1." + s, T), r0[None])
    w = np.clip((cur - 60.0) / 10.0, 0, 1)
    if win:
        u = T / T[-1]; w = w * np.clip((u - win[0]) / (win[1] - win[0]), 0, 1)
    for n in [x for x in g.names if x.endswith("." + s) and x.split("_")[0] in ("index", "middle", "ring", "pinky", "thumb")]:
        r = np.array(g.nodes[g.idx[n]].get("rotation", [0, 0, 0, 1]))
        q = local_rot(g, an, n, T)
        d = qmul(qconj(r)[None].repeat(len(T), 0), q)
        k = 1.0 + ((TK if n.startswith("thumb") else FK) - 1.0) * w
        q2 = np.array([qmul(r, qpow(d[i:i + 1], k[i])[0]) for i in range(len(T))])
        g.put_track(an, n, ti, q2)
    print("%s %s: %d fist frames deepened (fingers x%.2f, thumb x%.2f)" % (an, s, int((w > 0).sum()), FK, TK))
g.save(sys.argv[2])
