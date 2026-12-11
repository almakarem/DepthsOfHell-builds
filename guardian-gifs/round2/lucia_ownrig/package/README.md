# Lucia, the Fallen Star: package (part 1: fixes, voice, foley)

Code: tripo-rigs-lucia e63111f, on gate B k10c (a2989fd). Rig b17 (lucia_tripo.glb), clips bake k12 (lucia_clips.glb). Bakes k11 and k12 differ only in the kneel's sink and the standup. k12 moves the fist forward late (k squared), because in k11 the pommel rose to her face as she stood: 5.4 cm from her halo at standup 0.50 s, which failed the 8 cm own_clips_only test. The before/after page and the dive and robe sheets are from k11. The kneel and standup sheets are from k12.
Status: the 3 fixes, her voice and her foley are done. (Part 2 below has her VFX; its "Fix round" section the 2026-12-11 dive/eclipse/feathers fixes.) Her VFX, before/after takes and showcase are NOT done yet (handoff\lucia_pkg_20261210.md has the plan).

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

## Her VFX

Done in part 2 below (her effects, the score history, before/after, showcase, the section 13 review, tests). The foley table there replaces this part's.



# Part 2: her look (VFX), her six new sounds, before/after, showcase

Code: tripo-rigs-lucia 81ab74c (on e63111f); fix round 6157d15, fix round 2 bf7d2d3. Effects: `scripts/combat/lucia_fx.gd` (class LuciaFx), hooked only from overrides in `scripts/enemies/lucia.gd`; effect sources `vfx/src/_lucia.py`, `_lucia_recolour.py` and 13 `VFX_Lucia_*.py`, one new texture `T_LuciaShards` (a greyscale copy of T_AmsaIceShards). **No shared code changed**, so no shared before/afters are needed. `LUCIA_FX=0` (or the Classic look) draws her old look: every BEFORE take below is that.

## Her colour: fallen star

Cold starlight: silver-white at its brightest (240/244/255), pale gold in its body (255/236/173), cooling to a little violet (166/133/204) over a deep-violet dark body (56/40/74). Her effects were made from Isaac's (value-mapped by `_lucia_recolour.py`: bright -> silver-white, mid -> pale gold, dark -> violet), then redrawn by hand where a star is not a stone. Apart from every other Guardian: Isaac's warm gold has no violet and no silver; Evelyn's violet is a saturated purple with no gold; Lazarus's soul-blue is far bluer. Test: no fire orange or red in any of her effects.

No light anywhere: no Light3D, no `Effects.light_flash`, nothing lights her body (tested: her meshes have no emission, no Light3D is added).

## Per move

