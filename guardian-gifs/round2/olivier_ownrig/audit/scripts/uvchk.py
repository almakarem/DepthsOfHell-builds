import numpy as np, sys
from PIL import Image, ImageDraw
W = sys.argv[1]
d = np.load(W + "/mesh.npz", allow_pickle=True); a = np.load(W + "/an.npz", allow_pickle=True)
V0, T0, UV0, V1, T1, UV1, miss = d["V0"], d["T0"], d["UV0"], d["V1"], d["T1"], d["UV1"], a["miss0"]
# per-vertex UV maps keyed by rounded position (raw after alignment ~ not exact) -> use raw kept tris vs current by nearest centroid + UV
C0 = V0[T0].mean(1); C1 = V1[T1].mean(1)
# compare UV of each current corner to raw: for sample current verts, find raw vertex within 1 mm (brute force on a subsample)
idx = np.linspace(0, len(T1) - 1, 1500).astype(int)
P0 = V0[T0].reshape(-1, 3); U0 = UV0.reshape(-1, 2)
same = diff = far = 0
for i in idx:
    p = V1[T1[i, 0]]; u = UV1[i, 0]
    dd = np.linalg.norm(P0 - p, axis=1); j = np.where(dd < 0.002)[0]
    if len(j) == 0: far += 1; continue
    if (np.abs(U0[j] - u).max(1) < 0.002).any(): same += 1
    else: diff += 1
print("current corners: UV equals a raw corner at the same spot:", same, "differs:", diff, "no raw vertex within 2mm:", far)
raw = Image.open(W + "/rawtex_Color_a7d2c557-ecb6-4e19-ab32-c7461c882c70.png").convert("RGB").resize((2048, 2048), Image.LANCZOS)
game = Image.open(r"C:/Users/TheAMSA/Documents/Projects/DoH_rigs_gh/assets/characters/guardians/gideon_hoh/gideon_hoh_tripo_gideon_hoh_Color.jpg").convert("RGB")
def mask(sel):
    m = Image.new("L", (2048, 2048), 0); dr = ImageDraw.Draw(m)
    for uv in UV0[sel]: dr.polygon([(u * 2048, (1 - v) * 2048) for u, v in uv], fill=255)
    return np.array(m) > 0
R = np.asarray(raw).astype(float); G = np.asarray(game).astype(float)
gm = mask(miss & (np.linalg.norm(C0[:, :2] - [0, 0], axis=1) > 0.45) & (C0[:, 2] < 1.2))
km = mask(~miss) & ~gm
for nm, m in (("removed gauntlet texels", gm), ("kept faces texels", km)):
    dlt = np.abs(R[m] - G[m]).mean(1)
    print(nm, "px", int(m.sum()), "mean |raw-game| per channel", round(float(dlt.mean()), 1), "share >20:", round(float((dlt > 20).mean()), 3))
Image.fromarray((gm * 255).astype(np.uint8)).save(W + "/gauntlet_uvmask.png")
