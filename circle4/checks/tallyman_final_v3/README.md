# Tallyman gate E (bake k17, round E)

Bake k17 = gmoves_c1.py `tallyman_own` at commit e79faabb. Clips glb:
assets/characters/guardians/tallyman/tallyman_clips.glb.

## What changed from k15

1. **Strike recoveries (sweep, bead shot, stamp, settle).** The staff now
   goes home by swinging out flat to his right and back (rec_out), rising
   behind his right shoulder with the upper arm drawn back (rec_up), then
   settling into the carry with its top held back (the new rec_home key).
   It no longer comes up across his body.
   - Bead shot in the showcase (81_bead_recovery_zoom.jpg, 10.70 to 11.05 s):
     the pole rises at his right side and behind him. The frame never passes
     in front of his face or torso.
   - Nearest the abacus comes to his coat in the bead shot: 9.8 cm
     (k15: 7.9 cm). No prop passes through him in any clip.
2. **Stamp lift.** It starts from the carry height (slide 0.55 m). This cut
   the side-on cover from 41 frames to 8.
3. **Idle.** The breath sway is about twice as large: lean 3, turn 4, staff
   5 degrees.
4. **Settle-up "mask".** This was the showcase fill light's shadow, not the
   mesh or a material:
   - The `--light` OmniLight sits above him on the camera side. It casts the
     raised forearm's shadow onto his lower face.
   - With that light's shadows off (`--light_shadow=0`, added to main.gd) the
     patch is gone.
   - With no fill light at all, there is no patch either: the game's own room
     lights leave none.
   - This showcase uses `--light=1.4 --light_shadow=0`. See
     82_settle_windup_zoom.jpg (16.60 to 17.20 s) and 83_roar_home_zoom.jpg
     (1.60 to 2.05 s).
5. **Death.** Unchanged from k15. I tried landing the abacus nearer his hand
   (bake k16), but he then fell onto its pole, so I dropped that change.
   - The abacus is flat on the floor from f36 to the end: frame z
     0.008 to 0.068 m, pole z 0.004 to 0.072 m.
   - See 60_death_abacus_floor.jpg and 61_death_floor_table.txt.

## Occlusion (occlusion_check.txt)

This measures how much of his head the abacus frame hides from the game
camera. The camera is checked at every 15 degrees of yaw around him, on every
frame.

| clip | k15 frames over 2% (in front of or beside him) | k17 frames over 2% (in front of or beside him) |
|---|---|---|
| idle, walk, run, ink | 0 | 0 |
| sweep | 21 (21) | 20 (8) |
| bead shot | 26 (11) | 25 (1, at 0.02) |
| stamp | 41 (41) | 35 (8) |
| settle | 141 (87) | 144 (78) |
| hit | 11 (9) | 11 (9) |
| roar | 6 (0) | 6 (0) |
| death | 14 (12) | 14 (12) |

The recoveries' remaining cover is all at back yaws, -120 to -150, with the
camera behind his right shoulder. A staff swung from low and wide to high and
close must cross the line from the camera to his head at some yaw. Now that
crossing happens behind him, never in front or at the side.

**Still open:**
- The settle hold, frames 67 to 150, covers his head side-on at yaw -90,
  with the abacus planted at his right. That is the pose itself.
- The stamp has a short cover at yaw -75, f57 to 58.
- The hit and the death cover at -75 to -120.

## Gates (k17)

- Joint caps: 0 past cap, 0 CAPWARN. LIMB 0.
- Face gate (yaw -45 to +45): 0 frames over 2% in all 11 clips.
- Props through the body: none. FLOOR_TOTAL 0.
- Death foot and hip pops: 4.5 / 6.2 / 6.9 cm. Loop seams: idle 0.7, walk 2.3,
  run 5.7 degrees.
- Silhouettes: the most alike pair is ink:held vs settle:held, IoU 0.83. None
  above 0.9.
- Godot import: 0 script errors. Tests: ALL TESTS PASSED.
- Showcase take e1: 1427 frames, 0 script errors.