| move | effect (her look) | casting part | sound |
|---|---|---|---|
| lance (star_lance) | starlight gathers on her sword's point (VFX_Lucia_Charge); the point flares (Flare) and a thrust of light runs out from it in 0.2 s (VFX_Lucia_Lance: violet rim, pale-gold body, thin silver-white core) through the hero and 2 m past him (at least 4 m, never past the warning or the first wall); it holds 0.08 s, then narrows to nothing over 0.32 s while its back end runs out along it (LuciaFx.let_go), small sparks of light left along its line | sword point | lance:hit gd_isaac_hit_ray x1.12 |
| starfall | light on the sword's point; a star (VFX_Lucia_Star: a bright star with a long pale tail standing up behind it) drops straight down from high above onto each circle as it resolves and lands in a Star_Impact (a violet mark and cooling motes left a moment) | sword point (wind-up), stars from the sky | gd_lucia_starfall per circle, its chime on the landing |
| shard (halo) | her halo gathers and flares; 12 pieces of it (VFX_Lucia_Shard: one pale-gold crystal tumbling over a violet shadow, with a violet wake and glints) are flung out on an arc to the ring, each shattering in a small burst (Shard_Burst x1.4) and leaving two fragments glinting on the floor | halo | shard:hit gd_lucia_halo_shatter |
| dive | light on the sword's point as she leaps; **(fix round)** she lands in her own impact (VFX_Lucia_Dive_Impact), not starfall's flare: a silver-white starburst flat on the floor (about 0.2 s), a ring of radial light cracks cooling from silver-white to pale gold and violet, pale feathers thrown outward from round her feet and drifting down, silver dust rolling out low, a cooling violet scorch (plus her own scorch, gone by 3.5 s). Everything is flat or thrown out from round her: nothing stands over her body. No ring (round 2: it read as the supernova's); no falling star (round 11: its tail stood over her body) | sword point | dive:cloth gd_lucia_wing_beat, dive:hit gd_evelyn_hit_oath |
| feathers | light on both wing tips; feathers (VFX_Lucia_Feather: one dark-rimmed pale-gold vane with a white quill, rocking as it flies, shedding down) flung from her wing tips onto each circle; **(fix round)** each dart lands in a small silver-violet burst (VFX_Lucia_Feather_Burst: a white pinch over a violet backing, a small violet splash ring, pale feather fragments thrown up and drifting down for 1.5-2 s with a few glints), then burns there as cold star-fire (VFX_Lucia_Starfire); the stock fire pool and light flash are skipped | wing tips | feathers:cloth gd_lucia_wing_beat, feathers:hit gd_evelyn_hit_wings x1.08 |
| constellation | light on the sword's point; each point of the figure shows a faint star through the wind-up; at the strike shafts of light (Lance) join the stars and each point flares (Star_Impact); the lines let go one after another, narrowing, and each star flares once more as its line goes | sword point, star points | constellation:cast gd_aria_charm x1.1, :hit gd_isaac_hit_sunburst x1.15 |
| supernova (enraged) | light gathers on her halo through the pull (x1.4, in place of the stock motes round her chest); the burst is a ring of star-fire (VFX_Lucia_Nova_Ring, violet smoke wall) no wider than the room round her (Effects.floor_room, tested), a small flare over her halo, a star at her feet and 10 small stars flung out of it to the ring | halo | gd_lucia_supernova (1 s swell into the blast) |
| eclipse (enraged) | each safe spot is a 3 m column of starlight (VFX_Lucia_Pillar; 6 m stood over her body) in a pale-gold ring (LuciaFx.safe_ring); a fragment of the darkened sky (VFX_Lucia_Umbra_Fall: a violet-black disc in a thin silver corona with a long dark tail) drops straight down onto every other circle and lands in VFX_Lucia_Umbra (a short violet billow, pale-violet cracks, a violet ring of light), with her fading violet scorch; **(fix round)** her red warning circles are hushed (LuciaFx.hush, `shaders/lucia_telegraph.gdshader`: the stock subtle fill at about half, a crisp thin 6 cm edge in place of the feathered rim; shape, timing and hit test unchanged; with Telegraph patterns on, the stock patterned warning stays) | halo (wind-up), the falls from the sky | gd_lucia_eclipse_hum |

Every warning of hers is FloorClip'd (stops at the walls). Every effect is real 3D in the world and depth-tested (the Effekseer layers test the depth buffer). Telegraphs are the stock warning shapes, unchanged.

**Stock-eclipse bug fixed in her own copy.** Her eclipse (`Lucia._eclipse_tele`) is her own copy of the stock skyfall's circles. The stock loop tried the hero's own spot again and again while no circle had been laid, so with the hero standing near a safe spot an eclipse could lay no circles at all. In her copy only the first try is on the hero, the rest scatter. The stock skyfall (shared) is unchanged.

## Independent scores (vfx-review, floor 1 zoom 8; ship bar 18/27)

Each round is a fresh, independent scorer (the vfx-review skill) that saw only the strips of that round's floor-1 zoom-8 take. Scores from one scorer to the next swing about +-4 on near-identical effects, so (by the coordinator's rule, 2026-12-11) an effect that scored 18 or more in two rounds or averages 18 over its last three was **frozen** (eclipse, supernova, constellation, feathers), and the last rounds scored only the rest, with **two** fresh scorers averaged.

| effect | r1 | r2 | r3 | r4 | r6 | r7 | r9 | r10 (A / B, avg) | r11 (A / B, avg) | status |
|---|---|---|---|---|---|---|---|---|---|---|
| lance | 14 | 14 | 15 | 16 | 17 | 16 | 19 | 19 / 17, **18** | 16 / 17, 16.5 | **known**: 18.0 avg in r10, 16.5 in r11 (unchanged between them); last three rounds avg 17.8 |
| starfall | 18 | 14 | 22 | 16 | 13 | 19 | 20 | 21 / 17, **19** | 15 / 17, 16 | **known**: 19 avg in r10, 16 in r11 (unchanged between them); last three avg 18.3 |
| shard (halo) | 11 | 17 | 15 | 13 | 18 | 14 | 15 | 15 / 17, 16 | 18 / 17, 17.5 | **known, under 18**: 17.5 (best so far) |
| dive | 19 | 13 | 12 | 16 | 13 | 15 | 14 | 12 / 16, 14 | 13 / 11, 12 | **known, under 18**: 12-14; see the open note below |
| feathers | 17 | 18 | 19 | 14 | 17 | 20 | 18 | frozen | frozen | frozen, ship (last three avg 18.3) |
| constellation | 17 | 17 | 21 | 20 | 20 | 16 | 23 | frozen | frozen | frozen, ship (last three avg 19.7) |
| supernova (enraged) | 20 | 21 | 20 | 19 | 18 | 20 | 19 | frozen | frozen | frozen, ship (18 or more in every round) |
| eclipse (enraged) | 11 | 21 | 24 | 18 | 21 | 19 | 21 | frozen | frozen | frozen, ship (last three avg 20.3) |

