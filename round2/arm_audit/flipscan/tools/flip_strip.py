"""flip_strip.py GID: every-frame strips from flip_rend.py's renders -> E:/flipscan_work/pub/flipscan/<gid>/<tag>.jpg
Columns = consecutive 60 fps frames (every frame, none skipped). Rows per band:
  GAME az facing   the game camera (pitch 38, ortho 8/scale, 1080 px = in-game pixels at 1080p), cropped around the
                   whole Guardian + the arm's prop, shown x2 NEAREST (native pixels, enlarged)
  GAME 45 arm side the same, 45 deg toward the arm
  close-up         from the game camera direction (480 px render, fixed box around the arm over the strip)
Header per column: frame, the world step INTO that frame (chest frame, deg/60 fps frame) of upper arm / forearm / hand /
prop line, and the elbow az; red border = flagged frame (>45, or >30 outside strike windows), yellow = strike window."""
import json
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

GID = sys.argv[1]
RD = "E:/flipscan_work/rend/" + GID
OD = "E:/flipscan_work/pub/flipscan/" + GID
os.makedirs(OD, exist_ok=True)
F = lambda n: ImageFont.truetype("C:/Windows/Fonts/consola.ttf", n)  # noqa: E731
FB = lambda n: ImageFont.truetype("C:/Windows/Fonts/consolab.ttf", n)  # noqa: E731
Z = np.load("E:/flipscan_work/out/%s_flipframes.npz" % GID)
jobs = json.load(open("%s/%s_jobs.json" % (sys.argv[2] if len(sys.argv) > 2 else "E:/flipscan_work/jobs", GID)))
PER = 11
out = []
for j in jobs:
    tag, clip, s, fr, ev = j["tag"], j["clip"], j["arm"], j["frames"], j["ev"]
    meta = json.load(open("%s/%s.json" % (RD, tag)))
    m = {k: Z["%s|%s|%s" % (clip, s, k)] for k in ("st_upper", "st_fore", "st_hand", "st_prop", "st_az", "az", "flex", "flag", "inw")
         if "%s|%s|%s" % (clip, s, k) in Z.files}
    # per-frame crop anchored on the hips' pixel (the body stays put in the panel, the arm moves), extents = the
    # largest reach over the strip of the body points and the arm's prop from the hips
    crops = {}
    for vn in ("gF", "gS"):
        ext = [0, 0, 0, 0]   # left, right, up, down from the hips
        hips = {}
        for k in fr:
            P = meta["frames"][str(k)][vn]
            hx, hy = P["hips"][0] * 1080, (1 - P["hips"][1]) * 1080
            hips[k] = (hx, hy)
            for key, v in P.items():
                if key in ("shoulder", "elbow", "hand", "hand_tip", "head", "hips", "foot_l", "foot_r") or key.startswith("p"):
                    x, y = v[0] * 1080 - hx, (1 - v[1]) * 1080 - hy
                    ext = [max(ext[0], -x), max(ext[1], x), max(ext[2], -y), max(ext[3], y)]
        ext = [int(ext[0] + 30), int(ext[1] + 30), int(ext[2] + 48), int(ext[3] + 16)]
        crops[vn] = {k: (int(hips[k][0]) - ext[0], int(hips[k][1]) - ext[2], int(hips[k][0]) + ext[1], int(hips[k][1]) + ext[3]) for k in fr}
    k2 = {vn: 2 for vn in crops}
    cw = max((c[fr[0]][2] - c[fr[0]][0]) * k2[vn] for vn, c in crops.items())
    cw = max(cw, 230)
    rows_h = [(crops[vn][fr[0]][3] - crops[vn][fr[0]][1]) * k2[vn] for vn in ("gF", "gS")] + [cw]
    HD = 58
    nb = (len(fr) + PER - 1) // PER
    ncol = min(PER, len(fr))
    band_h = HD + sum(rows_h) + 3 * 22
    W = ncol * (cw + 6) + 6
    TOP = 96
    S = Image.new("RGB", (W, TOP + nb * band_h + 34), (18, 16, 20))
    d = ImageDraw.Draw(S)
    per = " ".join("%s %.0f@f%d" % (k, v[0], v[1]) for k, v in ev["per"].items())
    d.text((8, 6), "%s  %s  arm %s  frames f%d-f%d (every 60 fps frame)  %s: jump f%d %s %.0f deg/frame, reverts %s, %d flagged" % (
        GID, clip, s.upper(), fr[0], fr[-1], ev["cls"], ev["f"], ev["bone"], ev["step"],
        ("in %d frame(s)" % ev["revert"]) if ev["revert"] else "no", ev["nflag"]), fill=(255, 255, 255), font=FB(22))
    d.text((8, 36), "event max: " + per + "   (world steps in the chest frame; az = elbow pole about the upper arm)", fill=(230, 230, 160), font=F(17))
    d.text((8, 62), "rows: GAME CAMERA facing (38 deg, z8, 1080p pixels x%d NEAREST) | GAME CAMERA 45 deg arm side (x%d) | close-up, game camera direction" % (
        k2["gF"], k2["gS"]), fill=(170, 170, 170), font=F(17))
    for i, k in enumerate(fr):
        b, c = divmod(i, PER)
        x = 6 + c * (cw + 6)
        y = TOP + b * band_h
        fl = bool(m["flag"][k]); inw = bool(m["inw"][k])
        col = (255, 70, 60) if fl else (255, 220, 80) if inw else (90, 90, 90)
        d.rectangle([x - 3, y - 3, x + cw + 2, y + band_h - 8], outline=col, width=3)
        d.text((x + 2, y), "f%d%s%s" % (k, "  JUMP" if k == ev["f"] else "", "  strike" if inw else ""), fill=(255, 255, 255), font=FB(17))
        d.text((x + 2, y + 19), "up %.0f fo %.0f ha %.0f" % (m["st_upper"][k], m["st_fore"][k], m["st_hand"][k]), fill=(255, 200, 200) if fl else (220, 220, 220), font=F(15))
        d.text((x + 2, y + 37), ("prop %.0f " % m["st_prop"][k] if "st_prop" in m else "") + "az %.0f flex %.0f" % (m["az"][k], m["flex"][k]),
               fill=(220, 220, 220), font=F(15))
        yy = y + HD
        for vn in ("gF", "gS"):
            im = Image.open("%s/%s.f%03d.%s.png" % (RD, tag, k, vn)).convert("RGB").crop(crops[vn][k])
            im = im.resize((im.width * k2[vn], im.height * k2[vn]), Image.NEAREST)
            S.paste(im, (x, yy))
            yy += im.height + 22
        im = Image.open("%s/%s.f%03d.cu.png" % (RD, tag, k)).convert("RGB").resize((cw, cw), Image.LANCZOS)
        S.paste(im, (x, yy))
    d.text((8, S.height - 28), "red border: flagged frame (>45 deg/frame, or >30 outside strike windows)  yellow: strike window  JUMP: largest step of the event",
           fill=(170, 170, 170), font=F(16))
    p = "%s/%s_%s.jpg" % (OD, GID, tag)
    S.save(p, quality=86)
    out.append(p)
    print(p, S.size)
