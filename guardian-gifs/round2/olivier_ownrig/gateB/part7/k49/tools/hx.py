"""hx.py RIG CLIPS clip frame side out.png: numpy-skinned malakar hand (that side) in the hand frame: y-z cross view (pole runs along X) + x-y view; pole circle"""
import sys, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k34c/eg")
from forearm_twist import Glb, world, clip_times
src = open(r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k45/wrap45.py").read()
ns = {}; exec(src.split("g = Glb(sys.argv[1])")[0].split('"""', 2)[2], ns); qmat, eul, where, MM = ns["qmat"], ns["eul"], ns["where"], ns["MM"]
def m4(p, q):
    M = np.eye(4); M[:3, :3] = qmat(q); M[:3, 3] = p; return M
rig = Glb(sys.argv[1]); cl = Glb(sys.argv[2]); an = sys.argv[3]; f = int(sys.argv[4]); s = sys.argv[5]
ti, T = clip_times(cl, an); t = T[f:f + 1]; u = T[f] / T[-1]
sk = rig.j["skins"][0]; jn = [rig.nodes[i]["name"] for i in sk["joints"]]; IBM = rig.acc(sk["inverseBindMatrices"]).reshape(-1, 4, 4).transpose(0, 2, 1)
hp, hr = world(cl, an, "hand." + s, t); Rh = qmat(hr[0])
img = Image.new("RGB", (1200, 400), "white"); d = ImageDraw.Draw(img); SC = 2500
for pi_, col in ((1, (200, 120, 60)), (2, (120, 160, 220))):
    p = rig.j["meshes"][0]["primitives"][pi_]; P = rig.acc(p["attributes"]["POSITION"]); J = rig.acc(p["attributes"]["JOINTS_0"]).astype(int); Wt = rig.acc(p["attributes"]["WEIGHTS_0"])
    used = np.unique(rig.acc(p["indices"]).astype(int))
    P, J, Wt = P[used], J[used], Wt[used]
    M = np.zeros((len(jn), 4, 4))
    for j in sorted(set(J[Wt > 0].tolist())):
        pp, qq = world(cl, an, jn[j], t); M[j] = m4(pp[0], qq[0]) @ IBM[j]
    Q = np.einsum("vk,vkab,vb->va", Wt, M[J], np.c_[P, np.ones(len(P))])[:, :3]
    L = (Q - hp[0]) @ Rh
    near = np.linalg.norm(L, axis=1) < 0.16; L = L[near]
    for x, y, z in L:
        for k, (a, b) in enumerate(((y, z), (x, y), (x, z))):
            d.point((200 + 400 * k + a * SC, 200 - b * SC if k else 200 + b * SC), fill=col)
    if pi_ == 1:
        print("hand verts", len(L), "x %.3f..%.3f y %.3f..%.3f z %.3f..%.3f" % (L[:, 0].min(), L[:, 0].max(), L[:, 1].min(), L[:, 1].max(), L[:, 2].min(), L[:, 2].max()))
w_ = where(MM[0], an, u)
if w_:
    sp, sr = world(cl, an, w_[0], t); Rs = qmat(sr[0]); o = sp[0] + Rs @ np.array(w_[1]["pos"]); ax = Rs @ eul(w_[1]["rot"]) @ np.array([0, 1.0, 0])
    oh = Rh.T @ (o - hp[0]); axh = Rh.T @ ax
    for kk in np.linspace(-0.12, 0.12, 25):
        c = oh + ((np.array([0, 0.06, -0.047]) - oh) @ axh + kk) * axh
        for k, (a, b) in enumerate(((c[1], c[2]), (c[0], c[1]), (c[0], c[2]))):
            r = 0.0203 * SC if k == 0 else 3
            d.ellipse((200 + 400 * k + a * SC - r, (200 - b * SC if k else 200 + b * SC) - r, 200 + 400 * k + a * SC + r, (200 - b * SC if k else 200 + b * SC) + r), outline=(0, 0, 255))
for k, lab in enumerate(("y right, z down (pole end-on)", "x right, y up", "x right, z down")):
    d.text((400 * k + 5, 5), lab, fill=(0, 0, 0)); d.line((200 + 400 * k - 5, 200, 200 + 400 * k + 5, 200), fill=(255, 0, 0))
img.save(sys.argv[6])
