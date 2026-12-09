# Ravus rig b12: the coat's front openings ride the hips (the "hanging blade" line)

Code: tripo-rigs-ravus 89c3200 (rig_a.py `front_band`, FEAT["ravus"]["front_band"], switch RAVUS_FRONTBAND).
Clips: k7 re-baked on b12 is byte-identical to k7 (gmoves_c1 untouched), so ravus_clips.glb is unchanged.

## The fault (b11)
From the front-right game angle (him turned 45 degrees) his LEFT front skirt (edge strip 1191, lining 1236, panel 1193) is seen
edge-on; from front-left, his RIGHT panel (13, edge strip 153). His walk is a crouched stalk: both thighs stay 15-45 degrees forward
through the whole cycle (knees 22-70). The opening edge carried thigh ~0.55 + shin ~0.25, so it swept forward with the thigh and
bent back with the shin: a thin dark curve from the belt out past the shin to a point at the hem.

## The fix
`front_band` (after geo_smooth_box, before the welds):
- The opening edge is a line of (z, |x|) points read off the strips (x 0.08 at z 1.30 to 0.335 at the hem, depth y -0.18), mirrored to both sides.
- Coat (robe-mask) vertices within 2.4 cm of it give 100% of their leg weight (upperleg, lowerleg, thigh_tw, knee_h) to the hips; the share fades to nothing by 8 cm, so further in the panel keeps its thigh share and still covers the thigh from the side. Full below z 1.15, nothing above z 1.30 (the belt).
- Then every coat piece within the band plus a 5 cm margin is smoothed by distance (KD-tree mean, r 3 cm, 2 passes; eased back to the unsmoothed shares across the margin), so the strip, lining, panel and their loose neighbours keep the same shares and nothing tears (trial C's failure).
- RAVUS_FRONTBAND=off skips it; RAVUS_FRONTBAND='{json}' merges over its numbers.

Tried in memory first (proof/fb.py, fbcore.py): wider bands (d1 14-25 cm) left the thigh poking ahead of the coat from the side
(up to 11 cm, even in idle); "ride the leg under it" and "hang from the knee" did not reduce the line at all. The narrow full-share band was the best trade.

## Numbers (proof/metric_b11.json, metric_b12.json)
Blender, yaw +-45 at 38 deg pitch (a little flatter than the game's ~52, so the edge-on sliver reads longer), k7 clips every 4th frame. "Line px" = pixels of the front-skirt pieces in horizontal runs of 6 px or less
(~5 cm at 300 px) touching the background, between z 0.45 and 1.15 (an edge-on sliver standing free of the body). "Poke" = how far
the visible leg passes the coat's front, seen from the side (cm, + = leg ahead).

| clip | b11 front-right (left skirt) mean / max | b12 | b11 front-left (right skirt) mean / max | b12 | side poke b11 / b12 (cm) |
|---|---|---|---|---|---|
| walk | 127 / 193 | 101 / 148 | 151 / 249 | 95 / 163 | none / none (leg never ahead) |
| run  | 152 / 218 | 78 / 114 | 135 / 235 | 83 / 144 | none / 0.9 (1 px) |
| idle | 86 / 92 | 79 / 89 | 153 / 195 | 96 / 103 | none / none |
| dash | 52 / 63 | 51 / 57 | 110 / 125 | 105 / 108 | none / none |

So the free edge-on sliver drops by about a third in walk and about half in run; dash is about unchanged (its line is short).
Wider bands (d1 10-12 cm, d0 4-5 cm, built in rig_a with RAVUS_FRONTBAND) were worse on both counts (walk 228-232, poke 6.5-8.4 cm),
and handing the band's lower part back to the shin changed nothing.

## Gate A (b12, gate_a.py BAR=1 TILE=600 CAPS_PAGE=1 SHOULDER_PAGE=1 CAPWARN=1)
gateA/: b11 over b12 crops of the lower-body rows (front, game, side) of hips, upperleg and lowerleg both sides, leg caps, and the
combined page (b11 left, b12 right); report_b12.json; legs_b11_vs_b12.txt (stretch numbers, "<<" = higher on b12).
- 0 prop crossings against the body in the gate poses (sabre min clearance 0.2 cm at elbow 140, same as b11); CAPWARN 0.
- Hips, foot, lowerleg and all arm/torso numbers unchanged from g11.
- Leg numbers that rose (the band's shear between the hip-riding edge and the thigh-riding panel): upperleg fwd 45 bad edges 19->23 (L), 27->32 (R);
  back 25 2->10 (L), 1->9 (R) (stretch 2.3->2.8); hip out 30 (R) 0->6; squat past the cap 29->42 (never keyed).
  Looked at in the crops: in the front views the leg shows through the opening while the edge hangs (open coat, accepted); in the side views
  the coat front stays ahead of the thigh; no tear or hole between the strip, lining and panel at the page size.

## Walk / run poses (walkrun/)
b11 over b12, walk f0/16/33/50 and run f0/10/20/30, from the front (Gf), front-right (Gr), front-left (Gl) at the game pitch and the side (sl).

## Gate B
- k7 re-baked on b12 (gmoves_c1 unchanged): byte-identical to the committed ravus_clips.glb (weights do not touch the bake), so not recommitted.
- CAPWARN 0. Floor pass: 0 frames under (body lifts <= 2.2 cm as before).
- prop_gate at 60 fps on b12 + k7: 15 clips, 0 crossings, FLOOR_TOTAL 0.

## Tests
godot_tests_b12.log: import, then guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, guardian_clips, clip_events,
guardian_death_props, second_circle_guardians, second_circle_movesets, vfx_ravus: ALL TESTS PASSED, 0 SCRIPT ERROR / Parse Error.

## In game (stills/)
Godot guardian_look, floor 7, solo, 1280x720, cropped around him; each row b11 (left) beside b12 (right). Lighting differs between takes (random room).
- fr_z6.jpg / fr_z8.jpg: front-right (yaw -45), idle, walk, run, dash at f0.3, zoom 6 and 8.
- fr_cycle.jpg: front-right, walk and run at f0.0 / 0.6 / 0.85, zoom 8.
- fl_cycle.jpg: front-left (yaw +45), the same frames.
- facing.jpg: facing (yaw 0), walk z8, dash z8 and z6.
(b12 also has idle/walk/run/dash facing and front-left at z6/z8, 36 stills in all; 23 b11 stills were taken for the pairs.)

Read against the pass bar:
- Front-right walk and run: the long curved blade from the belt to the ankle on b11 is gone at both zooms. What is left is a short dark flap
  edge from the belt to about the knee (mid-shin at most in run f0.3); it reads as the open coat front, not a free line to the floor.
- Front-left: reads as coat flaps both before and after; slightly tighter on b12.
- Facing: unchanged apart from the opening showing a little more trouser.
- Idle and dash: about the same as b11 (dash's line was short to begin with).
- No tears or holes, and no leg poking out ahead of the coat, in any still.
Verdict: passes for "no belt-to-ankle line"; a shorter belt-to-knee edge remains in walk/run/dash from front-right. Removing that too would need
a mesh change (narrow the lower front flare of the left skirt) or a driven corrective, not more weights.

## Accepted minor
- Short belt-to-knee dark edge of the left skirt from front-right in walk/run/dash (see above).
- Gate A upperleg/hip-out bad-edge counts up a few (shear at the band edge); not visible at game zoom.
- Leg shows through the open front more in front views (accepted in the brief).
- Run side poke 0.9 cm (1 px) at one frame.
