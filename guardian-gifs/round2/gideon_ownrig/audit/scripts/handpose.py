# blender -b -P handpose.py -- in.glb outdir : right gauntlet open / sword fist / shield grip, 6 views, culling off+on
import bpy, sys, os, math, mathutils
argv=sys.argv[sys.argv.index('--')+1:]; src,out=argv; os.makedirs(out,exist_ok=True)
AX=os.environ.get('CURLAX','X'); SG=float(os.environ.get('CURLSIGN','1'))
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=src); sc=bpy.context.scene
for o in list(bpy.data.objects):
    if o.name=='Icosphere': bpy.data.objects.remove(o)
arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]
if arm.animation_data: arm.animation_data_clear()
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera=cam; cam.data.type='ORTHO'; cam.data.ortho_scale=0.36
sc.render.engine='BLENDER_WORKBENCH'; sc.render.resolution_x=380; sc.render.resolution_y=380
sh=sc.display.shading; sh.light='STUDIO'; sh.color_type='TEXTURE'; sh.background_type='VIEWPORT'; sh.background_color=(0.13,0.13,0.15); sc.view_settings.view_transform='Standard'
POSES={'open':(0,0),'fist':(80,45),'grip':(40,25)}
for pn,(fc,tc) in POSES.items():
    for pb in arm.pose.bones: pb.matrix_basis=mathutils.Matrix.Identity(4)
    for pb in arm.pose.bones:
        n=pb.name
        if n.endswith('.r') and n.split('_')[0] in ('index','middle','ring','pinky','thumb') and '_' in n:
            d=math.radians((tc if n.startswith('thumb') else fc)*SG); pb.rotation_mode='XYZ'
            pb.rotation_euler=(d,0,0) if AX=='X' else ((0,0,d) if AX=='Z' else (0,d,0))
    bpy.context.view_layer.update()
    c=arm.matrix_world@arm.pose.bones['hand.r'].tail
    for cull in (0,1):
        sh.show_backface_culling=bool(cull)
        for vn,d in {'front':(0,-1,0),'back':(0,1,0),'outer':(-1,0,0),'inner':(1,0,0),'top':(0,-0.01,1),'bottom':(0,-0.01,-1)}.items():
            d=mathutils.Vector(d).normalized(); cam.location=c+d*3; cam.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler()
            sc.render.filepath=os.path.join(out,f'{pn}_c{cull}_{vn}.png'); bpy.ops.render.render(write_still=True)
print('HP_DONE')
