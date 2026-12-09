import json, sys
a = json.load(open(sys.argv[1]))["bones"]; b = json.load(open(sys.argv[2]))["bones"]
keys = [k for k in b if any(k.startswith(p) for p in ("hips", "upperleg", "lowerleg", "caps", "combined", "foot"))]
tot = {}
for k in keys:
    A = {p["pose"]: p for p in a.get(k, []) if isinstance(p, dict)}
    for p in b[k]:
        if not isinstance(p, dict): continue
        q = A.get(p["pose"], {})
        sa, sb = q.get("max_stretch", 0), p.get("max_stretch", 0); ea, eb = q.get("edges_bad", 0), p.get("edges_bad", 0)
        flag = "  <<" if (sb > sa + 0.2 or eb > ea) else ""
        print("%-12s %-36s stretch %.1f -> %.1f  bad %3d -> %3d%s" % (k, p["pose"][:36], sa, sb, ea, eb, flag))
