# X6 Flagellant (Tripo mob, worker mob_x6) - round 2

Branch `tripo-mobs-x6` (DepthsOfHell): body `assets/characters/mobs/x6/x6_tripo.glb` (rig b21), clips `x6_clips.glb`
(k16), scourge `assets/models/mob_weapons/mob_x6_scourge.glb`; entry `tools/mob_tripo/entries/x6.json` + data/mob_models.json
`flagellant.tripo` (Mob look New). Serves: flagellant. Hood: dark sackcloth, point blunted (AMSA's rule: never the tall
white pointed hood) - `closeups/hood.jpg`, in game `ingame/hood_z4.png`.

## Clips
Idle (4 s loop, stooped sway, one self-lash over the right shoulder a loop), Walk (0.73 m/s), Run (3.2 m/s), Scourge
(2.1 s, hit 0.42: raised overhead, thrashed down over his right shoulder onto his back, a second lash, fist down at his
side and tucked), Whip (1.6 s, hit 0.42: wound back to his right, a step in, a flat sweep across in front at chest
height), Hit (recoil: chest back, head whipped, arms in), Death (staggers, knees go, pitches forward onto his front).

## Gates (k16 on b21, every frame)
- Caps: 0 over in every clip (ground_caps).
- Elbow/forearm roll (lessons 18): PASS all clips (Scourge r flex 126, flip 6.9 deg/f; Idle r 121, flip 15.0).
- Wrist (lessons 19): PASS, 0 frame-hands (max roll 29 Scourge r; was 36 at f91-93 in k11).
- Prop gate: 0 crossings every clip. Floor: Death body -1.3 cm for 2 frames (f75-76, the hand as he lands, accepted minor);
  scourge -12 cm f76-108 in Blender = the cords drawn hanging straight. In the game (tools/probe/mob_death_floor.gd, end of
  Death, after 2 s of springs): slot still in the hand (0.000 off grip), cords on live springs with the dead floor
  (DeadFloor on), cord bones 0.070-0.276 m with the game floor at 0.050: the cords lie on the floor, none under it.
- Foot slide: Walk 0.72 cm, Run 0.23/1.42 cm (ground_caps). Run sole check (skinned sole vertices within 12 mm of the floor
  vs the ground speed): mid-stance < 0.3 cm/f; worst 3.0 cm/f only at touch-down/toe-off frames (was 6.0 and a 5-frame heel
  scrape: the stock stance pitch turned the feet toe-UP at toe-off; now the heel lifts about the ball).
- Mesh audit (audit/): arm coverage 100 % for upperarm and forearm at t0.3/0.5/0.7, test poses and clip pose (was forearm
  40-52 %: the elbow sat 3.5 cm inside both arm sections' centrelines, so the bone line left the skin; moved, rig b21).
- No emissive in body, clips or scourge.

## Godot (one hold): import, tests, probe
- Tests `--only=guardian_tripo,mob_models,own_clips_only,third_circle_mobs`: ALL TESTS PASSED, 0 SCRIPT ERROR / Parse Error,
  0 "couldn't resolve track".
- Bone probe (hips, toes, hand.r, handslot.r, head every 5 frames, Godot vs Blender, skeleton units): Walk 0.4 cm, Run 1.1,
  Hit 1.4, Idle 2.0, Scourge 2.8, Whip 3.6 cm max; Death 12 cm at f75 only (toes, the frame the feet whip up as he lands;
  f70/f80 under 2 cm); hips within 1 cm everywhere.

## Review
Self-review + one independent reviewer (sheets only). Flags and fixes:
1. Scourge did not read as a self-lash (fist came down in front of his face; the second lash swung the arm out level like
   the Whip wind-up) -> lash re-keyed: fist up and back over the right shoulder, elbow high in front, handle and cords down
   his back, twice; recovery low at his side, then tucked (gateB/Scourge.jpg, closeups/arms_Scourge.jpg).
2. Idle f160 arm out level (read as an attack) -> the Idle's lash is now the Scourge's keys (fist behind his head, cords
   on his back), hips and legs held at the idle stance (no foot slide).
Accepted minors (close-up only): wrist seam patch at both wrists; gate A elbow140 dark notch at the wrist (never keyed);
both-overhead stretch warning with no visible fault; Death end pose fairly rigid (final pose); Death body -1.3 cm 2 frames.

## Classic model
`res://assets/models/third_circle/flagellant.glb` (closeups/classic_flagellant_model.jpg): a tan, rounded, open-faced
sackcloth hood with a small floppy flap at the back - NOT a tall white pointed hood. Not changed.

## Folders
gateA/ (bone sweeps, b21), gateB/ (clip sheets: game 3/4 + side), closeups/, audit/ (mesh audit on body b21; its clip pose from k14), ingame/
(game camera, Mob look New, zoom 12 and 8, hero hidden).

## In game (ingame/, Mob look New, hero hidden: --solo --ahead=-1.5)
row_z12_f42 / row_z8_f42: Idle, Scourge, Whip, Hit at 42 % (left to right). atk_z8 (28 %) and atk2_z8 (62 %): two Scourge
(left: fist raised / over the shoulder), two Whip (right: wound back / swept across in front). death_z8: end of Death, two
facings (cords lie on the floor). hood_z4: the dark sackcloth hood, front and side.
