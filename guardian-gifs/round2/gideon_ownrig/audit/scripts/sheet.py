import cv2, numpy as np, sys, os
# sheet.py out.jpg title  rowlabel=dir/mode ...
out,title=sys.argv[1],sys.argv[2]; rows=sys.argv[3:]
V=['front','back','outer','inner','top','bottom']
imgs=[]
for r in rows:
    lab,p=r.rsplit('=',1); tiles=[]
    for v in V:
        im=cv2.imread(f'{p}_{v}.png'); 
        if im is None: im=np.zeros((560,420,3),np.uint8)
        tiles.append(im)
    row=np.concatenate(tiles,1); bar=np.full((34,row.shape[1],3),30,np.uint8)
    cv2.putText(bar,lab,(8,24),0,0.75,(255,255,255),2); imgs.append(np.concatenate([bar,row],0))
W=imgs[0].shape[1]; hd=np.full((60,W,3),20,np.uint8); cv2.putText(hd,title,(8,26),0,0.85,(80,200,255),2)
x=0
for v in V: cv2.putText(hd,v,(x+150,54),0,0.7,(200,200,200),2); x+=imgs[0].shape[1]//6
cv2.imwrite(out,np.concatenate([hd]+imgs,0),[cv2.IMWRITE_JPEG_QUALITY,88])
