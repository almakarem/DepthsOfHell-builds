# Cerberus front legs: arm fix round 2 (armfix_cerberus)

Branch `arm-fix-cerberus` (from `tripo-rigs` ec8a6c43): commit 528a451d (the fix), commit 0a40ef28 (the in-game take tool and strip/sheet tools only). Nothing merged. Changed game file: `assets/characters/guardians/cerberus/cerberus_clips.glb` only (plus the tools in `tools/character_fit/cerberus_armfix/`).
Only the rotation keys of the front-leg chain (fleg, fleg_fore, fleg_paw, fleg_toes) changed. Bone rests, clip lengths, events, hit windows, every other bone, and the hips root motion are byte-for-byte the source's (trackdiff and chdiff below).

## What changed

**VISIBLE: death R f51.** In the source, the right front leg stays planted behind the shoulder (and skates 0.22 rig units f40-f49). Then in ONE frame (f51) it jumps to stretched-forward: the paw turns 147 deg and the forearm 144 deg in a single frame.
- The fix re-keys f41-f55 per frame (death_r_keys.json, solved by foldopt.py).
- The leg lifts off the floor at f41 and swings forward and up while the body falls. The upper leg protracts to 63 deg at f44.
- From f56 on it is in the source's own end pose, so the lying pose and the whole body fall are unchanged.
- Largest per-frame turn (front frame) is now 13.4 deg (was 146.7); paw snap 14 (was 15).
- The paw never goes under the floor, and the skate is gone.
- A floor-feasibility map showed why a plain in-place fold is impossible. The folded pose and the stretched pose are only connected through a raised upper leg while the body is still high (f40-f46).

**MINOR: paw curls at the loop ends.** All loops are still seamless (last frame = first frame).
- run L f34-36 and rush L f36-38: the paw curled up for 2 frames, then snapped back (75 and 74 deg in one frame). Now one smooth fold over f32-36 / f34-38.
- run R f5, rush R f5: the paw was held curled across the seam (f36/f38 to f4), then landed flat in one frame (65 / 61 deg). Now a steady flex f35-f6 / f37-f6. The rush R forearm step (32) is eased over f36-f2.
- lap L f24: forearm step 50 and paw snap 17. Now eased over f21-f25.
- lap R f25: the paw curled across the seam, then snapped 47 at f2. Now steady f24-f4.

**From the audits:** everything arm_a lists for Cerberus in its fix plan; arm_b has no Cerberus entry, but its definition (a) is run on the leg below.
- rush L f9 and lap L f7 lift-offs: one-frame upper-leg swings of 29.5 / 21.5 that turned back (§22 spike). Now the same poses on a slower clock (f7-f11, f5-f10).
- maul L raise f11-f15: forearm 51 then 45 in one frame, paw snap 26. Now replayed over f9-f18, so the leg is up before the swipe window (f21).
- Small paw snaps (arm_a SNAP rows) rate-limited to 14/frame, with the ground-contact frames pinned:
  - death R f21 (15);
  - hit R f1-2 and f9 (16-18);
  - roar L f61-62 and f69 (16-17);
  - three L f6 (15.6).
- Toe flips at the run/rush/lap seams eased; with toes gated, run R toes 37.8 -> 21.3 and rush R toes 33.6 -> 19.1.

## Gates, before -> after (changed clips)

