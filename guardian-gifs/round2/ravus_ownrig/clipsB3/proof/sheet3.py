# sheet3.py outdir : per clip, rows = frames; cols = facing camera k2 | k6 | round 3, then round 3 at game 45, game_r, side
import os, glob, re, sys
from PIL import Image, ImageDraw
W = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
COLS = [("old", "gfront", "k2 (round 1) facing cam"), ("k6", "gfront", "k6 (round 2) facing cam"), ("k7", "gfront", "ROUND 3 facing cam"),
        ("k7", "game", "round 3 game 45 (front-left)"), ("k7", "game_r", "round 3 game (front-right)"), ("k7", "side", "round 3 side")]
for clip in ["idle", "walk", "run", "dash", "hit", "roar", "cuts", "phase", "wanted", "nooses", "mist", "wail", "gallows", "count"]:
    frs = sorted({re.search(r"_f(\d+)_", p).group(1) for p in glob.glob(f"{W}/k7/cu/{clip}_f*_gfront.png")}, key=int)
    if not frs: continue
    T = 300; sheet = Image.new("RGB", (T * len(COLS), 24 + T * len(frs)), (30, 30, 30)); d = ImageDraw.Draw(sheet)
    for c, (src, v, lab) in enumerate(COLS):
        d.text((c * T + 6, 6), lab, fill=(255, 230, 120) if "ROUND" in lab else (220, 220, 220))
        for r, f in enumerate(frs):
            p = f"{W}/{src}/cu/{clip}_f{f}_{v}.png"
            if os.path.exists(p): sheet.paste(Image.open(p).convert("RGB").resize((T, T)), (c * T, 24 + r * T))
            else: d.text((c * T + 100, 24 + r * T + 140), "n/a", fill=(120, 120, 120))
            d.text((c * T + 6, 24 + r * T + 4), f"{clip} f{f}", fill=(200, 200, 200))
    sheet.save(f"{OUT}/facing_{clip}.jpg", quality=88); print("SHEET", clip, frs)
