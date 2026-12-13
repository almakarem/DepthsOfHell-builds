import sys,glob,os
from PIL import Image,ImageDraw
d,pat,cols,sc,out=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),sys.argv[5]
crop=[int(v) for v in sys.argv[6].split(',')] if len(sys.argv)>6 else None
fs=sorted(glob.glob(os.path.join(d,pat)))
ims=[]
for f in fs:
    im=Image.open(f).convert("RGB")
    if crop: im=im.crop(crop)
    im=im.resize((int(im.width*sc),int(im.height*sc)),Image.LANCZOS)
    dr=ImageDraw.Draw(im); dr.rectangle([0,0,90,14],fill=0); dr.text((2,1),os.path.basename(f)[3:-4].replace('olivier_',''),fill=(255,255,0)); ims.append(im)
w,h=ims[0].size; r=(len(ims)+cols-1)//cols
S=Image.new("RGB",(w*cols,h*r))
for i,im in enumerate(ims): S.paste(im,((i%cols)*w,(i//cols)*h))
S.save(out); print(len(ims),S.size)
