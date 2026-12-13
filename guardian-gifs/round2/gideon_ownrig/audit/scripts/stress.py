# blender -b -P stress.py -- in.glb outdir : arm stress poses (bend / twist / raise), right arm isolated, culling OFF+ON
import bpy, sys, os, math, mathutils, bmesh
argv=sys.argv[sys.argv.index('--')+1:]; src,out=argv; os.makedirs(out,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=src)
sc=bpy.context.scene
for o in list(bpy.data.objects):
    if o.name=='Icosphere': bpy.data.objects.remove(o)
arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]; me_o=[o for o in bpy.data.objects if o.type=='MESH'][0]
arm.animation_data_clear() if arm.animation_data else None
me=me_o.data; bm=bmesh.new(); bm.from_mesh(me)
dead=[f for f in bm.faces if not (f.calc_center_median().x<-0.20 and 0.9<f.calc_center_median().z<2.0)]
bmesh.ops.delete(bm,geom=dead,context='FACES'); bm.to_mesh(me); bm.free()
def rot_world(bn,axis,deg):
    pb=arm.pose.bones[bn]; bpy.context.view_layer.update()
    M=arm.matrix_world@pb.matrix; head=M.translation.copy()
    R=mathutils.Matrix.Translation(head)@mathutils.Matrix.Rotation(math.radians(deg),4,axis)@mathutils.Matrix.Translation(-head)
    pb.matrix=arm.matrix_world.inverted()@(R@M); bpy.context.view_layer.update()
def bone_axis(bn):
    pb=arm.pose.bones[bn]; M=arm.matrix_world@pb.matrix; return (M.to_3x3()@mathutils.Vector((0,1,0))).normalized()
POSES={
 'rest':[],
 'bend90':[('lowerarm.r','X',90)],
 'bend130':[('lowerarm.r','X',130)],
 'bend90_tw+30':[('lowerarm.r','X',90),('TW',None,30)],
 'bend90_tw-30':[('lowerarm.r','X',90),('TW',None,-30)],
 'raise140':[('upperarm.r','RAISE',140),('lowerarm.r','X',30)],
}
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera=cam
cam.data.type='ORTHO'; cam.data.ortho_scale=1.3
sc.render.engine='BLENDER_WORKBENCH'; sc.render.resolution_x=420; sc.render.resolution_y=480
sh=sc.display.shading; sh.light='STUDIO'; sh.color_type='TEXTURE'; sh.background_type='VIEWPORT'; sh.background_color=(0.13,0.13,0.15)
sc.view_settings.view_transform='Standard'
for pn,ops in POSES.items():
    for pb in arm.pose.bones: pb.matrix_basis=mathutils.Matrix.Identity(4)
    bpy.context.view_layer.update()
    for bn,ax,deg in ops:
        if bn=='TW':
            # twist the forearm skin: forearm_tw.r and wrist.r about the forearm line (the clips' roll path)
            a=bone_axis('lowerarm.r'); rot_world('forearm_tw.r',a,deg*0.6); rot_world('wrist.r',a,deg)
        elif ax=='X':
            # elbow flex: about the lowerarm's local X (the rig's hinge), forward
            pb=arm.pose.bones[bn]; pb.rotation_mode='XYZ'; pb.rotation_euler=(math.radians(deg),0,0); bpy.context.view_layer.update()
        elif ax=='RAISE':
            rot_world(bn,mathutils.Vector((0,-1,0)),-deg)   # abduct out to his right (about the forward axis)
    # camera on the elbow
    el=(arm.matrix_world@arm.pose.bones['lowerarm.r'].head)
    for cull in (0,1):
        sh.show_backface_culling=bool(cull)
        for vn,d in {'front':(0,-1,0),'outer':(-1,0,0),'inner':(1,0,0.0),'back':(0,1,0)}.items():
            d=mathutils.Vector(d).normalized(); cam.location=el+d*4; cam.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler()
            sc.render.filepath=os.path.join(out,f'{pn}_c{cull}_{vn}.png'); bpy.ops.render.render(write_still=True)
print('STRESS_DONE')