| clip, leg | arm_a paw snap max (verdict) | §22 world max fleg/fore/paw (verdict) | flipscan flagged frames | arm_b (a) INV/POP | CAP (b) inverted frames | floor: deepest sink / max slide (rig units) |
|---|---|---|---|---|---|---|
| death R | 15 SNAP -> 14 PASS | 71/144/147 FAIL -> 12/13/12 PASS | 1 -> 0 | 0/0 -> 0/0 | 0 -> 0 | 0.004 -> 0.004 / 0.224 -> 0.162 |
| hit R | 18 SNAP -> 14 PASS | 6/10/11 PASS -> 6/10/10 PASS | 0 -> 0 | 0/0 -> 0/0 | 0 -> 0 | 0.000 -> 0.000 / 0.038 -> 0.038 |
| lap L | 17 SNAP -> 13 PASS | 22/50/34 FAIL -> 17/28/18 PASS | 1 -> 0 | 0/0 -> 0/0 | 0 -> 0 | 0.013 -> 0.013 / 0.102 -> 0.102 |
| lap R | 47 SNAP -> 10 PASS | 16/38/53 FAIL -> 16/22/19 PASS | 1 -> 0 | 0/0 -> 0/0 | 0 -> 0 | 0.001 -> 0.001 / 0.109 -> 0.109 |
| maul L | 26 SNAP -> 14 PASS | 27/51/27 FAIL -> 14/27/14 PASS | 2 -> 0 | 0/0 -> 0/0 | 0 -> 0 | 0.007 -> 0.007 / 0.006 -> 0.006 |
| roar L | 17 SNAP -> 14 PASS | 10/9/11 PASS -> 10/9/9 PASS | 0 -> 0 | 0/0 -> 0/0 | 0 -> 0 | 0.000 -> 0.000 / 0.017 -> 0.017 |
| run L | 75 SNAP -> 11 PASS | 24/32/77 FAIL -> 24/24/27 PASS | 2 -> 0 | 0/0 -> 0/0 | 0 -> 0 | 0.051 -> 0.051 / 0.093 -> 0.093 |
| run R | 65 SNAP -> 10 PASS | 15/25/66 FAIL -> 15/25/21 PASS | 2 -> 0 | 0/0 -> 0/0 | 0 -> 0 | 0.004 -> 0.004 / 0.105 -> 0.105 |
| rush L | 74 SNAP -> 11 PASS | 28/58/92 FAIL -> 19/25/17 PASS | 3 -> 0 | 0/0 -> 0/0 | 0 -> 0 | 0.072 -> 0.072 / 0.094 -> 0.094 |
| rush R | 61 SNAP -> 9 PASS | 13/34/61 FAIL -> 13/24/19 PASS | 2 -> 0 | 0/0 -> 0/0 | 0 -> 0 | 0.014 -> 0.014 / 0.116 -> 0.116 |
| three L | 16 SNAP -> 15 PASS | 7/6/10 PASS -> 7/6/10 PASS | 0 -> 0 | 0/0 -> 0/0 | 0 -> 0 | 0.003 -> 0.003 / 0.002 -> 0.002 |

All gates on the final glb:
- arm_a (snap limits 15 outside / 30 inside the strike windows, never > 45; CAP inverted elbow): every changed row PASS.
- arm_b definition (a) (INV |az| > 90 at flex > 60; POP az step > 30): PASS on every clip, before and after.
- The §22 world-turn gate (<= 45/frame, <= 30 outside strike windows, spike rule): every changed clip PASS. Still failing, unchanged from the source:
  - land f3 and pounce f65: the paw settles 33 deg in one frame on landing;
  - with toes gated, also land f2, pounce f64 and leap f29.
  flipscan marks these NO (accepted), so they are left as authored.
- flipscan: every flag on a changed clip is gone. Remaining: land L/R f3 and pounce L/R f65, unchanged, judged NO by the audit.
- trackdiff (fleg chain allowed): OK, 0 problems. 18 clips, same names and order, same lengths. Nodes and skins equal. Changed nodes are only fleg / fleg_fore / fleg_paw / fleg_toes .l/.r.
- floor (cbeval, skinned paw verts): no new sink anywhere. Slide is never above the source (death R 0.224 -> 0.162). ALL OK.
- loops: run, rush and lap last frame == first frame on every channel.
- leg skin stretch (stretch.py, edges of the scapula / fleg / fore skin): death R max 2.21 -> 2.34 (p99.9 2.04 -> 2.04), inside what the clips already do (lap L 3.09, maul L 3.65, rush L 3.09). maul L tightest squash 0.11 -> 0.07 at f15 (death L has 0.07 in the source).
- in-game probe (Godot 4.7.2, probe_cb.tscn on cerberus_tripo, every frame of all 18 clips, layers on and bare) vs the glb: PROBE_CMP PASS, layers on and bare, all 18 clips: bones max 0.000 cm / 0.036 deg (limits 1 cm / 1 deg). Run on the final glb (md5 e0c26f8c).
- clearance (skinned verts, subsampled): during the death R reach, the right forearm/paw comes no closer than 0.072 to the chest/front (f44) and 0.338 to the heads/necks (f45). Run, rush and lap already come within 0.066 and 0.308 in the source. The other changed clips are within 0.003 of the source (gates/after/clearance.txt).

## Media (IN-GAME takes, Godot)

