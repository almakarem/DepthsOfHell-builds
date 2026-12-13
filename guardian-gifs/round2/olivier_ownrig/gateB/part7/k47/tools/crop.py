import sys
from PIL import Image, ImageDraw
# crop.py out x0 y0 x1 y1 scale img...  (side by side)
out = sys.argv[1]; x0, y0, x1, y1 = map(int, sys.argv[2:6]); sc = float(sys.argv[6]); fs = sys.argv[7:]
ims = []
for f in fs:
    im = Image.open(f).convert("RGB").crop((x0, y0, x1, y1)); im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
    ImageDraw.Draw(im).text((3, 3), f.replace("\\", "/").split("/")[-1], fill=(255, 255, 0)); ims.append(im)
S = Image.new("RGB", (sum(i.width for i in ims), ims[0].height)); x = 0
for i in ims: S.paste(i, (x, 0)); x += i.width
S.save(out, quality=90)
