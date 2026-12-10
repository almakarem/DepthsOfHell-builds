# Lucia, the Fallen Star: package (part 1: fixes, voice, foley)

Code: tripo-rigs-lucia e63111f, on gate B k10c (a2989fd). Rig b17 (lucia_tripo.glb), clips bake k12 (lucia_clips.glb). Bakes k11 and k12 differ only in the kneel's sink and the standup. k12 moves the fist forward late (k squared), because in k11 the pommel rose to her face as she stood: 5.4 cm from her halo at standup 0.50 s, which failed the 8 cm own_clips_only test. The before/after page and the dive and robe sheets are from k11. The kneel and standup sheets are from k12.
Status: the 3 fixes, her voice and her foley are done. Her VFX, before/after takes and showcase are NOT done yet (handoff\lucia_pkg_20261210.md has the plan).

## The 3 fixes

| fix | what changed | evidence |
|---|---|---|
| 1. Robe side slit (dark oval at hip level) | Tripo baked the slit's hollow under each tasset into the robe texture as deep shade. rig_a.py `robe_paint` (FEAT lucia, `LU_ROBE_PAINT=off` = old look): the 57 + 55 dark faces in the box take the UVs of the nearest robe face round them that is at least 0.52 bright (a quarter-size copy of that face's UVs, so the cloth's grain varies face to face). UVs only: no vertex, weight or texture change. | `fixes/fixes_before_after.jpg` (standup f8, constellation f94, death f26 at yaw 90), `fixes/robe_slit_closeup_before_after.jpg` (top before, bottom after: constellation f94, death f26, dive f30, kneel f52, standup f8), in Godot from the side: `fixes/ingame/side_standup.jpg` (yaw 90/90/-90), `fixes/ingame/side_const.jpg` (yaw 70/90/-70) |
| 2. Dive f26-32 lowest primary read as a pale rod | dv_crouch keys the wing_tip folded 20 degrees in behind the raised wing (`LU_DVTIP`, an explicit tip may now go below 0). Fanning it out (+22) stood it further off (0.313 m). Strut gate, dive at yaw -45: 0.308 m (8 poses over the 0.25 bar) -> 0.243 m (0 over); yaw -70 0.260 m. | `fixes/fixes_before_after.jpg` (dive f30), `fixes/sheets/sheet_dive_s*.jpg`, `fixes/ingame/dive30.jpg` (yaw -45/0/45) |
| 3. Kneel: sword hidden between her legs | The plant's fist target was 0.30 U forward of a chest leant 32 degrees, whose own down axis runs back toward her hips, so the sword stood behind her knees. Now 1.2 U forward (KP x 0.10, y -1.2, dy -0.1) and the sink carries the fist forward with it, late, once she leans in. Blade point-down 0.35 m in front of her forward knee, tip 0.03 m off the floor, pommel at 1.43 m (her chest 1.46 m) under both hands. | `fixes/fixes_before_after.jpg` (kneel f60 at yaw 0/45/-45/90, zoom 8), `fixes/sheets/sheet_kneel_s*.jpg`, `fixes/sheets/sheet_standup_s*.jpg`, `fixes/ingame/kneel.jpg` (yaw 0/45/-45: the blade reads at all three) |

Every-frame sheets of the touched clips (kneel, standup, dive; robe_paint touches every clip only in texture): `fixes/sheets/` (zoom 8, game pitch at yaw 0/45/-45, upper side, lower side). Gate numbers are in `fixes/gates.txt`.

Accepted, new: kneel arm_across.l 10-11 cm (cap 0). Both hands sit on a centred pommel in front of her chest. Moving the sword left or further out left 7-12 cm in every try. The deltoid does not balloon in the upper-side views.

## Voice

- **Request:** builds_mccams `audio_req/lucia_voice/lucia_voice.json` (22ccf48), in Aria's format: 11 shouts and 14 efforts. Her voice is guardian_female with her own voice_fx (pitch 1.02, a wide chorus, a long cathedral echo).
- **First takes (74f1cb5):** 25 of the 33 shout takes spoke the long stage direction aloud (7.6-14.9 s for 1.5-3 s lines).
- **Retakes:** requested with a short tag (`lucia_voice_retakes.json`, d96eefe), delivered in 884648e.
- **Rise:** its inner pauses over 0.4 s were cut to 0.3 s with 15 ms crossfades. Raw lengths 3.8 / 4.5 / 4.1 s.

