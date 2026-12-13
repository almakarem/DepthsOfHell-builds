import glob,os,sys
from PIL import Image, ImageDraw
d,out,a,b=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]); cr=[float(x) for x in sys.argv[5].split(",")]
rows=[]
for y in ("0","45","-45"):
    fs=sorted(f for f in glob.glob(d+"/*.png") if f.endswith("_%s.png"%y))
    sel=[f for f in fs if a<=float(os.path.basename(f).split("_")[-2])<=b]
    for f in sel:
        im=Image.open(f).convert("RGB"); w,h=im.size; im=im.crop((int(cr[0]*w),int(cr[1]*h),int(cr[2]*w),int(cr[3]*h)))
        ImageDraw.Draw(im).text((4,4),"%s y%s"%(os.path.basename(f).split("_")[-2],y),fill=(255,255,0)); rows.append(im)
w,h=rows[0].size; c=int(sys.argv[6]) if len(sys.argv)>6 else 8; S=Image.new("RGB",(w*c,h*((len(rows)+c-1)//c)))
for i,im in enumerate(rows): S.paste(im,((i%c)*w,(i//c)*h))
S.save(out,quality=85); print(S.size,len(rows))
