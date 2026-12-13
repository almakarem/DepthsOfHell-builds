# secimg.py out.jpg name1 name2 ... : cross-sections of the right arm (and left mirrored) for each mesh npz
import numpy as np, cv2, sys
from sec import load, slice_, metrics, J, mir
out=sys.argv[1]; names=sys.argv[2:]
H=[('upperarm',t) for t in (0.3,0.5,0.65,0.8)]+[('forearm',t) for t in (0.2,0.4,0.6,0.8)]
LB={'upperarm':('sh','el',0.15),'forearm':('el','wr',0.12)}
S=220; rows=[]
for nm in names:
    T,_=load(nm); tiles=[]
    for limb,t in H:
        a,b,R=LB[limb]; img=np.full((S,S,3),24,np.uint8)
        cv2.circle(img,(S//2,S//2),int(0.05/(2*R)*S),(60,60,60),1)
        res=[]
        for side,colr in (('l',(255,170,60)),('r',(60,220,255))):
            A=mir(J[a],side); B=mir(J[b],side); n=B-A; c=A+n*t
            S2,_=slice_(T,c,n,R); m,_=metrics(S2,R); res.append((side,m))
            if side=='l' and len(S2): S2=S2*[-1,1]
            for p,q in S2:
                pa=((p+R)/(2*R)*S).astype(int); qa=((q+R)/(2*R)*S).astype(int)
                cv2.line(img,(int(pa[0]),S-int(pa[1])),(int(qa[0]),S-int(qa[1])),colr,2 if side=='r' else 1)
        cv2.putText(img,f'{limb} {t:.2f}',(4,14),0,0.42,(230,230,230),1)
        for k,(side,m) in enumerate(res):
            cv2.putText(img,f"{side.upper()} closed {m['enc']:.0f} cov {int(m['cov']*100)}%",(4,S-24+k*14),0,0.38,(60,220,255) if side=='r' else (255,170,60),1)
        tiles.append(img)
    row=np.concatenate(tiles,1); bar=np.full((26,row.shape[1],3),40,np.uint8); cv2.putText(bar,nm.upper(),(6,19),0,0.6,(255,255,255),2)
    rows.append(np.concatenate([bar,row],0))
hd=np.full((44,rows[0].shape[1],3),15,np.uint8)
cv2.putText(hd,'Cross-sections perpendicular to the bone (YELLOW thick = RIGHT sword arm, BLUE thin = LEFT mirrored, drawn under it). closed = enclosed area cm2, cov = angular coverage',(6,18),0,0.48,(80,200,255),1)
cv2.putText(hd,'upper arm t = shoulder->elbow, forearm t = elbow->wrist. Grey ring = 5 cm radius. Open C-shapes = a shell with one side missing.',(6,36),0,0.48,(200,200,200),1)
cv2.imwrite(out,np.concatenate([hd]+rows,0),[cv2.IMWRITE_JPEG_QUALITY,90])