In the game:
- 33 shouts, `voice_lucia_shout_<line>_0..2` (mobs.json minibosses.lucia.shouts): star_lance, starfall, halo, lucia_dive, lucia_feathers, lucia_constellation, enraged lucia_supernova and lucia_eclipse, enrage (her taunt), plus fade and rise. lucia.gd calls `_shout("fade")` as she kneels and `_shout("rise")` as she stands.
- 14 efforts, `vox_lucia_*` (grunt x4, hurt x3, roar x2, breath x2, death x2, last_breath), each the best of 3 by gen_efforts.py's rule. data/guardian_sounds.json gives her the voice kit.

Listen-check: `voice/lucia_voice_qa.png` (waveforms) and `voice/lucia_voice_qa.txt`. All 47 files pass: no clipping, no lead or tail silence, none quiet.
- Shouts: -19 to -21 dB RMS, peaks 0.57-0.77.
- Efforts: grunt/hurt -17 dB, roar -14, breath -26, death -16, last breath -22.
- death_1 runs 2.34 s raw, over its 2.2 s, and plays 2.58 s.

## Foley (existing library only; data/guardian_sounds.json lucia)

| moment | sound |
|---|---|
| steps | gd_step_light_boot (light armoured boots) |
| whoosh | gd_whoosh_sword |
| cloth (her feathered wings and robe) | gd_cloak_swish -14 (not Aria's leathery beat) |
| dive / feathers / eclipse wing beats | gd_wing_flap pitched 1.18, -9 |
| lance:hit | gd_isaac_hit_ray x1.12 (the hum of a light thrust) |
| starfall:cast / :hit | holy_cast x1.1 / gd_isaac_hit_brimstone x1.2 |
| shard:hit (halo) | gd_aria_mirror x0.88 (a glassy shatter) |
| constellation:cast / :hit | gd_aria_charm x1.1 (a chime) / gd_isaac_hit_sunburst x1.15 |
| supernova:cast / :hit | cast_holy x0.9 / gd_isaac_hit_ring x0.85 |
| eclipse:hit | impact_void x0.9 |
| feathers:hit | gd_evelyn_hit_wings x1.08 |
| dive:hit | gd_evelyn_hit_oath (the sword stabbed down on landing) |
| kneel:step_l | gd_body_knees_light (her knee meets the floor) |
| death | drop/sword gd_drop_sword_steel, the light kit's fall |

New sounds wanted (not made):
- a feathered wing beat (soft, airy; today a pitched-up leathery flap);
- the sword point grinding into stone at the kneel;
- a falling-star whistle ending in a chime for starfall;
- a crystalline halo-shard shatter;
- a swelling supernova roar of light;
- a cold low eclipse hum.

## Tests

`fixes/tests.txt`, all run with `--retries 0`:

1. On k11: `--only=guardian,vfx,cast_fx,joint_lock,held_stow,own_clips_only,skinning,mob_models,clip_events,spring_jumps,second_circle,first_circle,third_circle,miniboss`. The vfx groups covered Isaac, Aria, Lazarus, Lazarus chained, Evelyn, Evelyn judged, Malakar, Lilith, Ravus and the orphans.
   - Result: 1059 ok, 1 FAIL. The failure was the blade-to-halo clearance in standup (0.054 m).
2. On k12: `--only=own_clips_only,guardian_clips,clip_events,lucia`.
   - Result: ALL TESTS PASSED, 234 ok. The nearest blade-to-halo is now 0.097 m (starfall), so the standup no longer comes closest.
   - The rerun covers only the groups that test clips. k12 changed only the kneel and standup clips.
3. SCRIPT ERROR / Parse Error lines: 0 in both runs.

## Not done yet

Her VFX (the fallen-star palette: starfall, shard, lance, constellation, supernova, eclipse), the independent vfx-review scores, before/after clips, the showcase, and the section 13 self-review of the VFX. The plan is in handoff\lucia_pkg_20261210.md. Nothing in this part touches shared code, so no shared before/afters are needed for it.
