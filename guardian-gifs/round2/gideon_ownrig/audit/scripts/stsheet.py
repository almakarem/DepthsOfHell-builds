import cv2, numpy as np, sys
d,out,cull=sys.argv[1],sys.argv[2],sys.argv[3]
P=['rest','bend90','bend130','bend90_tw+30','bend90_tw-30','raise140']; V=['front','outer','inner','back']
rows=[]
for p in P:
    t=[cv2.imread(f'{d}/{p}_c{cull}_{v}.png') for v in V]; r=np.concatenate(t,1); bar=np.full((28,r.shape[1],3),35,np.uint8); cv2.putText(bar,p+'   (front | outer | inner | back)',(6,20),0,0.6,(255,255,255),2); rows.append(np.concatenate([bar,r],0))
cv2.imwrite(out,np.concatenate(rows,0),[cv2.IMWRITE_JPEG_QUALITY,88])
