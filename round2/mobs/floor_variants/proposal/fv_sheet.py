# fv_sheet.py -- <render dir> <out.jpg>: lays fv_mockup.py's renders out as one labelled page (PIL)
import sys, os
from PIL import Image, ImageDraw, ImageFont

D, OUT = sys.argv[1], sys.argv[2]
TILES = [
    ("warrior_c2", "skel_warrior - C2 (2-1 Condemned Cells, also 2-x where he walks)",
     "slate storm-wet bone, darker at the feet; helm + pauldron blued gaol iron | piece: prisoner's iron collar + plate"),
    ("knight_c2", "knight - C2 (2-1 Condemned Cells)",
     "plate storm-blued (skin, leather, rust kept); shield face blued | piece: torn ink-black tabard, pale struck bar"),
    ("cultist_c2", "cultist - C2 (2-2 Archive of Oaths)",
     "blood-red robe re-dyed oak-gall ink (blue-black), hem near black | piece: sealed oath scroll, red wax, at the hip"),
    ("tormentor_c3", "tormentor - C3 (3-1 Sleet Fields)",
     "mud caked to the knees, clothes greyed / grease-dark | piece: MB6 hunter's hood, repainted sodden oilcloth"),
    ("lost_c2", "lost_soul - C2 (2-3 Drowned Cloister)",
     "drowned: cold blue-green skin, wet dark hair, shroud soaking to deep water-teal at the hem | no piece"),
    ("lost_c3", "lost_soul - C3 (3-1 Sleet Fields)",
     "sallow grey-olive skin, shroud caked in umber mire to the waist, ragged tide line | no piece"),
]
im0 = Image.open(os.path.join(D, TILES[0][0] + "_cur_front.png"))
W, H = im0.size
LAB = 62
COLS = 2
GAP = 24
bw = 4 * W
try:
    f1 = ImageFont.truetype("arialbd.ttf", 22)
    f2 = ImageFont.truetype("arial.ttf", 15)
    f3 = ImageFont.truetype("arial.ttf", 14)
    fh = ImageFont.truetype("arialbd.ttf", 30)
except OSError:
    f1 = f2 = f3 = fh = ImageFont.load_default()
HEAD = 92
rows = (len(TILES) + COLS - 1) // COLS
sheet = Image.new("RGB", (COLS * bw + (COLS + 1) * GAP, HEAD + rows * (H + LAB + 26 + GAP) + 40), (34, 34, 38))
d = ImageDraw.Draw(sheet)
d.text((GAP, 16), "Floor variants - proposal mock-up (round2/mobs/floor_variants/proposal)", font=fh, fill=(240, 226, 170))
d.text((GAP, 56), "Real shipped Tripo bodies (tripo-mobs 65562117) + game held list, Idle/Float pose. NOW vs VARIANT, front and game camera "
       "(ortho, pitch 38, yaw 45). Albedo-only paint, nothing emissive. Pieces are crude block-ins. Neutral white key + grey ambient.",
       font=f3, fill=(200, 200, 205))
for i, (vid, title, note) in enumerate(TILES):
    cx = GAP + (i % COLS) * (bw + GAP)
    cy = HEAD + (i // COLS) * (H + LAB + 26 + GAP)
    d.rectangle((cx - 4, cy - 4, cx + bw + 4, cy + LAB + H + 26 + 4), outline=(90, 90, 100))
    d.text((cx + 6, cy + 4), title, font=f1, fill=(255, 236, 160))
    d.text((cx + 6, cy + 36), note, font=f3, fill=(215, 215, 220))
    for k, (state, view) in enumerate((("cur", "front"), ("cur", "game"), ("var", "front"), ("var", "game"))):
        im = Image.open(os.path.join(D, "%s_%s_%s.png" % (vid, state, view))).convert("RGB")
        x = cx + k * W
        sheet.paste(im, (x, cy + LAB))
        lab = ("NOW" if state == "cur" else "VARIANT") + " - " + ("front" if view == "front" else "game cam")
        col = (170, 200, 255) if state == "cur" else (255, 200, 120)
        d.rectangle((x, cy + LAB + H, x + W, cy + LAB + H + 24), fill=(22, 22, 26))
        d.text((x + 8, cy + LAB + H + 4), lab, font=f2, fill=col)
    d.line((cx + 2 * W, cy + LAB, cx + 2 * W, cy + LAB + H + 24), fill=(255, 200, 120), width=3)
sheet.save(OUT, quality=88, optimize=True)
print("SHEET", OUT, sheet.size, os.path.getsize(OUT))
