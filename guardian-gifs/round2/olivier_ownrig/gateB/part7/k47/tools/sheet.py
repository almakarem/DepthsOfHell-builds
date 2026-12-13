import sys
from PIL import Image, ImageDraw
# sheet.py out cols scale img1 img2 ... (labels = file stem)
out, cols, sc = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]); fs = sys.argv[4:]
ims = [Image.open(f).convert("RGB") for f in fs]
w, h = int(ims[0].width * sc), int(ims[0].height * sc)
rows = (len(ims) + cols - 1) // cols; S = Image.new("RGB", (w * cols, h * rows), (0, 0, 0))
for i, (im, f) in enumerate(zip(ims, fs)):
    im = im.resize((w, h)); d = ImageDraw.Draw(im); d.text((4, 4), f.replace("\\", "/").split("/")[-1], fill=(255, 255, 0)); S.paste(im, ((i % cols) * w, (i // cols) * h))
S.save(out, quality=88)
