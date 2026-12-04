import json, os
from PIL import Image, ImageDraw
D = json.load(open("a7out/states.json"))
O = "gateA7_r140/item2_stretch"; os.makedirs(O, exist_ok=True)
T = 700
def dashed(dr, a, b, fill, w, n=10):
    for k in range(n):
        if k % 2: continue
        t0, t1 = k / n, (k + 1) / n
        dr.line([a[0] + (b[0]-a[0])*t0, a[1] + (b[1]-a[1])*t0, a[0] + (b[0]-a[0])*t1, a[1] + (b[1]-a[1])*t1], fill=fill, width=w)
for s in D["states"]:
    if s["tag"] == "rest": continue
    seen = set(); edges = []
    for e in s["edges"]:
        k = tuple(sorted((tuple(e["rest"][0]), tuple(e["rest"][1]))))
        if k in seen: continue
        seen.add(k); edges.append(e)
    W = Image.new("RGB", (3 * T, 3 * T + 70), (20, 20, 22)); dr = ImageDraw.Draw(W)
    dr.text((8, 6), "Lilith r140 (build r144.glb = assets lilith_tripo.glb), clips lilith_clips.glb (lilith-clips fdb49c3) | %s" % s["label"], fill="white")
    dr.text((8, 22), "whole-mesh max edge x%.1f; within 22 cm of the right shoulder joint: %d edges > x2.2, %d > x5 | %d distinct worst edges marked (of the top 10; seam duplicates merged)" %
            (s["max_all"], s["edges_near_over_2.2"], s["edges_near_over_5"], len(edges)), fill="lightgray")
    dr.text((8, 38), "columns: gate framing (upperarm.r head, ortho 0.85; yellow box = the 3x window) | 3x (ortho 0.283, rendered natively, back faces culled) | the same 3x with the worst edges:", fill="lightgray")
    dr.text((8, 54), "solid red = the edge faces the camera (seen); dashed pink = a front-facing surface lies between it and the camera (hidden in this view); numbers = stretch ratio", fill="lightgray")
    for j, v in enumerate(("back", "side", "game")):
        y = 70 + j * T
        im1 = Image.open("a7out/%s_%s_1x.png" % (s["tag"], v)).convert("RGB")
        d1 = ImageDraw.Draw(im1); b = s["frames"]["%s_1x" % v]["box_3x"]; d1.rectangle(b, outline="yellow", width=2)
        im3 = Image.open("a7out/%s_%s_3x.png" % (s["tag"], v)).convert("RGB")
        im3.save("%s/%s_%s_3x.png" % (O, s["tag"], v))
        imm = im3.copy(); dm = ImageDraw.Draw(imm)
        for e in sorted(edges, key=lambda e: e["visible"][v]):
            a, bb = e["px"]["%s_3x" % v]
            if e["visible"][v]:
                dm.line(a + bb, fill=(255, 0, 0), width=4)
            else:
                dashed(dm, a, bb, (255, 120, 170), 2)
            dm.text(((a[0] + bb[0]) / 2 + 6, (a[1] + bb[1]) / 2 - 6), "x%.1f" % e["ratio"], fill=(255, 60, 60) if e["visible"][v] else (255, 150, 190))
        imm.save("%s/%s_%s_3x_marked.png" % (O, s["tag"], v))
        for i, (im, lab) in enumerate(((im1, "gate framing"), (im3, "3x"), (imm, "3x, worst edges"))):
            W.paste(im, (i * T, y)); dr.text((i * T + 6, y + 6), "%s | %s | %s" % (s["tag"], v if v != "side" else "side (her right)", lab), fill="yellow")
    W.save("%s/sheet_%s.jpg" % (O, s["tag"]), quality=90)
    print(s["tag"], [(e["ratio"], e["visible"]) for e in edges])
