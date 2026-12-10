# Inquisitor (own rig) gate B: clips, bake k17

Code: DepthsOfHell branch `tripo-rigs-inquisitor`, commit 761db04 (not merged).
Clips (60 fps, `inquisitor_clips.glb`): idle, walk, run, hit, roar, brand, shackle, chains, heat, confess, splash, verdict, pyre, death.
The bakes are deterministic, so a clip comes out the same unless its moves are edited. The in-game shackle and death takes were made on k14. Those clips, and idle, are the same in k17.

## Death: the drop system takes the chained shackle (no raised-fist fallback)
- The brand drops first, as usual.
- Early in the fall he lets go of the shackle:
  - The slot turns in his fist so the chain hangs.
  - The cuff end is set on the floor under the ring.
  - The chain falls over about the cuff and lies flat out at his left, a little back.
  - His left fist stays out from the hip during the fall.
- **Game:**
  - DroppedProps settles both props.
  - It fades a let-go prop's own springs (influence = 1 - weight), so the chain lies still.
  - It never turns a prop that carries springs flat.
  - hero_springs has no floor collision.
- **Test `guardian_death_props` (inquisitor):**
  - shackle 1.53 m beside the body, tilt 0 deg
  - springs influence 0.00
  - lowest link 0.089 (floor 0.05)
  - brand 0.77 m off, tilt 2 deg
- **In game:** `ingame/death_drops_springs_live.jpg` (death at 1.0 s). The brand leaves his hand at about 1.3 s, then the shackle. Both lie flat by 2.2 s.
- **Known compromise:** with its springs off, the straight chain falls over as one rigid piece, for about 0.3 s.

## Shackle swing in game
`hero_springs.gd`: the "shackle" kind's spring centre is now carried with his BODY's travel ("owner"), not with the fist's. Before, the centre took 92% of the fist's travel and the chain barely swung (8 deg).

`ingame/shackle_attack_springs_live.jpg` shows the attack at 1.5 s, springs live:
- The chain swings out to 65 deg from down.
- The lowest the cuff comes up is 0.186 m below the fist.

Isaac's rosary is unchanged. `ingame/isaac_rosary_before_after.jpg`:
- top row: hero_springs before the Inquisitor; bottom row: after
- same summary both ways: min drop 0.254, idle 37.0, walk 5.3

Merge note (lessons section 14): merge hero_springs.gd BY HAND with Cerberus's collar-chain change, then re-run held_stow and spring_jumps.

## Numbers (k17, every frame)
| check | worst |
|---|---|
| prop_gate: props through body/robe | 0 faces in every clip |
| prop_gate: props under the floor | 0 frames |
| props to head + hat + brim (min 8 cm) | 0.181 m (splash, brand f34); next: pyre 0.294, roar 0.390 |
| chains hung (prop_gate) | the shackle chain never crosses the head (nearest 0.53 m, chains f65) |
| shackle hand above the shoulder | never; highest is 0.094 m below it (roar f105) |
| foot slide, one-shots | 0, except death: left 3.0 cm (f54-61), right 1.55 cm (him falling) |
| foot slide, walk / run | 1.1 / 2.0 cm and 8.4 / 10.6 cm (treadmill measure) |
| ground speed | walk 0.63-0.67, run 1.63-1.73 m/s; mob_models "ground" set to walk 0.66, run 1.70 |
| per-frame pops | worst 0.115 m/frame (brand, right foot in the air at f42); death 0.068, hips 0.045 |
| limb gate | 1866 pair-frames, all shallow (worst 3.4 cm, run f0): sleeve against cassock at the armpit, already there in rest-like poses |
| strut | 13 fails, all the belt chain in the death f90-94 (yaw +45, up to 0.293 m). Blender only: the belt chain keeps its rest relative to the hips while he is tipped; in game it is a spring and hangs. Brim max 0.186, robe max 0.120: 0 fails |

Tables: `tables/` holds the iqgate, prop_gate, slide, pop, limb, strut and Godot test logs.

## Silhouettes (f)
`silhouettes/silhouettes_k17.jpg` shows each attack's hit frame beside idle (reference) and hit. Rows:
- silhouette at the game camera (yaw 45)
- silhouette at yaw 0
- colour at yaw 45 and yaw 0

Changes from k10, where several attacks read as idle at the game camera:
- **shackle:** the iron is drawn back by his ribs while the shackle swings.
- **hit:** the iron is flung up and out.
- **splash:** the iron is swept level ahead.
- **pyre:** the iron is held up before him like a torch.
- **chains:** the iron's head is driven at the floor ahead, and the shackle is held out before him with its chain hanging in front.
- **heat:** the shackle fist is held out ahead for balance.

Tries that failed on chains:
- an iron laid level or wide at his right lay on idle's diagonal at yaw 45
- an iron low at his right put its butt through his skirt

## Sheets
`sheets/sheet_<clip>_sNN.jpg` shows every 60 fps frame. Each tile is the game camera at zoom 8 (x2.5) beside a side view (game pitch, yaw 90). `ingame/weapon_yaws_ingame.jpg` and `y0/y20/y-20.png` show the brand in game at yaw 0 and +-20.

## Tests (Godot 4.7.2, --retries 0, k17)
All 16 groups pass, with 0 SCRIPT ERROR and 0 import errors: guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, guardian_clips, clip_events, guardian_death_props, spring_jumps, third_circle_floors, third_circle_mobs, third_circle_guardians, third_circle_rain, third_circle_movesets, third_circle_way.

The `_inquisitor_own_props` head threshold is now 0.60 m, from the measured 0.74-0.76 m (prop middle to head middle). It was 0.25.

## Self-review (section 13)
One independent reviewer subagent was given the k16 sheets, the silhouette page, the in-game grids and the (a)-(g) checklist.

**Fixed:**
- **(f)** chains and heat had near-identical silhouettes. Chains now holds the shackle out before him at shoulder level.
- **(g)** heat's shackle arm hung at his side. The fist is now held out ahead; the side view shows the arm reaching forward.

**Checked, not a fault:**
- **(a)** In side views the iron head looked level with the brim (brand, roar, confess). This is overlap in depth only: prop_gate measures the head, hat crown and brim at 0.181 m or more in every frame, and the Godot test agrees.
- **Death sheet:** the iron stands up behind him in f74-89. That is the brand falling over after he drops it. In game, DroppedProps lays it flat (tilt 2 deg).

**Passed:** (c) chains hang and swing; (e) the iron reads at yaw 0 and +-20.

**Could not judge at the sheet size:** (b) holes and (d) shading. Neither shows in the in-game stills, and the mesh and weights are unchanged since gate A.

**Still open:** at yaw 45, confess (iron raised high) and splash (iron swept level) both have the iron up to his right. The angles differ by about 45 deg, so I left them.

## Known issues
- The shackle chain falls over as one rigid piece in the death (about 0.3 s).
- The belt chain shows as a strut in the death in Blender only.
- Run foot slide is 8-10 cm on the treadmill measure.
- Shallow sleeve/cassock contacts at the armpit.
