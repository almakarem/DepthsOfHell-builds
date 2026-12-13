import sys, numpy as np
sys.path.insert(0, r"C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_b/k34c/eg")
from forearm_twist import Glb, clip_times, world
for p in sys.argv[1:]:
    g = Glb(p); ti, T = clip_times(g, "olivier_tithe"); f = [48]
    out = []
    for b in ("upperarm.l", "lowerarm.l", "hand.l", "head", "chest"):
        q, _ = world(g, "olivier_tithe", b, T[f]); out.append("%s %s" % (b, np.round(q[0], 2).tolist()))
    print(p.split("/")[-2], " | ".join(out))
