import numpy as np


def front_band(co, W, kilt, cfg, smooth, KDTree, legmask=None):
    """the coat's front openings ride the hips: a band along each opening edge
    (cfg["edge"]: (z, |x|) points of the edge line, cfg["y"] its depth) moves
    cfg["share"] of the legs' weight onto the hips, full within d0 of the edge
    and gone by d1; lower down (below cfg["z_keep"]) a cfg["keep"] share of the
    legs is kept even on the edge; then smoothed by distance across every
    coat piece near the band (KD-tree mean, r, passes)."""
    E = np.array(sorted(cfg["edge"]))
    Z = co[:, 2]
    xe = np.interp(Z, E[:, 0], E[:, 1])
    dx = np.abs(co[:, 0]) - xe
    dy = co[:, 1] - cfg["y"]
    d = np.sqrt(np.maximum(dx, -cfg.get("inside", 0.03)) ** 2 + dy ** 2)
    zf = 1 - smooth(cfg["z_full"], cfg["z_top"], Z)
    b = cfg["share"] * (1 - smooth(cfg["d0"], cfg["d1"], d)) * zf * kilt
    legb = [k for k in W if k.split(".")[0] in ("upperleg", "lowerleg", "thigh_tw", "knee_h")]
    if cfg.get("mode") == "leg":
        # the band rides the leg under it: blended toward the nearest leg (trouser) vertex's weights
        li = np.nonzero(legmask)[0]
        kd = KDTree(len(li))
        for j_, i_ in enumerate(li):
            kd.insert(co[i_], j_)
        kd.balance()
        bi = np.nonzero(b > 1e-3)[0]
        src = np.array([li[kd.find(co[i_])[1]] for i_ in bi])
        for k in W:
            W[k][bi] = W[k][bi] * (1 - b[bi]) + W[k][src] * b[bi]
        print("front_band: %d coat vertices ride the leg under them" % len(bi))
        b = np.zeros(len(co))
    if cfg.get("mode") == "hang":
        # the band hangs from the knee: on its own side's thigh by the knee's reach over its own
        # (a point below the knee then moves as the knee does, without the thigh's swing), the rest on the hips
        H = cfg["hip"]; K = cfg["knee"]
        for s_, sg in (("l", 1.0), ("r", -1.0)):
            side = (sg * co[:, 0] > 0)
            h_ = np.array([sg * H[0], H[1], H[2]]); k_ = np.array([sg * K[0], K[1], K[2]])
            Lk = np.linalg.norm(k_ - h_)
            dp = np.linalg.norm(co - h_, axis=1)
            wt = np.clip(Lk / np.maximum(dp, 1e-6), 0, 1) * cfg.get("thigh", 1.0)
            tgt = {k: np.zeros(len(co)) for k in W}
            tgt["upperleg." + s_] = wt
            tgt["hips"] = 1 - wt
            m_ = side & (b > 1e-3)
            bb = b / max(cfg["share"], 1e-6)
            for k in W:
                W[k] = np.where(m_, W[k] * (1 - bb) + tgt[k] * bb, W[k])
        print("front_band: %d coat vertices hang from the knee" % int((b > 1e-3).sum()))
        b = np.zeros(len(co))
    took = np.zeros(len(co))
    for k in legb:
        mv = W[k] * b
        W[k] = W[k] - mv
        took += mv
    W["hips"] = W["hips"] + took
    print("front_band: %.1f leg weight onto the hips over %d coat vertices" % (took.sum(), int((took > 0.01).sum())))
    r, it = cfg.get("r", 0.03), cfg.get("passes", 3)
    if it:
        m = kilt & (d < cfg["d1"] + cfg.get("margin", 0.05)) & (Z < cfg["z_top"] + 0.05)
        idx = np.nonzero(m)[0]
        kd = KDTree(len(idx))
        for j_, i_ in enumerate(idx):
            kd.insert(co[i_], j_)
        kd.balance()
        nb = [np.array([j for (_, j, _) in kd.find_range(co[i_], r)]) for i_ in idx]
        names = list(W)
        M = np.stack([W[k][idx] for k in names], 1)
        for _ in range(it):
            M = np.stack([M[nb_].mean(0) for nb_ in nb], 0)
        M = M / np.maximum(M.sum(1, keepdims=True), 1e-9)
        # blend the smoothed shares in from the zone's border so its rim does not step
        wb = (1 - smooth(cfg["d1"], cfg["d1"] + cfg.get("margin", 0.05), d[idx]))[:, None]
        M0 = np.stack([W[k][idx] for k in names], 1)
        M = M0 * (1 - wb) + M * wb
        for k_, k in enumerate(names):
            W[k][idx] = M[:, k_]
        print("front_band: %d coat vertices smoothed by distance (r %.3f, %d passes)" % (len(idx), r, it))
    return d
