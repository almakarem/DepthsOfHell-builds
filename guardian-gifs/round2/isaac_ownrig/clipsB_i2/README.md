# Isaac (the Watchman) - own clips, round clipsB_i2

Rig: build b8, not changed. Caps not changed.
Code: DoH_rigs_c branch `tripo-rigs-isaac` at dca8c46 (clips, audio import, game fixes, test).
Changed clips: roar, sermon, pages, ray. Every other clip is baked again from the same code and passed the same gates.

## Gate numbers
| check | result |
|---|---|
| CAPWARN | **0** |
| prop gate 60 fps, all 14 clips (body, floor, staff vs hat brim / pouch / waist, rosary, stowed staff) | **0 crossings**, CROSS_CLIPS_WITH_FAULTS 0 |
| floor (body or a prop under the floor, tol 5 mm) | **FLOOR_TOTAL 0** |
| death plant | kept: hips land **f93**; worst foot slide before landing **0.9 cm/frame** (f77, the planned right step); worst foot miss 0.1 cm |
| events | data/guardian_events/isaac.json regenerated: 73 moments, no kind without a sound (new: ray hit, stow x4) |
| Godot import | OK |
| tests (11 groups: guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, first_circle_guardians, guardian_clips, clip_events, guardian_death_props, miniboss) | **404 ok, 0 FAIL, ALL TESTS PASSED** (3 new Isaac checks in clip_events; run again on dca8c46) |

Proof: proof/gate_summary.txt (with the death travel), proof/prop_gate.json, proof/tests.txt, proof/events.txt.

## Reviewer notes
**A1. Sermon, pages, ray read as idle - FIXED.** Each has a clear beat at zoom 12, the staff head up, 0 crossings (pages/, the zoom 12 column; the take stills).
- Sermon: the staff raised high in his fist (head back, left hand lifted), then brought down and planted before him with a lean and a nod, the left hand pointing out; a second raise and plant. In game the hold (4 s) now goes on from the plant and the clip starts over when it ends (mobs.json isaac_sermon `hold_seek` 0.42, `hold_loop`): before, he stood frozen in the clip's last frame for the rest of the hold (2.6 s; seen in the FIGHTLOG of the first take this round).
- Pages: a sweep with the body turning: wound round to his right (staff tipped back over his shoulder, left hand across), then turned through to his left, the staff swept across before him and out to his left, its head high, the left hand flung out with the pages.
- Ray: a braced wide stance; the wind-up (staff drawn back and up, body turned away), then the staff thrust out, its head aimed forward at the foe and held there the whole channel, the beam's push rocking the trunk and the fist. In game the hold carries the clip on from the strike (mobs.json isaac_ray `hold_seek` 0.42, `anim_rate` 0.9; FIGHTLOG: the beam shows clip 1.69-3.8 s of 4.0, all of it aimed). Before, the hold restarted the clip from rest, so the beam showed the wind-up again.

**A2. Roar near-T-pose - FIXED.** Head thrown back, chest out, the staff raised overhead (tipped over his head, its foot out past his right side, so it clears his chest), the left fist clenched and drawn up before his shoulder (pages/gB_roar_*).

**A3. Run - kept as it was** (not changed this round).

**B. Body over a barrel in the last still - placement, FIXED in the take.** The death clip does travel: lying, his hips are 1.0 m and his head 1.8 m from where he stood (to his front-left; proof/gate_summary.txt DTRAVEL). The travel is kept. In the last take the barrel stood about 1 m from him when he died, so it was where he stood. The new take is filmed in open floor: `--open` picks the spot in the room farthest from props and walls (FIGHTLOG_OPEN: 8+ m clear), and before the hit and the death a cut (`regroup`) puts him back there, because his rapture teleport and the chase moved him to a wall and a doorway in two trial takes.

**C. Audio - FIXED (imported, nothing generated).** From builds claude/project-thread-mccams c4f390b, audio_req/isaac_voice_out/:
- 24 shouts (8 x 3) through tools/voice/process_voices.py (his voice_fx: pitch 0.97, aecho, loudnorm -19): assets/audio/voice_isaac_shout_<key>_0..2.mp3; raws in tools/voice/raw/isaac_shout_*. mobs.json isaac.shouts: the 7 moves + enrage, 3 lines each (ids _0.._2, no gap); voice_script.json rebuilt (all recorded).
- 14 effort files picked from the 3 candidates by gen_efforts' own rule (length inside `seconds`, then loudest) and run through its trim/level chain (the candidates were put where gen_efforts looks for them, so it recorded 0 characters): vox_isaac_grunt_1..4, hurt_1..3, roar_1..2, breath_1..2, death_1..2, last_breath; raws in tools/voice/raw/vox_isaac_*. Two picks run outside the kind's length (grunt_3 1.30 s, hurt_1 0.92 s; every candidate of those was long).
- data/guardian_sounds.json isaac: kits light + voice (the silent grunt/roar/breath entries dropped).
- Foley stand-ins (tools/derive_guardian_foley.py, from takes in assets/audio): gd_step_boot (4, booted step), gd_coat_swish (3, cloth), gd_rosary_beads (3, chain), gd_drop_staff_iron (2, drop/staff + bounce), gd_stow_clack (2, new `stow` moment at the start and end of ring and brimstone, when HeldStow swaps the staff and the rosary), gd_isaac_hit_sunburst / pages / ring / brimstone / ray (2 each, his spells' own sound at the cast clip's hit frame, `<spell>:hit`, about 3 dB under what lands at the target).
- No doubling: Enemy.cast_voiced now also covers the sunburst: the first flare's stock impact_holy at him is left out when his clip sounds `sunburst:hit` (the second set of rays keeps it). Pages and brimstone (circles), the ring (its fire lands round him as the spell itself) and the ray have no stock sound at the caster; the windup cue is only the quiet generic one; the light kit's `cast` stays silent. clip_events test: his voice/steps/beads/coat/stow/drop/spell hits sound, the sermon and a bare "hit" do not, no stock flare at him, and the stock flare returns without his events.

## Pages, video, take
- pages/: roar, sermon, pages, ray at zoom 12 and 8 at the game camera plus medium close-ups (upper/lower x front/game/side/back), every 8th frame.
- isaac_clips_review.mp4: every clip, game camera and front side by side.
- isaac_ingame_take_zoom8_sound.mp4: zoom 8, 60 fps, with sound: 35.9 s, open floor (FIGHTLOG_OPEN 10.9 m clear); rapture 7.13 s, sunburst 8.75 s, pages 11.12 s, sermon 13.13 s (its hold loops), ring 19.05 s, brimstone 21.18 s, ray 23.48 s, the cut to open floor 27.70 s, hit 28.90 s, death 31.52 s; sound mean -17.1 dB, peak -0.1 dB.
- isaac_ingame_take_stills.jpg: a frame of each.

## My pass at the bar
Done on the pages and the take: the four changed clips each read as their own move at zoom 12; staff head up throughout; no limb or staff through the body or coat at the bar.

## Accepted minors
- In the pages sweep the staff passes in front of his chest at an angle; at the game camera its head shows out to his left (f36-f48), but from some facings it is behind his hat for a few frames.
- Stowed staff stands 10-20 cm off the back in ring/brimstone (unchanged, not visible at the game camera).
- Death stagger f24-59 is slow (unchanged).
- The take has a cut before the hit and death (the regroup into open floor).

## NOT FIXED
- None.
