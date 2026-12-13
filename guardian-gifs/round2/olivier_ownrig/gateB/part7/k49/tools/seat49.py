"""seat49.py (k49: seat45 + IDEAL_OVR "clip:side:x,y,z;..." per-hand seat points; r5 HIGH: the ledger left fist stood beside the pole -> its pole seated deeper, through the fist between palm and curled fingers)
seat45.py IN.glb OUT.glb [report] -- k45: the Balance's pole seated in the palm of every hand that grips it.
The mount leaves the pole 2.4 cm off the palm, past the finger roots (right hand: hand frame y 0.087, z -0.061; palm
face z -0.021..-0.033), and in the two-handed holds it runs through the left palm (z -0.016): no finger curl can wrap
it there. Per frame the Balance is moved (perpendicular to its pole only) so the pole lies at IDEAL in each gripping
hand (y 0.06, z -0.047: against the palm, under the finger roots); with both hands on it, the mean of their wishes.
Moved through the translation track of the slot that carries it (handslot.r, or handslot.l while stowed there);
smoothed over 9 frames, capped at CAP. Writes handslot translation tracks only."""
import os, sys, json
import numpy as np
sys.path.insert(0, r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k45")
src = open(r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k45/wrap45.py").read()
exec(src.split("g = Glb(sys.argv[1])")[0].split('"""', 2)[2])
IDEAL = np.array([0.0, 0.06, -0.047]); GRIP = np.array([0.0, 0.07, -0.035])
OVR = {}
for _o in [x for x in os.environ.get("IDEAL_OVR", "").split(";") if x]:
    _c, _s, _v = _o.split(":"); OVR[(_c, _s)] = np.array([float(x) for x in _v.split(",")])
CAP = float(os.environ.get("CAP", 0.065)); SKIP = set(os.environ.get("SKIP", "olivier_death").split(","))
g = Glb(sys.argv[1]); rep = open(sys.argv[3], "w") if len(sys.argv) > 3 else sys.stdout
bal = MM[0]
for an in sorted(g.anims):
    if an in SKIP: continue
    ti, T = clip_times(g, an); n = len(T); u = T / T[-1]
    slots = {s: world(g, an, "handslot." + s, T) for s in "lr"}
    hands = {s: world(g, an, "hand." + s, T) for s in "lr"}
    D = np.zeros((n, 3)); Wt = np.zeros(n); carrier = []
    for i in range(n):
        w_ = where(bal, an, u[i]); carrier.append(w_[0][-1] if w_ else None)
        if not w_: continue
        bone, m = w_; sp, sr = slots[bone[-1]]
        Rs = qmat(sr[i]); o = sp[i] + Rs @ np.array(m["pos"]); ax = Rs @ eul(m["rot"]) @ np.array([0, 1.0, 0])
        acc = np.zeros(3); ws = 0.0
        for s in "lr":
            hp, hr = hands[s]; Rh = qmat(hr[i])
            G = hp[i] + Rh @ GRIP; I = hp[i] + Rh @ OVR.get((an, s), IDEAL)
            k = np.clip((G - o) @ ax, -1.3 * 1.18, 0.4 * 1.18); dist = np.linalg.norm(G - (o + k * ax)) - 0.0203
            w = np.clip((0.05 - dist) / 0.015, 0, 1)
            if w <= 0: continue
            k2 = (I - o) @ ax; want = I - (o + k2 * ax); want -= (want @ ax) * ax
            acc += w * want; ws += w
        if ws > 0: D[i] = acc / max(ws, 1.0); Wt[i] = min(ws, 1.0)
    # smooth (9 frames), cap
    ker = np.hanning(11)[1:-1]; ker /= ker.sum()
    Dp = np.r_[D[:1].repeat(4, 0), D, D[-1:].repeat(4, 0)]
    Ds = np.array([np.tensordot(ker, Dp[i:i + 9], 1) for i in range(n)])
    L = np.linalg.norm(Ds, axis=1); Ds *= np.minimum(1, CAP / np.maximum(L, 1e-9))[:, None]
    if np.abs(Ds).max() < 1e-4: continue
    for s in "lr":
        idx = np.array([c == s for c in carrier])
        if not idx.any(): continue
        hp, hr = hands[s]
        loc = local_loc(g, an, "handslot." + s, T).copy()
        for i in np.where(idx)[0]:
            loc[i] += qmat(hr[i]).T @ Ds[i]
        # (a carrier change is a HeldStow swap: the Balance jumps hands there anyway)
        sm_ = g.channel(an, "handslot." + s, "translation")
        out = g.new_acc(loc, "VEC3")
        if sm_ is None:
            a = g.anims[an]; a["samplers"].append({"input": ti, "output": out, "interpolation": "LINEAR"})
            a["channels"].append({"sampler": len(a["samplers"]) - 1, "target": {"node": g.idx["handslot." + s], "path": "translation"}})
        else:
            sm_["input"], sm_["output"], sm_["interpolation"] = ti, out, "LINEAR"
        print("%s slot.%s: Balance seated, shift mean %.1f cm max %.1f cm over %d frames" % (an, s, 100 * L[idx].mean(), 100 * min(L[idx].max(), CAP), int((L[idx] > 0.002).sum())), file=rep)
g.save(sys.argv[2])
