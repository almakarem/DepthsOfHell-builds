# wrender.py -- '<list of poses json [[sw,dp,ro,fn,hs,hb,tilt],...]>' <out.jpg> : static run-lean wing poses rendered
# (workbench, textured, double-sided) at the game pitch from yaw 0, 45, 70, 90, -70, 180 (behind); one row a pose
import sys, os, json, math
sys.path.insert(0, "C:/Users/TheAMSA/Documents/Projects/DoH_rigs_ar/tools/character_fit")
sys.path.append(os.environ["DOH_PIL"])
from gmoves import *
from PIL import Image, ImageDraw
A = sys.argv[sys.argv.index("--") + 1:]
POSES = json.loads(A[0]); OUT = A[1]; TILE = 300
P, B = load("aria")
rig = P.rig
sc = bpy.context.scene
sc.render.engine = "BLENDER_WORKBENCH"; sc.display.shading.light = "STUDIO"; sc.display.shading.color_type = "TEXTURE"
sc.view_settings.exposure = 0.4; sc.display.shading.show_backface_culling = False
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = "ORTHO"; cam.data.clip_end = 40; cam.data.ortho_scale = 2.8
sc.render.resolution_x = sc.render.resolution_y = TILE
YAWS = [0, 45, 70, 90, -70, 180]
page = Image.new("RGB", (len(YAWS) * TILE, len(POSES) * TILE + 30), (20, 20, 22)); dr = ImageDraw.Draw(page)
dr.text((8, 8), "static run-lean wing poses: sw dp ro fn hs hb tilt; game pitch 38, yaws " + str(YAWS), fill="white")
for j, prm in enumerate(POSES):
    sw, dp, ro, fn, hs, hb = prm[:6]; tilt = prm[6] if len(prm) > 6 else 0
    P.rest(); stand(P, B, drop=0.09, lean=16)
    f = Frame(P, B)
    for s_ in "lr":
        sx = 1.0 if s_ == "l" else -1.0
        P.turn("wing." + s_, f.R @ V(0, 0, 1), sw * sx)
        P.turn("wing." + s_, f.R @ V(1, 0, 0), dp)
        if ro: P.twist("wing." + s_, ro * sx)
        if tilt: P.turn("wing." + s_, f.R @ V(0, 1, 0), tilt * sx)
        m_ = P.pb["wing_hand." + s_].matrix.to_3x3().normalized()
        if fn: P.turn("wing_hand." + s_, m_.col[2], fn * sx)
        if hs: P.turn("wing_hand." + s_, f.R @ V(0, 0, 1), hs * sx)
        if hb:
            m_ = P.pb["wing_hand." + s_].matrix.to_3x3().normalized(); P.turn("wing_hand." + s_, m_.col[0], hb)
    bpy.context.view_layer.update()
    c_ = rig.matrix_world @ P.pb["hips"].head + Vector((0, 0.15, 0.1))
    for i, yw in enumerate(YAWS):
        d = (Matrix.Rotation(math.radians(yw), 3, "Z") @ Matrix.Rotation(math.radians(-38), 3, "X") @ Vector((0, 1, 0))).normalized()
        cam.location = c_ - d * 8; cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
        p = os.path.join(os.path.dirname(OUT), "_t.png"); sc.render.filepath = p
        bpy.ops.render.render(write_still=True)
        page.paste(Image.open(p).convert("RGB"), (i * TILE, 30 + j * TILE))
        dr.text((i * TILE + 4, 34 + j * TILE), "%s yaw %d" % (prm, yw), fill="yellow")
page.save(OUT, quality=88); print("WR", OUT)
