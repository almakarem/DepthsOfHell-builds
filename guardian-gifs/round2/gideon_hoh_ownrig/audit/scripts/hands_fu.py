import numpy as np, json, sys
W = sys.argv[1]
d = np.load(W + "/mesh.npz", allow_pickle=True); a = np.load(W + "/an.npz", allow_pickle=True)
bones = json.loads(str(d["bones"])); V0 = d["V0"]; T0 = d["T0"]; UV0 = d["UV0"]; V1 = d["V1"]; T1 = d["T1"]; UV1 = d["UV1"]
Tg = a["Tg0"]; miss = a["miss0"]          # Tg0 == T0 (no degenerate tris)
assert len(Tg) == len(T0)
k = np.round(V0 / 1e-5).astype(np.int64); _, wid = np.unique(k, axis=0, return_inverse=True); wid = wid.reshape(-1)
par = np.arange(wid.max() + 1)
def find(x):
    while par[x] != x: par[x] = par[par[x]]; x = par[x]
    return x
for t in wid[T0]:
    r0 = find(t[0]); par[find(t[1])] = r0; par[find(t[2])] = r0
isl = np.array([find(t[0]) for t in wid[T0]]); ui, isl = np.unique(isl, return_inverse=True)
P = V0[T0]; area = np.linalg.norm(np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]), axis=1) / 2; C = P.mean(1)
segs = [(n, np.array(h), np.array(t)) for n, (h, t, dfm) in bones.items() if dfm and np.linalg.norm(np.array(t) - np.array(h)) > 1e-4]
def nearest_bone(c):
    best = (9, None)
    for n, A, B in segs:
        AB = B - A; t = np.clip((c - A) @ AB / (AB @ AB), 0, 1); dd = np.linalg.norm(c - A - t * AB)
        if dd < best[0]: best = (dd, n)
    return best[1]
out = {}
for S in "RL":
    s = "." + S.lower(); E = np.array(bones["lowerarm" + s][0]); Wr = np.array(bones["wrist" + s][0]); af = (Wr - E) / np.linalg.norm(Wr - E)
    side = (C[:, 0] < 0) if S == "R" else (C[:, 0] > 0)
    tw = (C - Wr) @ af          # >0 past the wrist (hand side), <0 above the wrist (forearm side)
    near = side & (np.linalg.norm(C - Wr, axis=1) < 0.35)
    rem = miss & near
    rows = []
    for i in np.unique(isl[rem]):
        m = isl == i; mr = m & rem
        nb = {}
        for c in C[mr][:: max(1, mr.sum() // 60)]:
            b = nearest_bone(c); nb[b] = nb.get(b, 0) + 1
        verts = len(np.unique(wid[T0[m]]))
        rows.append({"island_tris": int(m.sum()), "island_verts": verts, "island_area_cm2": round(float(area[m].sum()) * 1e4, 1),
                     "removed_tris": int(mr.sum()), "removed_area_cm2": round(float(area[mr].sum()) * 1e4, 1),
                     "removed_above_wrist_cm2": round(float(area[mr & (tw < 0)].sum()) * 1e4, 1),
                     "max_reach_above_wrist_cm": round(float(-tw[mr].min()) * 100, 1),
                     "centre": [round(float(x), 3) for x in C[mr].mean(0)], "bones": dict(sorted(nb.items(), key=lambda x: -x[1])[:3]),
                     "whole_island_removed": bool(mr.sum() == m.sum())})
    rows.sort(key=lambda r: -r["removed_area_cm2"])
    out[S] = {"islands": rows, "removed_total_cm2": round(float(area[rem].sum()) * 1e4, 1),
              "removed_above_wrist_cm2": round(float(area[rem & (tw < 0)].sum()) * 1e4, 1),
              "removed_above_wrist_2cm_cm2": round(float(area[rem & (tw < -0.02)].sum()) * 1e4, 1),
              "removed_above_wrist_by_region": {}}
    print(S, "removed", out[S]["removed_total_cm2"], "above wrist", out[S]["removed_above_wrist_cm2"], ">2cm", out[S]["removed_above_wrist_2cm_cm2"], "islands", len(rows))
    for r in rows: print("  ", json.dumps(r))
# UV check: are the kept faces' UVs the raw UVs (same atlas)?
from itertools import islice
k1 = {}
C1 = V1[T1].mean(1)
key1 = {tuple(np.round(c, 4)): i for i, c in enumerate(C1)}
same = diff = 0
for i in np.where(~miss)[0][::25]:
    j = key1.get(tuple(np.round(C[i], 4)))
    if j is None: continue
    if np.abs(np.sort(UV0[i], 0) - np.sort(UV1[j], 0)).max() < 1e-4: same += 1
    else: diff += 1
out["uv_kept_faces_same_as_raw"] = [same, diff]
print("UV same/diff on exactly-matching kept tris:", same, diff)
# UV box of the removed gauntlet faces
for S in "RL":
    side = (C[:, 0] < 0) if S == "R" else (C[:, 0] > 0)
    m = miss & side & (np.linalg.norm(C - np.array(bones["wrist." + S.lower()][0]), axis=1) < 0.35)
    u = UV0[m].reshape(-1, 2); out[S]["removed_uv_bbox"] = [round(float(x), 3) for x in (*u.min(0), *u.max(0))]
json.dump(out, open(W + "/hands_followup.json", "w"), indent=1)
np.savez(W + "/hands_fu.npz", miss=miss)
