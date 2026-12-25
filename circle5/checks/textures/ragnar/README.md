# Ragnar (G5-2): underarm shadow relit (Color image only)

Tripo baked a dark maroon shadow onto Ragnar's inner upper arms and armpit walls. It showed as soon as he raised his arms.
Those texels are now relit to match his outer-arm skin, with a soft edge. The muscle detail and tattoos are kept.

- Body: `assets/characters/guardians/ragnar/ragnar_tripo.glb` at 1d6f677a (E:\DoH_Projects\DoH_c5rigs). Output:
  `E:/doh_work/c5/c5tex/ragnar/ragnar_tex.glb`. **Only the `ragnar_Color` image is swapped.** The mesh, skin, rig, Normal
  image and `malakar_hands` image are byte-identical (checked with glb_dump_skin).
- Mask: the upper arm's own skin weights (upperarm + upperarm twist). Added to that is the armpit wall: surface near the
  upper-arm segment that faces it. The chest front is excluded. No UV texel is shared between the mask and the rest.
  At the core of the mask, lightness rose by about 30 L (toward L 52, the outer-arm skin). 160k texels changed, all with a
  10-texel feather.

## Images

| File | Renderer | What |
|---|---|---|
| `gate_pairs/upperarm_{l,r}__{rest,fwd_110,up_140}__{front,game}.jpg` | Ragnar's own gate A tool (`gate_a.py` at 1d6f677a), Blender Workbench, textured | BEFORE (left) / AFTER (right), same pose and camera |
| `gate_pairs/zz_combined__{both_overhead,both_up_and_in...,both_out_90}__{front,side,game}.jpg` | same | both arms raised |
| `arms_down_closeups_before_after.jpg` | numpy software rasteriser | arms down, 3 close-ups (front, both 3/4), each row BEFORE left / AFTER right: must look unchanged |
| `color_map_before_after.jpg` | none (the texture image itself) | the Color map, before / after |

No Godot shots.

## What I saw (full size)

- up 140 and fwd 110, both sides, front and game camera: the dark maroon inner arm is gone. The inner arm now reads as the
  same skin as the outer arm. The tattoo and muscle shapes still show.
- both overhead (front, game): the inner upper arms are lighter and continuous with the chest and outer arms. The deepest
  armpit crease is still a little dark. That is geometry shading as much as paint, and it is close-up only.
- rest (arms down): the BEFORE and AFTER tiles look the same. The only difference is a slightly less dark crease where the
  biceps meet the chest, close up.
- Still weak: on the raised arm the relit area is a little flatter (less painted texture) than the outer arm. A darker wedge
  stays next to the bracer on the right arm. Neither stands out at the game camera.
