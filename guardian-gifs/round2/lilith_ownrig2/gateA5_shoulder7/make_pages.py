# p6.py <old.glb> <old gate dir> <new.glb> <new gate dir> <out dir>
# headers come from the builds: the rig tag from the glb's name, the switches from
# the glb's armature extras (gate_switches), or, for a build made before those
# were written, from its build log next to it
import sys, os, json, struct, re
from PIL import Image, ImageDraw
og, od, ng, nd, out = sys.argv[1:6]
os.makedirs(out, exist_ok=True)
T = 700


def build_info(glb):
    tag = os.path.splitext(os.path.basename(glb))[0]
    b = open(glb, "rb").read()
    n = struct.unpack("<I", b[12:16])[0]
    j = json.loads(b[20:20 + n])
    for nd_ in j.get("nodes", []):
        sw = (nd_.get("extras") or {}).get("gate_switches")
        if sw:
            sw = json.loads(sw)
            ud = (sw.get("under_drape") or {}).get("l")
            ut = (sw.get("under_tip") or {}).get("l")
            if ut and not isinstance(ut[0][0], list):
                ut = [ut]
            txt = "%s (%s): under_drape %s, under_tip %s, under_fix %s" % (tag, "LIL_SHORT" if sw.get("LIL_SHORT") else "long",
                                                         "up to %d%% (hang %.2f..%.2f m)" % (round(ud[0] * 100), ud[1], ud[2]) if ud else "off",
                                                         " + ".join("%s r %.3f below z %.2f" % (u[0], u[1], u[2]) for u in ut) if ut else "off",
                                                         "on" if sw.get("under_fix") else "off")
            return tag, txt
    log = os.path.splitext(glb)[0] + ".log"
    m = re.search(r"under drape l: (\d+) sleeve vertices .* up to (\d+)%", open(log).read()) if os.path.exists(log) else None
    tip = re.search(r"under tip: (\d+) of", open(log).read()) if os.path.exists(log) else None
    return tag, "%s (from its build log): under_drape %s, under_tip %s" % (tag, "up to %s%% on %s vertices" % (m.group(2), m.group(1)) if m else "off",
                                                                          "%s faces" % tip.group(1) if tip else "off")


def tile(d, sh, c, r, zoom):
    t = Image.open(os.path.join(d, sh)).convert("RGB").crop((c * T, 40 + r * T, c * T + T, 40 + r * T + T))
    if zoom:
        h = int(T * 0.55 / 0.85 / 2)
        t = t.crop((350 - h, 350 - h, 350 + h, 350 + h)).resize((T, T), Image.LANCZOS)
    return t


(ot, otx), (nt, ntx) = build_info(og), build_info(ng)
P = [("fwd 90", "96_shoulderpage_l.png", 2, False), ("fwd 110", "05_upperarm_l.png", 4, True), ("reading", "96_shoulderpage_l.png", 5, False)]
for lab, sh, c, z in P:
    W = Image.new("RGB", (2 * T, 2 * T + 60), (20, 20, 22)); d = ImageDraw.Draw(W)
    d.text((8, 6), "Lilith, %s, 3x close-up%s. Columns: front, game." % (lab, " (upperarm.l sheet tile, cropped to the shoulder page's 3x)" if z else ""), fill="white")
    d.text((8, 22), "Top: " + otx, fill="white")
    d.text((8, 38), "Bottom: " + ntx, fill="white")
    for k, dd in enumerate((od, nd)):
        for j, r in enumerate((0, 3)):
            W.paste(tile(dd, sh, c, r, z), (j * T, 60 + k * T))
            d.text((j * T + 6, 60 + k * T + 40), "%s | %s | %s" % ((ot, nt)[k], lab, ("front", "game")[j]), fill="yellow")
    W.save(os.path.join(out, "%s.png" % lab.replace(" ", "")), optimize=True)
# the spot under the arm at 3x of the page: fwd 90 front, three builds (EXTRA: an older build and its gate dir)
xg, xd = os.environ["EXTRA"].split("|")
(xt, xtx) = build_info(xg)
W = Image.new("RGB", (3 * T, T + 80), (20, 20, 22)); d = ImageDraw.Draw(W)
d.text((8, 6), "fwd 90 front, the corner under the arm, 3x crop of the 3x tile. Left to right:", fill="white")
for k, tx in enumerate((xtx, otx, ntx)):
    d.text((8, 22 + 16 * k), "%d. %s" % (k + 1, tx), fill="white")
for k, dd in enumerate((xd, od, nd)):
    t = tile(dd, "96_shoulderpage_l.png", 2, 0, False)
    h = 117; cx, cy = 340, 580
    W.paste(t.crop((cx - h, cy - h, cx + h, cy + h)).resize((T, T), Image.LANCZOS), (k * T, 80))
    d.text((k * T + 6, 86), "%s | fwd 90 | front" % ((xt, ot, nt)[k]), fill="yellow")
W.save(os.path.join(out, "spot_under_arm_3x.png"), optimize=True)
print("headers:", otx, "|", ntx)
