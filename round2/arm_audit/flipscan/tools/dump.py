import sys, numpy as np, flipscan as FS
gid, an, s, a, b = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
res, fr = FS.scan(gid, "E:/flipscan_work/wt", [an])
m = fr[(an, s)]
ks = [k for k in m if k.startswith("st_")]
print("f    t     in flex   az   " + " ".join("%6s" % k[3:] for k in ks))
for i in range(a, min(b, len(m["t"]))):
    print("%-4d %.3f %d %5.0f %6.0f " % (i, m["t"][i], m["inw"][i], m["flex"][i], m["az"][i]) + " ".join("%6.1f" % m[k][i] for k in ks) + ("  *" if m["flag"][i] else ""))
