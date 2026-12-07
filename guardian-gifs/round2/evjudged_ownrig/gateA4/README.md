# evelyn_judged: gate A4, rig b25 (the armpit plug made her mail gusset)

Branch tripo-rigs-evjudged, commit f50d1df, on top of 18e8afe (b24, ../gateA3/). Rig b25 is installed as
assets/characters/guardians/evelyn_judged/evelyn_judged_tripo.glb. It is not merged anywhere. No clips were keyed.
b20's single-arm fix (armpit_back, armpit_cut, armpit_backing) is unchanged.

## The fault (b24)
b24's plug was a flat sagittal card with a near-black material of its own. Through an opened armpit it read as a
pasted flat oval: grey in the gate's renders, and in Godot a pure black hole (godot/pair_*.jpg, top rows).

## The fix: `armpit_gusset` (switch EVJ_GUSSET=off gives b24's plug back)
- Footprint: the same as b24's plug (per 2 cm row, the coat shell's depth at |x| 0.17 less 4 cm, z 1.50-1.86),
  which is known not to poke out.
- Shape: a shallow bowl, not a card.
  - Its rim runs out to just inside the coat shell: a ray from inside her torso along x finds the shell, and the rim sits
    1.5 cm short of it, at most |x| 0.205.
  - Its middle sinks 3 cm inward, so it follows the hollow of the armpit.
  - Its outline is irregular: a smooth random notch round it, inward only (up to 14 %), so no clean oval edge shows
    under the opened mail fringe. Polar grid, 8 rings x 28 sectors, 224 faces per side.
- Texture: her own mail. The UVs map the bowl flat over a ring-mail panel of her coat atlas
  (evelyn_judged_tripo_evelyn_judged_Color.jpg, pixels x 12-133, y 1072-1203 of 2048: the mail on the back of her skirt,
  about 2.8 cm rings at the coat's 430 px/m). It uses the coat's own material, so it has the same rings, tone and
  shading as her mail. The "evelyn_judged_pit" material is no longer used.
- Shading: the bowl's smooth normals, tilted a little down (0.25), so the inside of the armpit takes less light from above.
- Rigid on the chest bone, as before.

## Result
- Godot (godot/; top row b24, bottom row b25 in each pair_*.jpg):
  - Raise 140 and out 140 per side and both overhead, from the side: the opened armpit now shows dark ring mail, shaded
    darker at the top under the arm, behind the ragged fringe of the opened coat. It reads as the mail of her armpit,
    not as a disc. b24 showed a black hole there.
  - The game camera with her turned 90 degrees (gamecam close and zoom 8): the pauldron and the arm hide most of the
    armpit. The part that shows is dark mail; b24 showed black.
- Gate (compare/, b24 against b25 per pose; up_side, up_game, up_back, z12, z8):
  - The flat grey oval in up_side is gone in every raise. Mail shows instead (compare/armpit_closeup_up_side_b24_vs_b25.jpg:
    top row right side, bottom row left side; columns b24 raise, b25 raise, b24 out, b25 out).
  - No see-through in any pose, including both overhead, both fwd 90 and both out 90.
  - No poke-through: a pixel diff of every tile of g24 against g25 changes only up_side/up_front/up_game tiles round the
    armpit opening. In the bends, twists, side and back poses (hips, spine, chest, back 30, across 30, squat) the only
    changes are a few pixels in existing slits between arm and chest, where the dark plug now shows as mail.
  - Nothing shows at rest.
- Still minor: the ragged mail fringe at the opened crease edges (from gateA2). The gusset's top half is darker than her
  outer mail, which reads as shadow.

## Gate numbers (g25, BAR=1 CAPS_PAGE=1 SHOULDER_PAGE=1 TILE=600)
- Prop clearances: 0 crossings (no prop-body or prop-skull clearance at or below 0). CAPWARN: 0.
- Every pose's max stretch and every clearance is identical to g24.
- prop_gate.py over the installed evelyn_judged_clips.glb (older clips, not keyed on this rig): same as on b24, within a
  few faces on the shield-torso count (the torso region now holds the gusset's faces).

## Tests
- Godot import, then the 12 groups (guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models,
  first_circle_guardians, guardian_clips, clip_events, guardian_death_props, miniboss, spring_jumps).
  - Result: ALL TESTS PASSED on the first try (godot_tests_b25.log).

## How the Godot shots were made
- gate_a.py with DUMP_POSES=<json> writes each bone's armature-space pose for every gate pose, helpers as the gate drives them.
- tools/pit_shots.tscn loads her as the game dresses her (MobModels: offset, sword, shield). It stops the clips, the
  pose layer, springs and grip, sets those poses, and shoots with a low sun, shadows and a floor:
  - side_l / side_r: level-ish, her side, upper body;
  - game_l / game_r: the game camera (-38 pitch, 45 yaw, ortho 8 at 720 px), her turned 90 degrees so that side faces it;
  - gameclose_l / gameclose_r: the same angle, upper body.
- godot/b24/ and godot/b25/ hold every raw shot; the pair_*.jpg put b24 over b25.

## Files
- cols/: every gate sheet of g25, one image per pose.
- compare/: the gate compares (b24 | b25 per pose) and the armpit close-up.
- godot/: the in-game shots.
- report.json: g25's numbers.
