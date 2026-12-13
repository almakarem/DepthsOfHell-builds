import sys,subprocess,glob,os
from PIL import Image,ImageDraw
FF="C:/Users/TheAMSA/Documents/Projects/doh-video-kit/.venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe"
mp4,t0,t1,box,scale,cols,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),[int(v) for v in sys.argv[4].split(',')],float(sys.argv[5]),int(sys.argv[6]),sys.argv[7]
tmp=out+"_tmp"; os.makedirs(tmp,exist_ok=True)
for f in glob.glob(tmp+"/*.png"): os.remove(f)
subprocess.run([FF,"-loglevel","error","-y","-ss",str(t0),"-i",mp4,"-t",str(t1-t0),"-vf","fps=%s"%(sys.argv[8] if len(sys.argv)>8 else "60"),tmp+"/f_%03d.png"],check=True)
fs=sorted(glob.glob(tmp+"/*.png"))
ims=[]
for i,f in enumerate(fs):
    im=Image.open(f).crop(box); im=im.resize((int(im.width*scale),int(im.height*scale)),Image.LANCZOS)
    d=ImageDraw.Draw(im); d.rectangle([0,0,70,16],fill=(0,0,0)); d.text((3,2),"%.3f"%(t0+i/float(sys.argv[8] if len(sys.argv)>8 else 60)),fill=(255,255,0)); ims.append(im)
w,h=ims[0].size; rows=(len(ims)+cols-1)//cols
S=Image.new("RGB",(w*cols,h*rows))
for i,im in enumerate(ims): S.paste(im,((i%cols)*w,(i//cols)*h))
S.save(out); print(len(ims),S.size)
