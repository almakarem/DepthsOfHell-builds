import cv2, numpy as np, sys
d,out,cull=sys.argv[1],sys.argv[2],sys.argv[3]; V=['front','back','outer','inner','top','bottom']; rows=[]
for p in ('open','fist','grip'):
    r=np.concatenate([cv2.imread(f'{d}/{p}_c{cull}_{v}.png') for v in V],1); bar=np.full((26,r.shape[1],3),35,np.uint8)
    cv2.putText(bar,f'{p}  culling {"ON" if cull=="1" else "OFF"}  (front|back|outer|inner|top|bottom)',(6,19),0,0.55,(255,255,255),1); rows.append(np.concatenate([bar,r],0))
cv2.imwrite(out,np.concatenate(rows,0),[cv2.IMWRITE_JPEG_QUALITY,90])
