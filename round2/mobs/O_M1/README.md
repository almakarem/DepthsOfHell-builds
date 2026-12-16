# O-M1 Debt Collector (+ Miser variant) — rig and clips

Branch `tripo-mobs-om1` (DepthsOfHell). Body: Tripo goblin rigged with `rig_a` mob_om1 + `tools/character_fit/rig_om1.py`; clips `tools/character_fit/gmoves_om1.py`; sack prop `tools/mob_tripo/om1_sack.py`.
Game scale 0.5106 (1.2 m tall, hunched). The body is 18.5k triangles, collapsed from 22.4k after the own hands and tail were added (raw model: 15.2k).

## What was checked
- **Mesh audit** (handoff/tools/mesh_audit, raw vs rigged): alignment 1.2 mm. No arm, elbow, forearm or contact-zone surface was lost. Hands were rebuilt (17.6 / 18.0 cm2 replaced). See `audit/`.
- **Gate A** (`gateA/`): every bone through its range, plus the springs (5 tail links, 7 skirt panels).
  - Caps: shoulder raise 120, back 30, elbow 125, forearm roll 80, wrist 35, hip forward 70, back 25, out 30, knee 90, head turn 30.
  - After the fixes below, the worst stretch inside the caps is:
    - trunk twist: 4.7x, on the monocle chain;
    - leg back 25: 4.1x, on the thigh front, hidden under the skirt;
    - everything else: 2.6x or less.
- **Gate B** (`gateB/`, 60 fps, every frame), on clips Idle, Walk, Run, Hit, SackSwing, Grab, Death, plus IdleFree, WalkFree and Push for the Miser:
  - 0 frames past a cap in every clip.
  - Elbow-roll rule (§18) fails: 0. Roll flips: 0.
  - Wrist over 40: 0 (max 33.8). Hand snaps over 15 deg/frame: 0.
  - Foot slide on planted frames: 0.0 cm/frame in every one-shot. The walk and run are in place, so the planted foot moves at ground speed: walk 0.33 m/s, run 1.39 m/s. These go in the entry "ground".
  - Floor: the body's lowest point is +0.004 in every clip. The sack lies at +0.005 after the death drop.
  - Death: the feet stay planted until he tips over.
- **Prop gate** (sack on handslot.l):
  - Through head and torso: 0 (it was 100-1000 face crossings when carried over the shoulder, so the sack now hangs from the fist at his side).
  - Through the holding forearm: 54-84 face crossings in every clip. This is the sack's ruffled neck around the fist (the grip).
  - Through skirt or legs: SackSwing 42 faces at f78 (the recovery). Every other clip: 0.
- **Self-review and one independent reviewer.** Flags and fixes:
  1. The tail stood straight up in the death pose. Fixed: it lies along the legs.
  2. The Miser sheets showed a floating sack. They were rendered without the variant; re-rendered with MOB_VARIANT=olivier_miser, which has no sack.
  3. The sack touched the left leg in run and walk strides. Fixed: carried 4 cm further out.
  4. The sack landed far away. Fixed: it lands beside his hip, with 0 crossings with his body.
  5. Grab read weakly. Fixed: a longer reach, and the claw pulls back to his chest.
  6. Gate A skirt sweeps were framed on the belt. Not changed: these are cosmetic gate framing.

## Fixes made in the rig (rig_om1.py)
- Tripo welded the fingertips of his hanging hands to the skirt hem. Those faces stretched 8-19x when the trunk bent. The 4 bridging faces are cut.
- The claw tips were separate pieces weighted to the skirt, so they flew off with the skirt swing. 42 tip vertices now ride the hand.
- Shoulder-strap scraps and buttons each follow the skin directly under them. The monocle, chain and quill are fixed to the head. The belt, keys, coins and pouch are fixed to the hips.
- The tail is a 5-link spring chain.

## Accepted minors
- The sack's neck ruffle crosses the gripping wrist by a few cm in every clip. It is a soft cloth neck inside a fist and can't be seen at z12/z8.
- The sack brushes the skirt hem for about 5 frames as it comes back to his side after the swing.
- At extreme crop only:
  - the armhole skin shows at arm raises of 140 or more, which is past the cap;
  - there is a twist crease along the forearm at roll ±80;
  - there is a crease at the wrist at full flex.
- Death f60: he rises onto his toes before he tips over.

## Game changes (need approval)
- `scripts/enemies/olivier_collector.gd`: with the Tripo body (Mob look "new"), it skips the flat `OlivierKitFx.adds_look` recolour and the lantern, and the stand-in sphere sack is not built.
  - `_sack` becomes the held om1_sack. It starts at 0.8 of its size and goes to full size when he loots (the coin trail still starts from it).
  - Looting plays `own/Grab`.
  - With the classic look nothing changes.
- `scripts/enemies/olivier_pusher.gd`: the Tripo Miser keeps its own paint, tinted verdigris through a per-surface albedo multiply (`_verdigris`), instead of the flat recolour. Each heave plays `own/Push`.
- `data/mob_models.json`: new `olivier_collector` and `olivier_miser` entries, each with only a "tripo" sub-entry, so the classic look falls back to the stand-in.
  - Collector: the sack is held. Idle, Walk, Run, Hit and Death are aliased to own clips.
  - Miser: no sack. IdleFree and WalkFree are aliased.

## Godot (Mob look New)
- In-game takes in `ingame/`, re-shot at z8 with the hero in the middle, the collector on his left and the Miser on his right. Each take has a full frame and a 2x crop (`*_crop.jpg`).
  - Poses: idle, walk (0.25 of the clip), attack (collector Grab and Miser Push, 0.45 of the clip), swing (collector SackSwing at the top of the wind-up and Miser Push, 0.3 of the clip).
  - Command: `--shot=... --scenario=roster --mobs=olivier_collector,olivier_miser --zoom=8 --pose=P --frac=F --gap=1.9 --ahead=0 --hero --heights --set=mob_look:new`
- **Drawn height in game** (top of the meshes above the floor, from `--heights`): hero 2.29 (crown included), collector 1.20, Miser 1.20. Each add is 52% of the hero.
  - The first takes measured collector 0.84 and Miser 1.02, because each script's DEF scale (0.7 and 0.85, sized for the old stand-in) multiplied the entry scale.
  - The entry scales are now 0.7294 for the collector and 0.6007 for the Miser, so both stand the designed 1.2 m. This also keeps the 0.33 m/s walk speed true.
- Tests after the rescale (mob_models, own_clips_only, olivier_collectors, olivier_weights): ALL TESTS PASSED.
- Earlier tests (`guardian_tripo, mob_models, own_clips_only, olivier_collectors, olivier_weights, olivier_kit`):
  - All pass except one. The Olivier boss Hook chain effect ("a miss: the chain drops slack", in olivier kit fx) fails. That test is outside this change.
  - 0 SCRIPT ERROR or Parse Error.
  - 0 "couldn't resolve track", because the stock Rig_Medium clips are stripped from `om1_tripo.glb`.
- No emissive material in the body, clips or sack glb.
- Sack texture fix: the sack's colour JPEG had an ICC profile, and Godot 4.7 refused it, so the sack rendered white. `om1_sack.py` now drops the APP2 segment after export. The pixels are unchanged.
- Shot tool: the `scripts/main.gd` roster shot can now place `olivier_collector` and `olivier_miser`. They are not in mobs.json, so they are summoned off the floor's Guardian. This change only affects that shot tool.
