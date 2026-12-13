# blender -b -P rend.py -- in.glb kind(raw|cur) outdir [gone.npy]
import bpy, sys, numpy as np, math, mathutils, os
argv=sys.argv[sys.argv.index('--')+1:]
src,kind,out=argv[0],argv[1],argv[2]; os.makedirs(out,exist_ok=True)
side=os.environ.get('SIDE','r'); sx=-1 if side=='r' else 1
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=src)
sc=bpy.context.scene
mesh=[o for o in bpy.data.objects if o.type=='MESH' and o.name!='Icosphere']
for o in bpy.data.objects:
    if o.name=='Icosphere': bpy.data.objects.remove(o)
o=mesh[0]
if kind=='raw':
    X=np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)) if '__file__' in dir() else '.', 'xf.npz')) if False else np.load(os.environ['XF'])
    M=mathutils.Matrix([list(X['R'][i])+[X['t'][i]] for i in range(3)]+[[0,0,0,1]])
    o.matrix_world=M@o.matrix_world if o.parent is None else o.matrix_world
    bpy.context.view_layer.update()
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
    bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
else:
    # remove armature modifier effects: rest pose
    for a in bpy.data.objects:
        if a.type=='ARMATURE': a.data.pose_position='REST'
bpy.context.view_layer.update()
me=o.data
# highlight attribute (deleted raw faces red)
gone=os.environ.get('GONE')
if gone:
    g=np.load(gone)
    col=me.color_attributes.new('hl','FLOAT_COLOR','CORNER'); me.color_attributes.active_color=col; me.color_attributes.render_color_index=me.color_attributes.active_color_index
    me.calc_loop_triangles()
    cols=np.tile(np.array([0.75,0.75,0.72,1],np.float32),(len(me.loops),1))
    # GONE: per-vertex flag (merged uid map applied in caller) -> per-polygon mean
    for p in me.polygons:
        if (g[p.index]>0.5 if len(g)==len(me.polygons) else g[list(p.vertices)].mean()>0.5):
            for li in p.loop_indices: cols[li]=(0.9,0.1,0.08,1)
    col.data.foreach_set('color',cols.ravel())
# isolate arm
import bmesh
ISO=os.environ.get('ISO','1')=='1'
if ISO:
    bm=bmesh.new(); bm.from_mesh(me); mw=o.matrix_world
    dead=[f for f in bm.faces if not ((mw@f.calc_center_median()).x*sx>0.20 and 0.95<(mw@f.calc_center_median()).z<1.98)]
    bmesh.ops.delete(bm,geom=dead,context='FACES'); bm.to_mesh(me); bm.free()
C=mathutils.Vector((sx*0.47,0.04,1.47)) if ISO else mathutils.Vector((0,0.05,1.2))
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera=cam
cam.data.type='ORTHO'; cam.data.ortho_scale=float(os.environ.get('ORTHO','1.15')) if ISO else 2.6
sc.render.engine='BLENDER_WORKBENCH'; sc.render.resolution_x=int(os.environ.get('RX','420')); sc.render.resolution_y=int(os.environ.get('RY','560'))
sh=sc.display.shading; sh.light='STUDIO'; sh.show_specular_highlight=False
sc.render.film_transparent=False; sh.background_type='VIEWPORT'; sh.background_color=(0.13,0.13,0.15)
sc.view_settings.view_transform='Standard'
VIEWS={'front':(0,-1,0),'back':(0,1,0),'outer':(sx,0,0),'inner':(-sx,0,0),'top':(0,-0.001,1),'bottom':(0,-0.001,-1)}
modes=os.environ.get('MODES','tex_cull0,tex_cull1,xray').split(',')
if gone: modes=['hl_cull0']
for m in modes:
    sh.color_type='VERTEX' if m.startswith('hl') else 'TEXTURE'
    sh.show_backface_culling=m.endswith('cull1')
    sh.show_xray=(m=='xray'); sh.xray_alpha=0.35
    if m=='xray': sh.color_type='OBJECT' ; o.color=(0.85,0.85,0.8,1); sh.show_backface_culling=False
    for vn,d in VIEWS.items():
        d=mathutils.Vector(d).normalized(); cam.location=C+d*4
        cam.rotation_euler=(-d).to_track_quat('-Z','Y' if abs(d.z)<0.9 else 'Y').to_euler()
        if abs(d.z)>0.9: cam.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler()
        sc.render.filepath=os.path.join(out,f'{m}_{vn}.png'); bpy.ops.render.render(write_still=True)
print('REND_DONE')
