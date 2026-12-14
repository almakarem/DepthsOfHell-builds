# Where do the faces lost above the wrist sit? radial distance from the forearm axis, vs the
# kept shipped surface's outer radius at the same height (inner limb hidden in a sleeve, or outer shell).
import numpy as np, json, sys
W = sys.argv[1]; out = {}
for g in ["lucia", "abbess", "aria", "bell_ringer", "gorger", "inquisitor", "ravus"]:
    d = np.load(f"{W}/out/{g}/mesh.npz"); J = json.load(open(f"{W}/out/{g}/audit.json")); k = J["cur"]["height"] / 2.35
    V0, T0, V1, T1 = d["V0"], d["T0"], d["V1"], d["T1"]; z0 = d["zone0"]; m15 = d["miss15"]
    C0 = V0[T0].mean(1); P = V0[T0]; A0 = np.linalg.norm(np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]), axis=1) / 2
    C1 = V1[T1].mean(1)
    for S in "RL":
        b = J["arms"][S]["bones"]; E = np.array(b["elbow"]); Wr = np.array(b["wrist"]); Sh = np.array(b["shoulder"])
        af = (Wr - E) / np.linalg.norm(Wr - E)
        sel = np.isin(z0, [S + "_forearm", S + "_elbow", S + "_upperarm"]) & m15
        tw = (C0 - Wr) @ af; sel &= tw < -0.02 * k
        if A0[sel].sum() * 1e4 < 20: continue
        rad = np.linalg.norm((C0 - Wr) - np.outer(tw, af), axis=1)
        tw1 = (C1 - Wr) @ af; rad1 = np.linalg.norm((C1 - Wr) - np.outer(tw1, af), axis=1)
        side1 = (C1[:, 0] < 0) if S == "R" else (C1[:, 0] > 0)
        rows = []
        inner = 0.0
        for i in np.where(sel)[0]:
            band = side1 & (np.abs(tw1 - tw[i]) < 0.015) & (rad1 < 0.2 * k)
            outer = np.percentile(rad1[band], 90) if band.sum() > 5 else 0
            if rad[i] < outer - 0.01: inner += A0[i]
        out[f"{g}_{S}"] = {"lost_above_wrist_cm2": round(float(A0[sel].sum()) * 1e4, 1), "inside_kept_shell_cm2": round(float(inner) * 1e4, 1),
                           "radial_cm_p10_50_90": [round(float(x) * 100, 1) for x in np.percentile(rad[sel], [10, 50, 90])],
                           "above_wrist_cm_p10_50_90": [round(float(-x) * 100, 1) for x in np.percentile(tw[sel], [90, 50, 10])],
                           "z_range": [round(float(C0[sel][:, 2].min()), 2), round(float(C0[sel][:, 2].max()), 2)]}
        print(g, S, out[f"{g}_{S}"])
json.dump(out, open(f"{W}/out/inner.json", "w"), indent=1)
