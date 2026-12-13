# blender -b -P dump.py -- in.glb out.npz : triangles (world rest), uv, material, dominant group per vertex
import bpy, sys, numpy as np, bmesh
argv=sys.argv[sys.argv.index('--')+1:]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=argv[0])
out={}
for o in bpy.data.objects:
    if o.type!='MESH' or o.name=='Icosphere': continue
    me=o.data; me.calc_loop_triangles()
    co=np.array([o.matrix_world@v.co for v in me.vertices],np.float32)
    tri=np.array([t.vertices[:] for t in me.loop_triangles],np.int32)
    loops=np.array([t.loops[:] for t in me.loop_triangles],np.int32)
    uvl=np.zeros((len(me.loops),2),np.float32); me.uv_layers[0].data.foreach_get('uv',uvl.ravel())
    mat=np.array([t.material_index for t in me.loop_triangles],np.int16)
    names=[g.name for g in o.vertex_groups]
    dom=np.full(len(me.vertices),-1,np.int16); domw=np.zeros(len(me.vertices),np.float32)
    for v in me.vertices:
        for g in v.groups:
            if g.weight>domw[v.index]: domw[v.index]=g.weight; dom[v.index]=g.group
    # topology after merge-by-distance
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5)
    bnd=np.array([[ (o.matrix_world@e.verts[0].co)[:], (o.matrix_world@e.verts[1].co)[:] ] for e in bm.edges if e.is_boundary],np.float32).reshape(-1,2,3)
    nm=np.array([[ (o.matrix_world@e.verts[0].co)[:], (o.matrix_world@e.verts[1].co)[:] ] for e in bm.edges if (not e.is_manifold) and not e.is_boundary],np.float32).reshape(-1,2,3)
    print('MERGED',o.name,len(bm.verts),len(bm.faces),'boundary',len(bnd),'nonmanifold(non-boundary)',len(nm))
    np.savez_compressed(argv[1],co=co,tri=tri,uv=uvl[loops],mat=mat,dom=dom,names=np.array(names),bnd=bnd,nm=nm)
    break
