# cmp.py <old_cu> <new_cu> <outdir> <spec> : before|after sheets per clip (game, game-facing-camera, side)
import sys, os, glob, re
from PIL import Image, ImageDraw
OLD, NEW, OUT, SPEC = sys.argv[1:5]
os.makedirs(OUT, exist_ok=True)
V = ["game", "gfront", "side"]; LAB = {"game": "game cam (45)", "gfront": "game cam, facing it", "side": "his right side"}
T = 300
for part in SPEC.split(";"):
    nm, frs = part.split(":")
    files = sorted(glob.glob(os.path.join(NEW, nm + "_f*_game.png")), key=lambda p: int(re.search(r"_f(\d+)_", p).group(1)))
    frames = [int(re.search(r"_f(\d+)_", p).group(1)) for p in files]
    S = Image.new("RGB", (T * 6 + 10, 40 + len(frames) * (T + 18)), (18, 18, 20)); d = ImageDraw.Draw(S)
    d.text((8, 6), "Ravus %s: BEFORE (bake k2, left) | AFTER (round 2, right)   sabre arm close-ups" % nm, fill="white")
    for j, f in enumerate(frames):
        y = 40 + j * (T + 18)
        for i, (src, tag) in enumerate([(OLD, "before"), (NEW, "after")]):
            for k, v in enumerate(V):
                p = os.path.join(src, "%s_f%d_%s.png" % (nm, f, v))
                if not os.path.exists(p): continue
                x = i * (3 * T + 10) + k * T
                S.paste(Image.open(p).convert("RGB").resize((T, T)), (x, y + 18))
                d.text((x + 4, y + 3), "%s f%d %s" % (tag, f, LAB[v]), fill=(255, 220, 0) if tag == "after" else (180, 180, 180))
    S.save(os.path.join(OUT, "cu_%s.jpg" % nm), quality=86)
    print(nm, frames)
