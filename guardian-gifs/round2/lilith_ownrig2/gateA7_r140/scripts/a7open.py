import json, os
from PIL import Image, ImageDraw, ImageOps, ImageEnhance
D = json.load(open("a7out/states.json"))
O = "gateA7_r140/item3_outline"; os.makedirs(O, exist_ok=True)
T = 700
st = D["states"]
W = Image.new("RGB", (3 * T, len(st) * T + 54), (20, 20, 22)); dr = ImageDraw.Draw(W)
dr.text((8, 6), "Lilith r140 (build r144.glb = assets lilith_tripo.glb), clips lilith_clips.glb (lilith-clips fdb49c3) | the old right 'opening', side view (camera on her right), 3x", fill="white")
dr.text((8, 22), "columns: gate framing (upperarm.r head, ortho 0.85; cyan box = the 3x window, fixed to the chest 11 cm under the shoulder joint) | 3x (ortho 0.283, rendered natively) | the same 3x with contrast x2.5 and", fill="lightgray")
dr.text((8, 38), "brightness x1.6 (a display aid only, to make purple-on-purple edges findable; judge with the middle column)", fill="lightgray")
for j, s in enumerate(st):
    y = 54 + j * T
    im1 = Image.open("a7out/%s_side_1x.png" % s["tag"]).convert("RGB")
    ImageDraw.Draw(im1).rectangle(s["frames"]["side_1x"]["box_open3x"], outline="cyan", width=2)
    im3 = Image.open("a7out/%s_side_open3x.png" % s["tag"]).convert("RGB")
    im3.save("%s/%s_side_3x.png" % (O, s["tag"]))
    ce = ImageEnhance.Brightness(ImageEnhance.Contrast(im3).enhance(2.5)).enhance(1.6)
    ce.save("%s/%s_side_3x_contrast.png" % (O, s["tag"]))
    for i, (im, lab) in enumerate(((im1, "gate framing"), (im3, "3x"), (ce, "3x, contrast aid"))):
        W.paste(im, (i * T, y)); dr.text((i * T + 6, y + 6), "%s | side (her right) | %s" % (s["label"], lab), fill="yellow")
W.save("%s/sheet_outline_side.jpg" % O, quality=90)
W.resize((W.width // 3, W.height // 3)).save("tmp_open_small.png")
