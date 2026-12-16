# MB6 per-mob prop variants (worker mob_mb6_v)

Branch `tripo-mobs-mb6` (DepthsOfHell). The three mobs on the MB6 lean wanderer now each have their own body:
`assets/characters/mobs/mb6/mb6_{hunt,torm,oath}_tripo.glb`. Each one is the shipped `mb6_tripo.glb` with the props
added as extra skinned primitives. The nodes, skin and inverse bind matrices are unchanged, so `mb6_clips.glb` plays
on all three. Each added piece carries the mesh's 4 zero morph targets; without them Godot's importer drops the surface.

- **Damned Huntsman**: the hood is up. It is skinned to the head, and its lower rim hands over to the trunk's weights
  so it lies on his shoulders. He also has a leather quiver with 5 fletched bolts on his back.
- **Tormentor**: a key ring with 4 keys on his left hip, and two chain swags on his right hip. Each link is a rigid
  island on the skin under it.
  - They sit on the hip sides because a probe map of the hips over every clip showed the sides clear. The pouch
    fronts are not: his own thigh passes through the pouches in WalkT, RunT and HookThrow.
- **Oathbreaker**: a torn tabard of off-white linen with an oxblood cross, slashed, and a grimy torn hem. It has front
  and back panels and is split below the belt, and each half follows its own thigh. He also wears broken iron shackle
  cuffs on both wrists, as rigid held props on `forearm_tw.l/.r`.
- Tools are in `tools/mob_tripo/mb6/`:
  - `variant_props.py`: the props and their paint.
  - `variant_body.py`: merges the pieces into the body.
  - `vgate.py`: the per-frame gate for the pieces.
  - `rvar.py`: the close-up sheets.

## Gates (every frame at 60 fps, every clip each mob plays)
- **Piece gate** (pieces against his body):
  - 0 crossings in every clip of all three mobs, except the Oathbreaker's Rend (below).
  - Stretch: the hood is at most 1.39 in live clips (1.78 in Death); the tabard is at most 1.43 (1.62 in Death).
  - Nothing new goes under the floor.
- **Prop gate** (held props against the variant bodies): Huntsman 0 crossings, Tormentor 0 crossings. The Oathbreaker
  has 0 except in Rend.
- **Inherited, not re-keyed this round**: in Rend f42-48 his own right forearm passes through his hips (85 faces on
  the bare body at f45). Because of that, `cuff_r` crosses the skirt and legs (119 faces at f45) and the right arm
  crosses the tabard (about 230 faces near f39).
- **Inherited floor sink**: the body is 3-5 cm under the floor in Hit, Shoot, Volley, Death, Rend, HookThrow and Lash,
  as it was already in the shipped clips. Held props also sink in Death; the game's DroppedProps and FloorLimit lift them.
- **Godot**:
  - import: 0 `p_blend_shapes.size()` errors;
  - probe: 70 PROBE lines on each body;
  - tests (guardian_tripo, mob_models, own_clips_only, variety, second_circle_mobs, third_circle_mobs): ALL TESTS PASSED;
  - 0 SCRIPT ERROR or Parse Error, 0 "couldn't resolve track".

## Review (one independent reviewer)
- **Tormentor**: the keys and chains were lost at the game camera. They are now bigger and painted lighter
  (steel and brass), and re-gated at 0.
- **Accepted minors**:
  - The back of the hood is a smooth mass.
  - The tabard is narrow, because it has to stay between the pouches.
  - Seen from the side, the tabard panel reads as a thin line.
  - The back cross looks softer than the front in Workbench renders. The paint itself is crisp.
  - The swags show mostly from the front and his right side.

## Files
- `closeups/`: Blender close-up sheets (front, three-quarter, back, game camera) at rest and at clip extremes.
- `ingame/`: Mob look New, with huntsman, tormentor and oathbreaker left to right:
  - idle at z8 and z12, plus a back view and a 40-degree turn at z8;
  - attack at 0.3 and 0.5, at z8 and z12;
  - walk at z8.
  - `crop2x_*`: 2x crops of the mobs in those stills.