Every frame (60 fps) of each fixed range, BEFORE (the source clips) and AFTER (the committed clips). The hound is built as the game builds him (CharacterModel, MobModels.dress, GuardianClips, held props, PoseCorrectives on) and drawn at his in-game scale (0.88 = mobs.json 1.6 x the look's 0.55). Tool: `tools/character_fit/cerberus_armfix/cb_take.tscn` (Godot 4.7.2, windowed on a hidden desktop).
- Game camera: ortho, pitch 38, from his front, 8 m over 1080 px (the boss-fight zoom's pixel density). One fixed aim per clip, so the motion reads. The strips crop 320 px round the leg at x1: the game's own pixels.
- Close-ups: from the camera direction and from the leg's own side, 2.1 m tall, 420 px.
- Labels: f frame, w the leg's largest per-frame world turn (deg), s the paw snap vs the forearm (deg), y the paw's lowest point above the floor (rig units). Red is over 30 (w) or 15 (s).

GIFs (before | after; game camera above, leg-side close-up below; every frame):
- [cerberus_death_r_f017-024](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_death_r_f017-024.gif)
- [cerberus_death_r_f036-060](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_death_r_f036-060.gif)
- [cerberus_hit_r_f000-011](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_hit_r_f000-011.gif)
- [cerberus_lap_l_f004-010](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_lap_l_f004-010.gif)
- [cerberus_lap_l_f019-003](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_lap_l_f019-003.gif)
- [cerberus_lap_r_f021-006](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_lap_r_f021-006.gif)
- [cerberus_maul_l_f008-020](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_maul_l_f008-020.gif)
- [cerberus_roar_l_f058-071](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_roar_l_f058-071.gif)
- [cerberus_run_l_f029-003](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_run_l_f029-003.gif)
- [cerberus_run_r_f031-008](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_run_r_f031-008.gif)
- [cerberus_rush_l_f006-012](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_rush_l_f006-012.gif)
- [cerberus_rush_l_f031-003](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_rush_l_f031-003.gif)
- [cerberus_rush_r_f033-008](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_rush_r_f033-008.gif)
- [cerberus_three_l_f003-009](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_three_l_f003-009.gif)

Strips (6 frames per image; rows: game camera, close-up camera direction, close-up leg side; BEFORE over AFTER):
- cerberus_death_r_f017-024: [b1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_death_r_f017-024_strip_b1.jpg) [b2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_death_r_f017-024_strip_b2.jpg) 
- cerberus_death_r_f036-060: [b1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_death_r_f036-060_strip_b1.jpg) [b2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_death_r_f036-060_strip_b2.jpg) [b3](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_death_r_f036-060_strip_b3.jpg) [b4](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_death_r_f036-060_strip_b4.jpg) [b5](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_death_r_f036-060_strip_b5.jpg) 
- cerberus_hit_r_f000-011: [b1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_hit_r_f000-011_strip_b1.jpg) [b2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_hit_r_f000-011_strip_b2.jpg) 
- cerberus_lap_l_f004-010: [b1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_lap_l_f004-010_strip_b1.jpg) [b2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_lap_l_f004-010_strip_b2.jpg) 
- cerberus_lap_l_f019-003: [b1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_lap_l_f019-003_strip_b1.jpg) [b2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_lap_l_f019-003_strip_b2.jpg) 
- cerberus_lap_r_f021-006: [b1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_lap_r_f021-006_strip_b1.jpg) [b2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_lap_r_f021-006_strip_b2.jpg) 
- cerberus_maul_l_f008-020: [b1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_maul_l_f008-020_strip_b1.jpg) [b2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_maul_l_f008-020_strip_b2.jpg) [b3](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_maul_l_f008-020_strip_b3.jpg) 
- cerberus_roar_l_f058-071: [b1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_roar_l_f058-071_strip_b1.jpg) [b2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_roar_l_f058-071_strip_b2.jpg) [b3](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_roar_l_f058-071_strip_b3.jpg) 
- cerberus_run_l_f029-003: [b1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_run_l_f029-003_strip_b1.jpg) [b2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_run_l_f029-003_strip_b2.jpg) 
- cerberus_run_r_f031-008: [b1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_run_r_f031-008_strip_b1.jpg) [b2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_run_r_f031-008_strip_b2.jpg) [b3](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_run_r_f031-008_strip_b3.jpg) 
- cerberus_rush_l_f006-012: [b1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_rush_l_f006-012_strip_b1.jpg) [b2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_rush_l_f006-012_strip_b2.jpg) 
- cerberus_rush_l_f031-003: [b1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_rush_l_f031-003_strip_b1.jpg) [b2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_rush_l_f031-003_strip_b2.jpg) 
- cerberus_rush_r_f033-008: [b1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_rush_r_f033-008_strip_b1.jpg) [b2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_rush_r_f033-008_strip_b2.jpg) [b3](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_rush_r_f033-008_strip_b3.jpg) 
- cerberus_three_l_f003-009: [b1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_three_l_f003-009_strip_b1.jpg) [b2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/strips/cerberus_three_l_f003-009_strip_b2.jpg) 

Full-size close-ups (every frame; close-up camera direction | leg side, 420 px), AFTER and BEFORE:
- cerberus_death_r_f017-024 AFTER: [1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_death_r_f017-024_full_after_1.jpg) [2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_death_r_f017-024_full_after_2.jpg) 
- cerberus_death_r_f017-024 BEFORE: [1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_death_r_f017-024_full_before_1.jpg) [2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_death_r_f017-024_full_before_2.jpg) 
- cerberus_death_r_f036-060 AFTER: [1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_death_r_f036-060_full_after_1.jpg) [2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_death_r_f036-060_full_after_2.jpg) [3](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_death_r_f036-060_full_after_3.jpg) [4](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_death_r_f036-060_full_after_4.jpg) [5](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_death_r_f036-060_full_after_5.jpg) 
- cerberus_death_r_f036-060 BEFORE: [1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_death_r_f036-060_full_before_1.jpg) [2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_death_r_f036-060_full_before_2.jpg) [3](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_death_r_f036-060_full_before_3.jpg) [4](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_death_r_f036-060_full_before_4.jpg) [5](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_death_r_f036-060_full_before_5.jpg) 
- cerberus_hit_r_f000-011 AFTER: [1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_hit_r_f000-011_full_after_1.jpg) [2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_hit_r_f000-011_full_after_2.jpg) 
- cerberus_hit_r_f000-011 BEFORE: [1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_hit_r_f000-011_full_before_1.jpg) [2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_hit_r_f000-011_full_before_2.jpg) 
- cerberus_lap_l_f004-010 AFTER: [1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_lap_l_f004-010_full_after_1.jpg) [2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_lap_l_f004-010_full_after_2.jpg) 
- cerberus_lap_l_f004-010 BEFORE: [1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_lap_l_f004-010_full_before_1.jpg) [2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_lap_l_f004-010_full_before_2.jpg) 
- cerberus_lap_l_f019-003 AFTER: [1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_lap_l_f019-003_full_after_1.jpg) [2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_lap_l_f019-003_full_after_2.jpg) 
- cerberus_lap_l_f019-003 BEFORE: [1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_lap_l_f019-003_full_before_1.jpg) [2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_lap_l_f019-003_full_before_2.jpg) 
- cerberus_lap_r_f021-006 AFTER: [1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_lap_r_f021-006_full_after_1.jpg) [2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_lap_r_f021-006_full_after_2.jpg) 
- cerberus_lap_r_f021-006 BEFORE: [1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_lap_r_f021-006_full_before_1.jpg) [2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_lap_r_f021-006_full_before_2.jpg) 
- cerberus_maul_l_f008-020 AFTER: [1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_maul_l_f008-020_full_after_1.jpg) [2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_maul_l_f008-020_full_after_2.jpg) [3](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_maul_l_f008-020_full_after_3.jpg) 
- cerberus_maul_l_f008-020 BEFORE: [1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_maul_l_f008-020_full_before_1.jpg) [2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_maul_l_f008-020_full_before_2.jpg) [3](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_maul_l_f008-020_full_before_3.jpg) 
- cerberus_roar_l_f058-071 AFTER: [1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_roar_l_f058-071_full_after_1.jpg) [2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_roar_l_f058-071_full_after_2.jpg) [3](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_roar_l_f058-071_full_after_3.jpg) 
- cerberus_roar_l_f058-071 BEFORE: [1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_roar_l_f058-071_full_before_1.jpg) [2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_roar_l_f058-071_full_before_2.jpg) [3](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_roar_l_f058-071_full_before_3.jpg) 
- cerberus_run_l_f029-003 AFTER: [1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_run_l_f029-003_full_after_1.jpg) [2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_run_l_f029-003_full_after_2.jpg) 
- cerberus_run_l_f029-003 BEFORE: [1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_run_l_f029-003_full_before_1.jpg) [2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_run_l_f029-003_full_before_2.jpg) 
- cerberus_run_r_f031-008 AFTER: [1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_run_r_f031-008_full_after_1.jpg) [2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_run_r_f031-008_full_after_2.jpg) [3](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_run_r_f031-008_full_after_3.jpg) 
- cerberus_run_r_f031-008 BEFORE: [1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_run_r_f031-008_full_before_1.jpg) [2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_run_r_f031-008_full_before_2.jpg) [3](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_run_r_f031-008_full_before_3.jpg) 
- cerberus_rush_l_f006-012 AFTER: [1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_rush_l_f006-012_full_after_1.jpg) [2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_rush_l_f006-012_full_after_2.jpg) 
- cerberus_rush_l_f006-012 BEFORE: [1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_rush_l_f006-012_full_before_1.jpg) [2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_rush_l_f006-012_full_before_2.jpg) 
- cerberus_rush_l_f031-003 AFTER: [1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_rush_l_f031-003_full_after_1.jpg) [2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_rush_l_f031-003_full_after_2.jpg) 
- cerberus_rush_l_f031-003 BEFORE: [1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_rush_l_f031-003_full_before_1.jpg) [2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_rush_l_f031-003_full_before_2.jpg) 
- cerberus_rush_r_f033-008 AFTER: [1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_rush_r_f033-008_full_after_1.jpg) [2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_rush_r_f033-008_full_after_2.jpg) [3](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_rush_r_f033-008_full_after_3.jpg) 
- cerberus_rush_r_f033-008 BEFORE: [1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_rush_r_f033-008_full_before_1.jpg) [2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_rush_r_f033-008_full_before_2.jpg) [3](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_rush_r_f033-008_full_before_3.jpg) 
- cerberus_three_l_f003-009 AFTER: [1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_three_l_f003-009_full_after_1.jpg) [2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_three_l_f003-009_full_after_2.jpg) 
- cerberus_three_l_f003-009 BEFORE: [1](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_three_l_f003-009_full_before_1.jpg) [2](https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_fix/cerberus/full/cerberus_three_l_f003-009_full_before_2.jpg) 

Supporting Blender renders of the same frames (Workbench; he is drawn there at the look scale 0.55 only, so the in-game takes above are the reference): `blender/strips/` and `blender/full/` in this folder.
Gate outputs: `gates/before/`, `gates/after/`, `gates/table.md`.

## Review

**Self-review (§13/§23, every frame at full size).** I read the full-size close-up sheets of every frame of every fixed range, plus the in-game strips.
- death R: the leg lifts off at f40-41, the upper leg comes forward and up to its 63 deg reach at f44, and the paw tucks under the chest. It reaches forward under the heads and settles into the source end pose by f56. No shoulder, elbow or wrist damage at any frame.
- The 63 deg reach at the game camera: the leg is drawn up and forward under the chest and the left head. From about f44 it is hidden behind the heads, where it reads as the leg folding under him. The one-frame pop of the source (planted leg gone in one frame at f51) is gone.
- run, rush and lap seams: the paw folds and flattens over 4-6 frames, with no curl-then-snap. The seams flow, and the in-game takes show the curled paw is gone at the game camera.
- maul L: one smooth raise f9-f18, elbow below the shoulder, no inversion. The crease along the raised upper leg (side, f15-f20) is the same in the source.
- hit R, roar L, three L, death R f17-24: snap trims only, no visible change.
- A jagged edge on the back seen in the side views of death R from f50 is the mane/spine mesh. It is the same in the source.

**Independent reviewer (fresh agent, effort xhigh, judged the in-game strips and full-size sheets cold):** all 14 jobs OK, no flags. "Every pop the authors described is gone from the AFTER game-camera rows, and the replacement motion reads as natural for a big hound." Its notes, not flags:
- death R f48-55 (close-up only): the R paw rides 0.29-0.34 rig units above the floor during the collapse. The source peaks at 0.27, and its own end pose leaves this paw at 0.20. Hidden behind the heads at the game camera.
- death R: at the game camera the leg drops out of view about 6 frames earlier than in the source (f44 rather than f50), reading as the leg folding under him.
- Small paw hovers and sinks of 0.05-0.07 in lap R, hit R and rush L. They are the same in before and after and are not visible at the game camera.

## Left for AMSA

- Judge the death R reach (63 deg at f44) at the game camera. To me it reads as the leg folding under him, and the reviewer agreed. If you want the leg to stay in view longer, say so and it can be re-keyed.
- Pre-existing and left as authored, per the audits (flipscan NO). On landing, land f3 and pounce f65 settle the paw 33 deg in one frame. Toe flips at land f2, pounce f64 and leap f29.
- Source paw sinks are unchanged: run L f6 (0.05) and rush L f6-7 (0.07 rig units), under the floor for a frame or two. Not visible at the game camera.
- Nothing merged: branch `arm-fix-cerberus` is pushed for you to review.
