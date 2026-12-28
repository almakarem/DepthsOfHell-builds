import re,sys,collections
rx=re.compile(r"SPIKE f=(\d+) clip=(\S*) toe=(\S+) v=([\d.]+) m/s yaw_d=(-?[\d.]+) deg/frame root_d=([\d.]+) m/frame toe_in_body=([\d.]+) m/s playhead ([\d.]+)->([\d.]+)(.*)")
for nm in sys.argv[1:]:
    rows=[]
    for l in open(f"E:/doh_work/c5/c5boss2/takes/k5/game_{nm}.events.txt",encoding="utf-8",errors="replace"):
        m=rx.match(l)
        if m: rows.append((int(m[1]),m[2],m[3],float(m[4]),abs(float(m[5])),float(m[6]),float(m[7]),float(m[8]),float(m[9]),"changed" in m[10]))
    print(f"== {nm}: {len(rows)} spikes")
    cat=collections.Counter()
    for r in rows:
        f,clip,toe,v,yd,rd,lb,a0,a1,ch=r
        if ch or a1<a0-1e-3: c="clip change/loop"
        elif yd>15: c="yaw>15/frame"
        elif lb>0.6*v: c="toe moves in body (clip)"
        elif rd*60>0.5*v: c="root moves (body slide)"
        elif yd>3: c="yaw 3-15/frame"
        else: c="other"
        cat[c]+=1
    for k,n in cat.most_common(): print(f"  {k}: {n}")
    big=[r for r in rows if r[3]>10]
    print(f"  spikes >10 m/s: {len(big)}; of them yaw>15: {sum(1 for r in big if r[4]>15)}, toe_in_body>0.6v: {sum(1 for r in big if r[6]>0.6*r[3])}, clipchange: {sum(1 for r in big if r[9])}")
    yds=sorted(r[4] for r in rows); print(f"  yaw_d at spikes: median {yds[len(yds)//2]:.1f}, max {yds[-1]:.1f} deg/frame; >15: {sum(1 for y in yds if y>15)}")
    for r in sorted(rows,key=lambda r:-r[3])[:6]: print("   top",r)
