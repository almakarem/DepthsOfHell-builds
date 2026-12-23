"""take_vid.py TAKEDIR OUTDIR : the in-game throw take, A (shipped, TAKEDIR/A) vs D (TAKEDIR/D), from throw_take.tscn's frames.
OUTDIR/throw_r_ingame_A_vs_D.mp4 (60 fps, real time) and _slow.mp4 (15 fps): each frame A game | D game over A close | D close.
OUTDIR/throw_r_ingame_close_f46-60.jpg and _game_f46-60.jpg: strips, A top, D bottom (f046..f056, the strike f056r, f057..f060)."""
import sys, os, subprocess
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
TK, OUT = sys.argv[1:3]; os.makedirs(OUT, exist_ok=True)
F = ImageFont.truetype("C:/Windows/Fonts/consola.ttf", 26); FS = ImageFont.truetype("C:/Windows/Fonts/consola.ttf", 20)
tags = sorted(t[2:-4] for t in os.listdir(TK + "/D") if t.startswith("g_"))
tags = [t for t in tags if os.path.exists("%s/A/g_%s.png" % (TK, t))]
def lab(t): return ("f56.4 STRIKE (the hammer thrown)" if t.endswith("r") else "f%d" % int(t[1:]))
GC = tuple(int(x) for x in os.environ.get("GCROP", "240,100,960,820").split(","))   # the game view cropped round him
def im(v, k, t, s):
    I = Image.open("%s/%s/%s_%s.png" % (TK, v, k, t)).convert("RGB")
    if k == "g": I = I.crop(GC)
    return I.resize((s, s), Image.LANCZOS)
T = 540; frames = []
for t in tags:
    S = Image.new("RGB", (2 * T + 10, 2 * T + 10 + 76), (18, 16, 20)); d = ImageDraw.Draw(S)
    d.text((8, 6), "A shipped (source wind-up)", fill=(255, 140, 120), font=F); d.text((T + 18, 6), "D (re-authored wind-up)", fill=(140, 255, 150), font=F)
    d.text((8, 40), "throw R in game, " + lab(t), fill=(255, 255, 255), font=F)
    S.paste(im("A", "g", t, T), (0, 76)); S.paste(im("D", "g", t, T), (T + 10, 76))
    S.paste(im("A", "c", t, T), (0, T + 86)); S.paste(im("D", "c", t, T), (T + 10, T + 86))
    p = "%s/_f_%s.png" % (OUT, t); S.save(p); frames.append(p)
lst = OUT + "/_list.txt"
with open(lst, "w") as fh:
    for p in frames: fh.write("file '%s'\nduration %f\n" % (p.replace("\\", "/"), 1 / 60))
for nm, r in (("", 60), ("_slow", 15)):
    with open(lst, "w") as fh:
        for p in frames: fh.write("file '%s'\nduration %f\n" % (p.replace("\\", "/"), 1.0 / r))
        fh.write("file '%s'\n" % frames[-1].replace("\\", "/"))
    o = "%s/throw_r_ingame_A_vs_D%s.mp4" % (OUT, nm)
    subprocess.run([FF, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-vf", "fps=%d,format=yuv420p" % r, "-c:v", "libx264", "-crf", "20", o], check=True)
    print("VID", o)
want = [t for t in tags if t.endswith("r") or int(os.environ.get("SF0", "46")) <= int(t[1:4]) <= int(os.environ.get("SF1", "60"))]
for k, s, nm in (("c", 300, "close"), ("g", 300, "game")):
    S = Image.new("RGB", (len(want) * (s + 4) + 70, 2 * (s + 30) + 10), (18, 16, 20)); d = ImageDraw.Draw(S)
    for i, t in enumerate(want):
        x = 70 + i * (s + 4)
        for j, v in enumerate("AD"):
            y = 10 + j * (s + 30); d.text((x + 4, y), lab(t).split(" (")[0], fill=(255, 255, 255), font=FS)
            S.paste(im(v, k, t, s), (x, y + 24))
    d.text((6, 10 + s // 2), "A", fill=(255, 140, 120), font=F); d.text((6, 40 + s + s // 2), "D", fill=(140, 255, 150), font=F)
    o = "%s/throw_r_ingame_%s_f%s-%s.jpg" % (OUT, nm, os.environ.get("SF0", "46"), os.environ.get("SF1", "60")); S.save(o, quality=88); print("STRIP", o, S.size)
for p in frames: os.remove(p)
os.remove(lst)