r5 and r8 were checked by eye only (not scored). What changed each round: r2 dark-first bodies, a real dark fall for the eclipse; r3 a lance that ends past the hero, feathers of her own (VFX_Lucia_Feather); r4 a star falling with her dive, no ring on her landing (it read as the supernova's); r5 one tumbling crystal per shard and one rocking vane per feather (a sprite spawned every 2 frames drew bars and starbursts), calmer cracks, a violet eclipse ring; r6 a greyscale crystal sheet (T_LuciaShards) so the pale gold is not turned green; r7 a long pale tail on every falling star and a dark one on the eclipse's falls, falls straight down, violet supernova smoke; r8 no ring on her flares (one ring was on every move), fewer shard fragments, smaller eclipse smoke, a pale-gold safe ring, no star riding her sword in the dive (it lit her body); r9 a bigger dive star; r10 a wider lance, a violet rim and white-hot core on each shard, a star-burn left 1.7 s where a star lands; r11 shards on a higher, slower arc, bigger, shattering in a bigger burst; the thrown feathers and debris in the dive (they read as spikes and cubes) dropped. After r11, from the section 13 review: the dive's falling star dropped (its tail stood over her body) and the eclipse's columns cut to 3 m; the final takes are on that.

Scorer verdicts (JSON, with each scorer's frame notes and fixes) are in `scores/` (review4 ... review14).

**Open for the coordinator (still under 18 after the two allowed rounds):**
- **dive** (r11 avg 12; superseded by the fix round below: she now lands in her own impact). Both r11 scorers: the dive's falling star was not seen coming from the sky at zoom 8 and showed as a white column over her body as she landed (a rule flag, also the section 13 must-fix), and the landing (Star_Impact) is the same flare as starfall's. Fixed for the rule: the star was dropped, so the final dive is her sword glint, the big impact and her scorch, with nothing over her body; that final dive was **not re-scored** (the two rounds were used) and its look stays plain. The next fix would be a dive-only crater of its own (not starfall's flare) and a short, wide meteor landing 0.2 s before her, off her body.
- **shard** (r11 avg 17.5): its landing ring (Shard_Burst's thin floor ring) reads like a telegraph and a few land against the wall; the next fix would drop that ring and keep the floor shatter only.
- **lance** and **starfall** were unchanged between r10 (18, 19) and r11 (16.5, 16): scorer spread. Lance's flags: a thin beam with little coming off it, a flat flare card at the point. Starfall's: same flare on each landing, little left behind.

## Fix round (2026-12-11, after the coordinator's z8 check)

Three effects only: dive, eclipse, feathers. Lance, starfall, shard, constellation, supernova and death are untouched. Not re-scored (the coordinator checks at z8, then Fable). Evidence strips in `vfx/fix_round/`: `z8_previous_vs_fixed_<move>.jpg` (top row: the take shipped in part 2, bottom row: this round; floor 1 zoom 8, real game lighting) and `z8_before_after_<move>.jpg` (top: her old stock look, bottom: this round).

| move | the flag | what changed | z8 evidence (bottom row) |
|---|---|---|---|
| dive | nearly empty at z8 (+1.40/+1.70: a faint ring and a dark scorch) | new **VFX_Lucia_Dive_Impact**, played by LuciaFx.land for the dive in place of Star_Impact: a silver-white starburst (T_AmsaStar) flat on the floor for about 0.2 s over a violet backing, a ring of radial cracks of light in the floor (T_LuciaCracks since round 2, white for about 0.1 s, cooling to pale gold and violet, about 3.4 m), 14 pale feathers (with dark edges) thrown outward from 0.6-0.8 m round her feet and drifting down for 1.5-2 s, silver dust rolling out low in a ring, cooling motes and a violet scorch left 2.5 s. Everything is flat on the floor or thrown out from round her, so nothing stands over her body and nothing lights her; no falling-star tail (the optional tail was left out: round 11's tail stood over her). It is not starfall's flare: no upright flash, splash or ring | `z8_previous_vs_fixed_dive.jpg`: +1.50 the floor starburst, +1.70 the crack ring and feathers leaving, +2.00/+2.40 feathers drifting out and down |
| eclipse | the red warning discs very opaque and numerous, loud (+1.40, +2.20) | her eclipse circles get her own warning material (LuciaFx.hush, `shaders/lucia_telegraph.gdshader`): the stock subtle fill at half strength, and a crisp 6 cm edge in place of the feathered 0.5 m rim; the landing pop is halved too. Only the look changes: the shape, timing, FloorClip and hit test are the Telegraph's own. With the Telegraph patterns option on (accessibility) the stock patterned warning is kept. The dark falls and the 3D smoke are unchanged | `z8_previous_vs_fixed_eclipse.jpg`: +0.40 and +1.40 thin red outlines with a faint fill instead of solid red discs |
| feathers | the follow-through (+1.80) just a few faint sparkles | new **VFX_Lucia_Feather_Burst**, played where each dart lands (LuciaFx.feather_burst, timed to the circle's resolve): a white pinch over a violet backing, a small violet splash ring, 10 pale feather fragments with 7 dark-edged ones thrown up and drifting down for 1.5-2 s, delayed glints and lilac down, a small violet mark | `z8_previous_vs_fixed_feathers.jpg`: +1.10/+1.30 the bursts, +1.60/+1.80 fragments drifting round each circle |

**Fix round 2 (coordinator, 2026-12-11: feathers passed; two tweaks).** Strips `vfx/fix_round/z8_round1_vs_round2_{dive,eclipse}.jpg` (top: round 1, bottom: round 2; floor 1 zoom 8).
- **Dive cracks read as white zig-zag lightning arcs.** Now cracks of light IN the floor: a new texture `T_LuciaCracks` (T_Crack01's main runs only: its alpha blurred and thresholded so the hair-thin twigs go, then widened and softened; recorded in `vfx/texture_prompts.json`), one decal flat on the floor plane, depth-tested, white for about 0.1 s (6 frames), then pale gold, then violet. The second jagged crack layer and the floor glints (streak sparks that read as arcs) are gone, and the scorch uses the same soft cracks. The impact's size is kept inside the room round her (Effects.floor_room, as the supernova's ring), so its cracks never run out past a wall. Its feathers are bigger (0.34 x 0.6) and softer (lower glow, softer alpha), so they read as feathers, not white dashes.
- **Eclipse: the safe spots' crisp white outline.** The safe spot's floor ring in VFX_Lucia_Pillar and LuciaFx.safe_ring are now pale violet-silver at about 60% alpha (they were pale gold added on the pale floor, which read as pure white). Shape, timing, FloorClip and the accessibility pattern are unchanged; the red warnings' half fill stays.
- Round 2 re-renders (takes z_*): the dive and eclipse clips on all three cameras, `vfx/sheets_floor1_zoom8/lucia_{dive,eclipse}.jpg`, `vfx/fix_round/z8_before_after_{dive,eclipse}.jpg`, the phone cut (20.6 MB) and the showcase (17.2 MB) with its contact sheet. Import 0 errors, all 15 md5 OK; vfx_lucia (t_vl_fx5, `--retries 0`) ALL PASSED, 0 SCRIPT ERROR; every take log 0 SCRIPT ERROR. Code bf7d2d3.

Self-check at z8: nothing of the three is drawn over her body (the dive's starburst and cracks are flat on the floor, depth-tested under her robe; its feathers start 0.6 m out). One note: in this round's floor-1 eclipse take a circle happened to fall where she stood, so its (unchanged) violet ring and smoke surround her at +1.40-1.80; that is the stock circle placement, not this round's change.

Re-rendered with these takes: `vfx/clips/lucia_{dive,eclipse,feathers}_{floor1_zoom8,floor7_zoom8,floor7_zoom12}.mp4`, the phone cut `vfx/lucia_before_after_phone.mp4` (19.6 MB, every move, all three cameras), the showcase `vfx/lucia_showcase.mp4` (16.4 MB) and `vfx/lucia_showcase_contact.jpg`, and `vfx/sheets_floor1_zoom8/lucia_{dive,eclipse,feathers}.jpg`. Before takes are the same LUCIA_FX=0 takes as part 2.

Tests (`--retries 0`): after every effect build the Godot import was re-run (0 errors) and all 15 `effects/VFX_Lucia_*.efkefc` matched their `.godot/imported` source md5. vfx_lucia alone (t_fx1, t_fx2) and `--only=vfx,cast_fx,vfx_lucia` (t_fix: every Guardian's vfx group, 248 ok): ALL TESTS PASSED, 0 SCRIPT ERROR, 0 Parse Error. (This branch has no group named cast_fx; the vfx groups ran.) New vfx_lucia checks: 15 effects built and listed; the dive lands in VFX_Lucia_Dive_Impact, not Star_Impact or the nova ring; the eclipse warnings are hushed; the feather burst plays. Every take log: 0 SCRIPT ERROR.

Code: `vfx/src/VFX_Lucia_Dive_Impact.py`, `vfx/src/VFX_Lucia_Feather_Burst.py` (+ recipes, efkefc, efk, effects/ copies and their .import), `shaders/lucia_telegraph.gdshader`, `scripts/combat/lucia_fx.gd`, `scripts/enemies/lucia.gd`, `tests/run_tests.gd`, both `vfx_manifest.json`. No shared code changed.

## Final fix (2026-12-11, after the manager's final check)

Five items. Strips in `vfx/fix_round/` (top row: the previous final take (z_f1z8, the shipped bake), bottom row: the final take; same fight, same seed). Times are offsets from the move's start in the take logs.

| item | the flag | what changed | evidence |
|---|---|---|---|
| 1 feather dart impacts | 2-3 crisp concentric white-pink rings | VFX_Lucia_Starfire: the crisp white 'Flash run' shock ring is gone and the star band is now ONE soft violet ring (about 50% alpha (135/255) at its centre line, feathered to 0 on both edges, a 0.32 m band). VFX_Lucia_Feather_Burst: its own splash ring is gone (the circle's one ring is the star-fire's). Fragments, glints and star-fire kept | `final_fix_1_feathers.jpg` |
| 2 lance end, supernova feet | crisp white floor ring; thin white ring round her feet lingering; pale cup segments in the fading beam | VFX_Lucia_Star_Impact (lance end, supernova feet, starfall, constellation): its floor ring is now soft violet (172,146,226) at 50% alpha, a wide soft band (thickness .42 was .18), glow .7 (was 1.3), life 9 frames (was 14), so it is gone by about +0.15 s. The fading lance's white cup shapes were VFX_Lucia_Flare's ray crowns used as specks along the beam; now small pale-gold motes (Effects.burst) instead. The supernova's thick white flash is unchanged | `final_fix_2_lance_supernova.jpg` |
| 3 eclipse windup | the sword hangs point-down for about 0.6 s | lucia_eclipse windup only (frames 0-44): the sword arm's ready pose is now upper arm 35, out 75, elbow 10, roll 45, wrist -10 (was 40, 75, 20, 0, -35), so the blade is held above horizontal, point up and out, for the whole windup (blade elevation +32 to +50 degrees on frames 8-44; was +48 falling to -15). Everything after the windup is bone-identical | `final_fix_3_eclipse.jpg`, `final_fix_3_eclipse_blender.jpg` (left: previous, right: final, Blender) |
| 4 audio | phone cut true peak +0.7 dBTP | phone cut and showcase re-encoded through a true-peak limiter (4x oversampled alimiter, ceiling 0.82, level unchanged) | see Peaks below |
| 5 far wing, dive | far wing reads as a stiff pale plank behind her head at 3/4; dark violet upright slabs in the dive | idle, walk and run: both wings splayed -25 degrees down-out and -25 degrees forward (one `splay` term in the wing pose), so at a 3/4 yaw the far wing shows its feathered face beside her head instead of its edge behind the halo. VFX_Lucia_Dive_Impact: feathers narrowed and tapered (0.13 x 0.5 to 0.05 x 0.36, was 0.34 x 0.6) and the dark-violet 'Feather edges' layer dropped | `final_fix_5_wing_dive.jpg`, `final_fix_5_wing_blender_yaws.jpg` (previous vs final idle, walk, run at yaw -60..+60, Blender), `final_fix_5_wing_ingame_stills.jpg` (in game, three Lucias at 3/4 yaws: idle, walk, run, eclipse windup) |

Gates on the final bake (vs the previous bake): clearance, eclipse blade to skull 0.472 m and to halo 0.476 m (>= 0.08), every clip's clearance unchanged; CAPWARN 3 (the same three as before, constellation/supernova shoulder_back.l 33 > 30); prop gate floor 0 frames, the only changed line is the eclipse two-hand grip (arm_l clearance 0.005 to 0.008 m); strut STRUT_FAILS 37 (previous 38; all robe/constellation, none new), wing 0 fails at every yaw (worst 0.127 m at yaw +45); limb LIMB_TOTAL 5990 (previous 6206: eclipse 808 to 789, idle 544 to 527, run 160 to 130, walk 230 to 191); slide unchanged on eclipse, idle, walk, run; pops identical to the previous bake except constellation 39 to 40 frames over 0.03 m (eclipse worst 0.202 to 0.200; idle and walk 0). Guardian events regenerated (`data/guardian_events/lucia.json`).

In game (`final_fix_5_wing_ingame_stills.jpg`, floor 7, three Lucias turned to different 3/4 yaws): the far wing now shows as a feathered wing beside her head in idle, walk and run, not a pale edge behind the halo; at the eclipse windup the blade is out at shoulder height.

Peaks (ffmpeg ebur128, true peak): phone cut **-1.9 dBTP** (was +0.7), -15.8 LUFS integrated; showcase **-2.3 dBTP** (was -0.3), -15.6 LUFS. The limiter (alimiter at 4x oversampling, ceiling 0.70) runs on the final mix in `phone.py`/`showcase.py`; the phone cut's audio is now AAC 128k (96k overshot the ceiling by about 2 dB).

Re-rendered from the final takes ff_f1z8, ff_f7z12, ff_f7z8, ffshow (every take log 0 SCRIPT ERROR): all 24 `vfx/clips/lucia_<move>_<camera>.mp4`, the phone cut `vfx/lucia_before_after_phone.mp4` (21.1 MB), the showcase `vfx/lucia_showcase.mp4` (16.4 MB) and `vfx/lucia_showcase_contact.jpg`. BEFORE takes are the same LUCIA_FX=0 takes as before. (`vfx/sheets_floor1_zoom8/` are from the previous round.)

Tests: after the effect rebuild the Godot import was re-run (0 errors) and all 15 `effects/VFX_Lucia_*.efkefc` plus `lucia_clips.glb` matched their `.godot/imported` source md5. Groups guardian, vfx, cast_fx, vfx_lucia, joint_lock, held_stow, own_clips_only, skinning, mob_models, clip_events, spring_jumps, *_circle, miniboss, `--retries 0` (t_ff2): **ALL TESTS PASSED** (868 ok), 0 SCRIPT ERROR, 0 Parse Error. (An earlier run, t_ff, failed 3 checks while another worker's Godot shared the machine: the inferno's vents, and Lucia starting her lance one frame after rising; both passed unchanged in t_ff2, and no code was changed in between for them.)

Code (tripo-rigs-lucia 90480bc): `vfx/src/VFX_Lucia_{Starfire,Feather_Burst,Star_Impact,Dive_Impact}.py` with their recipes, efkefc, efk and effects/ copies, both `vfx_manifest.json`, `scripts/combat/lucia_fx.gd`, `tools/character_fit/gmoves_c1.py`, `assets/characters/guardians/lucia/lucia_clips.glb`, `data/guardian_events/lucia.json`. No new assets, so no .import files; no shared code changed.

**Final fix 2 (manager re-check, 2026-12-11: items 1-4, the idle/walk/run wings and the dive feathers passed; two leftovers).** Strips in `vfx/fix_round/final_fix2_*.jpg` (top row: the final-fix take, bottom row: this round; same fight, same seed).

| item | the flag | what changed | evidence |
|---|---|---|---|
| far wing in the attack windups | eclipse windup: the far wing a pale upright plank behind her head, through the halo, for about 0.5 s | the same splay as idle/walk/run (wings -25 down-out, -25 forward) now goes into every attack windup where the far wing stood behind her head at 3/4: eclipse windup x1.8 (eased out over the first 140 degrees of the spin so the wing does not pop), lance draw x1.4, dive crouch, constellation stabs x1, starfall lift x1 (starfall's raise is a deliberate wings-up and showed no plank). Not the supernova gather: its wings already sweep forward round her, and splayed they came within 4 cm of her blade (the test 'blade clears her head and halo by 8 cm' caught it), so the supernova is bone-identical to before. Wing bones only; every other bone is identical | `final_fix2_wing_windups_blender.jpg` (top five rows: before, bottom five: after; yaw 30, 45, 60, -30, -45, -60), `final_fix2_wing_windups_ingame.jpg` (in game, three Lucias at 3/4 yaws, eclipse, lance, constellation and dive windups; supernova as before), `final_fix2_eclipse_windup.jpg` |
| hard-edged pale-gold rectangles | lance (sword, beam end), starfall impacts, constellation corners and a pale card over her torso | the emitter was T_AmsaRays used as a 2x2 flipbook: its rays run to the edge of each cell, so every frame was cut square. Two layers used it: VFX_Lucia_Flare 'Ray crown' (the flare at the sword, the constellation's stars and her halo) and VFX_Lucia_Star_Impact 'Light splash' (an upright card at the lance end, every starfall impact and at her feet in the constellation, where it stood over her torso). Both layers are dropped; the release star, bloom, sparks, motes and the soft violet floor ring stay. The lance motes added in the final fix are Effects' round soft particles (not square) | `final_fix2_lance_starfall_constellation.jpg` |

Gates on this bake (vs the final-fix bake): clearance unchanged on every clip (eclipse blade to skull 0.472 m, halo 0.476 m); CAPWARN 3, the same three; prop gate identical, floor 0 frames; pops identical except constellation 40 to 39 frames over 0.03 m (no new pop: an eclipse wing-tip pop at the end of the windup, 0.33 m, appeared with a hard cut to the spin and is gone with the ease-out); slide unchanged; limb LIMB_TOTAL 5836 (was 5990: eclipse 789 to 708, lance 202 to 183, constellation 288 to 242, starfall 728 to 717, dive 580 to 583, supernova unchanged 197); strut wing 0 fails at every yaw, STRUT_FAILS 38 (was 37): one new robe pose, lance f054 at yaw +45, 0.251 m against the 0.25 m bar (1 mm over, robe width 0.037 m; the pre-existing robe fails run to 0.257 m).

One gameplay fix found by the tests: twice in five runs the check "she gets up in her own clip" saw her start a move one tick after rising (the next attack cut the stand-up short). `Lucia._rise` now holds her in recover for the stand-up's length when she rises from chase (a move already under way is not cut). With it, the next run passed.

Re-rendered from the final takes ii_f1z8, ii_f7z12, ii_f7z8, iishow (every take log 0 SCRIPT ERROR): all 24 clips, the phone cut (21.1 MB, **-2.4 dBTP**, -15.6 LUFS) and the showcase (16.4 MB, **-2.4 dBTP**, -15.9 LUFS) with its contact sheet; same limiter. Import after the effect rebuild 0 errors, all 15 `VFX_Lucia_*.efkefc` and `lucia_clips.glb` md5 OK. Tests (t_ii, same groups, `--retries 0`): **ALL TESTS PASSED** (868 ok), 0 SCRIPT ERROR, 0 Parse Error. (On the first bake of this round the test "her blade clears her head and halo by 8 cm" failed at 0.036 m: that is the supernova splay above, taken out.) The strips were cut from an intermediate take whose lance, starfall, constellation and eclipse are bone- and effect-identical to the final one.

Code: `vfx/src/VFX_Lucia_{Flare,Star_Impact}.py` with their recipes, efkefc, efk and effects/ copies, both `vfx_manifest.json`, `tools/character_fit/gmoves_c1.py`, `assets/characters/guardians/lucia/lucia_clips.glb`, `data/guardian_events/lucia.json`, `scripts/enemies/lucia.gd` (tripo-rigs-lucia 48503663).

## Before / after

Every BEFORE is the same fight with `LUCIA_FX=0` (her old, stock look); every AFTER is the final effects. Same seed, same moves, the sound is the after take's.

- Per move, side by side: `vfx/clips/lucia_<move>_floor1_zoom8.mp4`, `..._floor7_zoom8.mp4`, `..._floor7_zoom12.mp4` (8 moves x 3 cameras).
- Phone cut, each move before then after on all three cameras: `vfx/lucia_before_after_phone.mp4` (21.1 MB).
- Showcase (floor 7 zoom 8, hero hidden, the stock pale washes cut): `vfx/lucia_showcase.mp4` (16.4 MB) and its contact sheet `vfx/lucia_showcase_contact.jpg`.
- Final floor-1 zoom-8 strips of every move: `vfx/sheets_floor1_zoom8/`.

## Sounds

Recipes in `tools/derive_guardian_foley.py` (the same layering tool as every Guardian's foley: each layer is a library
take, a varispeed, an ffmpeg filter, a gain and a start time; the mix is cut, faded and levelled). Two new layer options,
used only by these: a pitch **bend** (varispeed running through a few points over the layer) and **rev,** (the layer
reversed, its end placed at its time). Files: `assets/audio/gd_lucia_*.wav`.

| sound (files) | what it is | library files used | wired to |
|---|---|---|---|
| gd_lucia_wing_beat (_1.._4), 0.6 s | feathered wing beat: a cloak whoosh and a soft air swish, a papery feather rustle on top; no leathery membrane snap (Aria's gd_wing_flap had hit_flesh and a low dash) | gd_cloak_swish_1/2 (x0.85-0.97, 250-5000 Hz), gd_cloth_1/2/3 (x0.9, hp 400), impact_wind_1/2/3 (x1.25, 900-7000 Hz, soft attack), page_turn (x0.8-0.95, hp 1500, -14 dB) | dive:cloth, feathers:cloth, eclipse:cloth (was gd_wing_flap x1.18) |
| gd_lucia_sword_grind (_1, _2), 0.7 s | her sword's point grinding into the stone as she kneels, short | break_metal_1/2 (x0.62, hp 1200, the scrape), swing_sword_1/2 (x0.5, hp 2000, the drag), hit_stone_1/2 (x0.85, the stone impact), break_stone_1/2 (x1.4, hp 1500, grit), gd_body_knees_light_1/2 (-5 dB: her knee lands with it) | kneel:step_l (was gd_body_knees_light) |
| gd_lucia_starfall (_1, _2), 1.2 s | a whistle bent up then down (bend 1.0 -> 1.5 -> 0.65) and a bell-like chime as the star lands at 0.55 s | travel_wind_1/2 (1200-5000 Hz, bent), magic_bolt (hp 1200, bent 1.1 -> 1.6 -> 0.8), vault_toll (x2.4-2.6, hp 800: the bell), gem_level_up (x1.3, hp 1000: the glassy chime), impact_holy_1/2 (x1.2) | played by the game 0.55 s before each star lands, one per circle (LuciaFx.star_sounds; quieter for each later star). starfall:hit is now silent (was gd_isaac_hit_brimstone) |
| gd_lucia_halo_shatter (_1, _2), 1.3 s | glass breaking with a chime ringing on | ice_shatter (x1.15-1.23, hp 700), weapon_shatter (x1.3, hp 1500), break_metal_1/2 (x1.8, hp 3000), vault_toll (x2.0-2.2, hp 600: the tail), gem_level_up (x1.5, long fade) | shard:hit (her halo; was gd_aria_mirror x0.88) |
| gd_lucia_supernova (_1, _2), 2.0 s | a reversed crash and a reversed holy cast swelling for 1 s into the holy blast | impact_shock_1/2 (x0.9, reversed, hp 400), cast_holy_1/2 (x0.8, reversed), then gd_isaac_hit_sunburst_1/2 (x0.85), impact_holy_1/2 (x0.7: the stock nova's own blast) and boss_stomp (lp 300) at 1.0 s | played by the game 1.0 s before her supernova bursts (lucia.gd). supernova:hit is now silent (its clip moment is the start of the pull, not the burst) |
| gd_lucia_eclipse_hum (_1, _2), 2.6 s | a cold, low drone under the darkened sky | aura_soulfire (x0.5, lp 500), void_cast (x0.45-0.48, lp 400), cast_void_1/2 (x0.5, lp 600), swing_charge_loop (x0.5, lp 700) | played by the game as the eclipse is cast (lucia.gd) |

## Foley table (corrected: replaces part 1's)

| moment | sound |
|---|---|
| steps | gd_step_light_boot (light armoured boots) |
| whoosh | gd_whoosh_sword |
| cloth (her feathered wings and robe) | gd_cloak_swish -14 |
| dive / feathers / eclipse wing beats | **gd_lucia_wing_beat** -6 (new: feathered, no leathery snap; was gd_wing_flap x1.18) |
| lance:hit | gd_isaac_hit_ray x1.12 |
| starfall:cast | holy_cast x1.1 |
| starfall:hit | silent: **gd_lucia_starfall** is played by the game for each star, its chime on the landing (was gd_isaac_hit_brimstone x1.2) |
| shard:hit (halo) | **gd_lucia_halo_shatter** -5 (was gd_aria_mirror x0.88) |
| constellation:cast / :hit | gd_aria_charm x1.1 / gd_isaac_hit_sunburst x1.15 |
| supernova:cast | cast_holy x0.9 |
| supernova:hit | silent: **gd_lucia_supernova** is played by the game 1.0 s before the burst (was gd_isaac_hit_ring x0.85 at the start of the pull) |
| eclipse | **gd_lucia_eclipse_hum** played by the game at the cast; eclipse:hit impact_void x0.9; each circle impact_void x0.85 |
| feathers:hit | gd_evelyn_hit_wings x1.08 |
| dive:hit | gd_evelyn_hit_oath |
| kneel:step_l | **gd_lucia_sword_grind** -4 (new: the point grinding into the stone, her knee with it; was gd_body_knees_light) |
| death | drop/sword gd_drop_sword_steel, the light kit's fall |

## Accepted exception (from part 1)

Kneel: arm_across.l 10-11 cm CAPWARN (cap 0). Both hands sit on a centred pommel in front of her chest, the natural pose; moving the sword left or further out left 7-12 cm in every try. Accepted by the reviewer (2026-12-10 15:21Z).

## Self-review (section 13, VFX)

One fresh reviewer (a subagent that saw only the final floor-1 zoom-8 strips, not the code or my notes) checked each move for: no glow on her body, effects starting at the casting part, depth and floor clipping, readability at zoom 8, and each attack distinct. Its verdict: `section13_review.json`. Lance, constellation and supernova passed everything. What it flagged, checked against the frames, and what was done:

| flag | checked | done |
|---|---|---|
| dive 1.30-1.50: the falling star's light column sits on her body | real: the star fell onto the spot she was diving to, so its tail stood over her as she came down | the dive's star was dropped; she lands in a big Star_Impact with her own scorch (re-taken: nothing over her body) |
| eclipse 1.00: her body washed pale | real: a safe spot's 6 m column of light stood in front of her from this camera | the columns are 3 m (re-taken: her body clear) |
| eclipse 2.30: a dark impact spreads up onto the wall | its smoke is real 3D in front of the wall (depth-tested); the circle itself is FloorClip'd | kept (no breach) |
| eclipse: safe spots hard to tell | the safe ring is now pale gold with a light column in it; the danger circles have dark falls and violet craters | kept |
| feathers 0.30-0.60: start at hip height, not the wing tips | they start at her wing_tip.l/.r bones: in her cast pose the wing tips hang at hip height beside her robe | kept (they are the wing tips) |
| starfall 0.90: stars land beside her | stars land on the game's own starfall circles, which can fall near her | kept |
| lance: wide end of the beam at her end; shards drawn over the wall; look-alikes (starfall and dive landings, feather and shard landing rings, supernova's flung stars and starfall) | minor | listed as known for the coordinator |

Death (context): her body is whiter at 0.20 s: that is the stock death flash, not hers.

## Tests

Full set on the final code, `--retries 0`, groups guardian, vfx, cast_fx, vfx_lucia, joint_lock, held_stow, own_clips_only, skinning, mob_models, clip_events, spring_jumps, *_circle, miniboss: **ALL TESTS PASSED, 0 SCRIPT ERROR, 0 Parse Error**. Every round's vfx_lucia run (t_vl6 ... t_vl17) also passed, and no take's log has a SCRIPT ERROR.

vfx_lucia checks: all 13 of her effects load and play; every move draws her own look; her dive lands in a star's impact, never the supernova's ring; no fire orange or red in her effects; nothing lights her (no Light3D, no emission on her meshes); the supernova's ring stays inside the room.

## Files

Code (tripo-rigs-lucia 81ab74c): `scripts/combat/lucia_fx.gd` (+ .uid), `scripts/enemies/lucia.gd`, `tests/run_tests.gd`, `data/guardian_sounds.json`, `tools/derive_guardian_foley.py`, `vfx/src/_lucia.py`, `vfx/src/_lucia_recolour.py`, 13 x `vfx/src/VFX_Lucia_*.py` with their `vfx/recipes/*.json`, `vfx/effects/*.efkefc`, `vfx/exports/*.efk`, `effects/*.efkefc` (+ .import), `T_LuciaShards.png` (processed, vfx/effects, vfx/exports, effects/resources + .import), `vfx/texture_prompts.json`, both `vfx_manifest.json`, 14 x `assets/audio/gd_lucia_*.wav` (+ .import). Only .import files of the new assets were committed; no shared code changed.

Here: `vfx/` (clips, phone cut, showcase, sheets, `scores/` with every scorer's JSON, `section13_review.json`).
