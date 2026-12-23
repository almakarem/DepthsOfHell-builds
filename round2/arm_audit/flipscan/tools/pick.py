"""pick.py: jobs for flip_rend.py. Per Guardian: every event with a step >= 45, plus the worst event of every other
flagged clip-arm. Frames: the event span with 3 frames either side (single-frame events: jump-3..jump+3), max 22."""
import json, sys, os, glob
OUT = sys.argv[1] if len(sys.argv) > 1 else "E:/flipscan_work/jobs"; os.makedirs(OUT, exist_ok=True)
tot = 0
for p in sorted(glob.glob("E:/flipscan_work/out/*_flips.json")):
    R = json.load(open(p)); gid = R["gid"]; jobs = []
    for r in R["rows"]:
        if not r["events"]: continue
        evs = [e for e in r["events"] if e["step"] >= 45] or [max(r["events"], key=lambda e: e["step"])]
        if r["events"] and max(r["events"], key=lambda e: e["step"]) not in evs: evs.append(max(r["events"], key=lambda e: e["step"]))
        for e in evs:
            a, b = max(0, e["f0"] - 3), min(r["frames"] - 1, e["f1"] + 3)
            if b - a + 1 > 22: a, b = max(0, e["f"] - 11), min(r["frames"] - 1, e["f"] + 10)
            fr = list(range(a, b + 1))
            jobs.append(dict(tag="%s_%s_f%03d-%03d" % (r["clip"].replace(gid + "_", ""), r["arm"], e["f0"], e["f1"]), clip=r["clip"], arm=r["arm"],
                             frames=fr, t=[f / 60.0 for f in fr], ev=e))
    if jobs:
        json.dump(jobs, open("%s/%s_jobs.json" % (OUT, gid), "w"), indent=1)
        n = sum(len(j["frames"]) for j in jobs); tot += n
        print(gid, len(jobs), "strips", n, "frames")
print("total frames", tot)
