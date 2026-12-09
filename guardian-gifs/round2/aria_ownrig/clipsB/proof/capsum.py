import sys, re, collections
pend = []; out = collections.OrderedDict()
for ln in open(sys.argv[1], encoding="utf-8", errors="replace"):
    if ln.startswith("CAPWARN"):
        pend += [x.strip() for x in ln[8:].split(",")]
    m = re.match(r"clip (\S+)", ln)
    if m and pend:
        d = out.setdefault(m.group(1), collections.defaultdict(float))
        for p in pend:
            k, v = re.match(r"(\S+) (\d+)", p).groups(); d[k] = max(d[k], float(v))
        d["_n"] += len(pend); pend = []
for c, d in out.items(): print(c, int(d.pop("_n")), dict(d))
print("TOTAL CAPWARN", sum(1 for l in open(sys.argv[1], encoding="utf-8", errors="replace") if l.startswith("CAPWARN")))
