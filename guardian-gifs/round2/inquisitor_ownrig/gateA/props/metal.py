# metal.py -- glb...: per material, the metallic input (texture B channel or factor): share of texels > 0.8, mean; roughness mean
import bpy, sys, numpy as np
for p in sys.argv[sys.argv.index("--")+1:]:
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=p)
    for m in bpy.data.materials:
        if not m.node_tree: continue
        bs=next((n for n in m.node_tree.nodes if n.type=="BSDF_PRINCIPLED"),None)
        if not bs: continue
        out={}
        for k in ("Metallic","Roughness"):
            inp=bs.inputs[k]
            if inp.is_linked:
                n=inp.links[0].from_node; ch=inp.links[0].from_socket.name
                while n.type!="TEX_IMAGE" and n.inputs and any(i.is_linked for i in n.inputs):
                    i=next(i for i in n.inputs if i.is_linked); n=i.links[0].from_node
                img=n.image; a=np.array(img.pixels[:]).reshape(-1,4)
                c={"Metallic":2,"Roughness":1}[k]; v=a[:,c]
                out[k]=(round(float((v>0.8).mean()),3), round(float(v.mean()),3), round(float(np.percentile(v,95)),3), round(float(v.max()),3), img.name)
            else: out[k]=("factor", round(inp.default_value,3))
        print("METAL", p.split("/")[-1], m.name, out)
