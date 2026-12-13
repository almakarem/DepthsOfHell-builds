import sys, numpy as np
sys.path.insert(0, r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k34c/eg")
from forearm_twist import Glb, world, clip_times
src = open(r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k45/wrap45.py").read()
ns = {}; exec(src.split("g = Glb(sys.argv[1])")[0].split('"""', 2)[2], ns); qmat = ns["qmat"]
def m4(p, q):
    M = np.eye(4); M[:3, :3] = qmat(q); M[:3, 3] = p; return M
rig = Glb(sys.argv[1]); cl = Glb(sys.argv[2]); an = sys.argv[3]; f = int(sys.argv[4]); s = sys.argv[5]
ti, T = clip_times(cl, an); t = T[f:f + 1]
sk = rig.j["skins"][0]; jn = [rig.nodes[i]["name"] for i in sk["joints"]]; IBM = rig.acc(sk["inverseBindMatrices"]).reshape(-1, 4, 4).transpose(0, 2, 1)
hp, hr = world(cl, an, "hand." + s, t); Rh = qmat(hr[0])
p = rig.j["meshes"][0]["primitives"][1]; P = rig.acc(p["attributes"]["POSITION"]); J = rig.acc(p["attributes"]["JOINTS_0"]).astype(int); Wt = rig.acc(p["attributes"]["WEIGHTS_0"])
M = np.zeros((len(jn), 4, 4))
for j in sorted(set(J[Wt > 0].tolist())):
    pp, qq = world(cl, an, jn[j], t); M[j] = m4(pp[0], qq[0]) @ IBM[j]
Q = np.einsum("vk,vkab,vb->va", Wt, M[J], np.c_[P, np.ones(len(P))])[:, :3]; L = (Q - hp[0]) @ Rh
dom = np.array([jn[d] for d in J[np.arange(len(J)), Wt.argmax(1)]])
for b in ["hand", "index_1", "index_2", "index_3", "middle_3", "ring_3", "pinky_3", "thumb_3"]:
    k = dom == b + "." + s
    if k.any(): print("%-9s n=%4d mean (%.3f,%.3f,%.3f) zmin %.3f zmax %.3f ymin %.3f ymax %.3f" % (b, k.sum(), *L[k].mean(0), L[k][:, 2].min(), L[k][:, 2].max(), L[k][:, 1].min(), L[k][:, 1].max()))
# palm surface: hand-dominant verts with y in .02..07, min z
k = (dom == "hand." + s) & (L[:, 1] > 0.02) & (L[:, 1] < 0.07) & (np.abs(L[:, 0]) < 0.03)
print("palm face z (min of hand verts y .02-.07): %.3f  back z max %.3f" % (L[k][:, 2].min(), L[k][:, 2].max()))
