import numpy as np, json, sys
W=sys.argv[1]
d=np.load(W+"/mesh.npz",allow_pickle=True); a=np.load(W+"/an.npz",allow_pickle=True)
bones=json.loads(str(d["bones"])); V0=d["V0"]; Tg=a["Tg0"]; miss=a["miss0"]
P=V0[Tg]; C=P.mean(1); area=np.linalg.norm(np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]),axis=1)/2
for S in "rl":
    E=np.array(bones["lowerarm."+S][0]); Wr=np.array(bones["wrist."+S][0]); Sh=np.array(bones["upperarm."+S][0]); H=np.array(bones["hand."+S][0])
    print(S,"shoulder",Sh.round(3),"elbow",E.round(3),"wrist",Wr.round(3),"hand",H.round(3), "forearm len", round(float(np.linalg.norm(Wr-E)),3))
    af=(Wr-E)/np.linalg.norm(Wr-E); u=(C-E)@af/np.linalg.norm(Wr-E)
    side=(C[:,0]>0) if S=="l" else (C[:,0]<0)
    r=np.linalg.norm((C-E)-np.outer((C-E)@af,af),axis=1)
    m=miss&side
    h,_=np.histogram(u[m],bins=[-0.75,-0.5,-0.25,0,0.25,0.5,0.75,1.0,1.25,1.5],weights=area[m]*1e4)
    print("  removed cm2 by u (elbow=0,wrist=1) bins -0.75..1.5 step .25:",h.round(1))
    mm=m&(u<1)&(u>-0.75); print("  above-wrist removed: radius from forearm axis cm p10/50/90", np.percentile(r[mm]*100,[10,50,90]).round(1) if mm.any() else None)
