import sys, numpy as np
sys.path.insert(0, r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k34c/eg")
from forearm_twist import Glb
rig = Glb(sys.argv[1]); sk = rig.j["skins"][0]; jn = [rig.nodes[i]["name"] for i in sk["joints"]]
IBM = rig.acc(sk["inverseBindMatrices"]).reshape(-1,4,4).transpose(0,2,1)
hj = jn.index("head"); hb = np.linalg.inv(IBM[hj])[:3, 3]
for pi, p in enumerate(rig.j["meshes"][0]["primitives"]):
    P = rig.acc(p["attributes"]["POSITION"]); J = rig.acc(p["attributes"]["JOINTS_0"]).astype(int); Wt = rig.acc(p["attributes"]["WEIGHTS_0"])
    dom = J[np.arange(len(J)), Wt.argmax(1)]; s = (dom == hj) & (Wt.max(1) > 0.9)
    if s.sum() == 0: continue
    Q = P[s]; front = Q[Q[:, 2] > np.percentile(Q[:, 2], 80)]
    print(pi, s.sum(), "head bone", np.round(hb, 3), "head verts y min %.3f max %.3f; front-20%% y min %.3f" % (Q[:, 1].min(), Q[:, 1].max(), front[:, 1].min()))
