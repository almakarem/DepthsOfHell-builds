# Gideon (the Sun Knight, fight 1): package

Game: branch `tripo-rigs-gideon`, **dfe99ed3** (k19 elbow fix + package re-cut; see the last section). Clips: k19f6 (gideon_clips.glb), rig19. Earlier rounds below.
Not merged, and his real fight wiring is NOT here (see "Test spawn"). Rounds 1-3 below ran on the k17 clips.

## What is in this folder
- `clips/gideon_<move>_z8.mp4`: AFTER-only (he has no "before"), one per attack, game camera zoom 8, floor 12 seed 52, the refectory room, with sound.
- `gideon_phone.mp4`: every attack in one phone cut.
- `gideon_showcase.mp4` + `gideon_showcase_contact.jpg`: hero hidden, camera on him, all attacks then the kneel (his fight-1 end).
- `sheets/<move>.jpg`: six frames per attack from the move start, plus death (take a17).
- `crops/gideon_<move>_hit.jpg`, `crops/gideon_judgement_columns_landing.jpg`: crops at the hit times (what was checked before the take was accepted).
- `audio_req/gideon_voice.json`: copy of the voice request (pushed to `claude/project-thread-mccams`).

## Voice (request only; nothing generated on this PC)
- Request: builds `claude/project-thread-mccams` 2decde46 (merged as 4bd14c06), `audio_req/gideon_voice/gideon_voice.json`: 44 takes = bark, 3 aggro
  alternates, 3 shouts for each of his 8 moves (oath, dawnarc, consecrate, lance, judgement, charge, lastrites, parry), 3 lines for
  the change to Hand of Heaven, 2 kneel prayers, efforts (grunt x3, hurt x2, stagger x2, breath x2, roar, death). eleven_v3, short tags.
- Proposed voice: **George** (premade, `JBFqnCBsd6RMkjVDRZzb`), warm, deep, mature British male: a grave, kindly knight.
  Alternate: **Daniel** (`onwK4e9ZLuTAKqWW03F9`). Both unused: checked data/voice_cast.json on every branch (16 ids) and every
  audio_req/*.json (adds the Abbess's Lily). voice_fx proposal: pitch 0.94 (formant shifted), short stone-hall echo 90/180 ms, no vibrato.
- Silence-safe in game now: shouts are listed as `shouts_pending` in the test def (the `shouts` list stays empty until the takes are
  imported: a listed shout must be recorded, clip_events test); guardian_sounds `gideon` has empty grunt/breath/hurt/death/roar
  placeholders and kits [heavy] (add "voice" on import). Sfx.say_any / Sfx.pick play nothing for a missing file.

## Foley (library only, no downloads)
tools/derive_guardian_foley.py, the Abbess/Isaac way (mixed from assets/audio takes):
| id | what | sources |
|---|---|---|
| gd_gideon_step (x4) | armoured plate step, heavier and lower than Evelyn's | step_stone, impact_earth, hit_metal, gear_jingle |
| gd_gideon_swing (x4) | broadsword whoosh | swing_sword, swing_greatsword |
| gd_gideon_bash (x3) | sun-shield bash (charge hit, Last Rites) | hit_block, hit_metal, impact_earth, gear_jingle |
| gd_gideon_plant (x2) | shield planted on stone (Judgement 0.22), Consecrate's sword point | hit_stone, hit_block, impact_earth, hit_metal |
| gd_gideon_clang (x3) | block/parry clang (parry hit, riposte ring) | hit_block, hit_metal |
| gd_gideon_holy (x3) | the light of Dawn Arc, Lance, Judgement | impact_holy, cast_holy, hit_metal |
| gd_gideon_kneel (x2) | both knees in plate on stone | impact_earth, hit_metal, gear_jingle, step_stone |
Wired in data/guardian_sounds.json `gideon` on his clip events (data/guardian_events/gideon.json, regenerated: guardian_events.py
spec "death_like" kneel -> floor/body 1.32 s and drop/shield 1.52 s; "staff_floor" judgement 0.22 -> the shield plant).

## VFX (Isaac pattern)
11 Effekseer recipes vfx/src/VFX_Gideon_* (+ _gideon.py palette), GideonFx (scripts/combat/gideon_fx.gd), GideonGround
(scripts/combat/gideon_ground.gd), wired in Gideon (scripts/enemies/gideon.gd, extends FirstGuardian). GIDEON_FX=0 = stock look.
| move | look | starts at |
|---|---|---|
| wind-up | small gold gather (Gather) | sword point; shield face for charge, lastrites, judgement, parry |
| oath | short gold cut per blow (Blade_Arc) | sword reach |
| dawnarc | rising gold arc (Dawn_Arc) + light run across his cone on the floor (GideonGround cone, wall-clipped) | sword |
| consecrate | point bite (Consecrate) + holy ground out to 4.2 m (GideonGround circle, wall-clipped, 2.6 s) | sword point in the stone |
| lance | lance of light (Lance, beam, stops at a wall) + end burst (Lance_Impact) + floor scorch line (wall-clipped) | sword point |
| judgement | shield plant bite, then a column of light falls on each of 5 circles (GDScript shaft, 3.0 m, top faded + Column base glow/dust/motes) | shield foot / circles |
| charge | sunlight held on the shield face (Charge_Ward), flare at the bash (Shield_Flare) | shield face |
| lastrites | shield flare on the bash, then a gold spike from the point on the thrust (Thrust) | shield face / sword point |
| any blow landing | warm gold hit (Hit), replacing the stock white starburst | the hero |
Rules kept: warm gold, never pure white (hottest colour 255/232/178; the linter's "no white-hot" warning is on purpose), no cyan, no
pale UI rings; he never glows (no Light3D, no emission on him: test); telegraphs are warm dark patches (#8a5a20 at 40%) and FloorClip'd;
every layer depth-tested; floor light clipped at the walls; columns 3.0 m max (under the wall tops).
Landing mark: his own fading warm-brown scorch (EvelynFx.scorch_mark, gone by 3.5 s).

## Test spawn (ONLY what was added; remove when he is wired)
Four small pieces, each marked `TEST SPAWN HOOK (gideon package)`:
1. `scripts/autoload/game_data.gd`: new `GameData.load_test_mob(id)`. If `id` is not in mobs.json, it reads
   `res://data/test_mobs/<id>.json` and merges that file's `minibosses` and `abilities` into `GameData.mobs` without overwriting
   anything. Nothing calls it in normal play.
2. `scripts/main.gd`: one line in the `guardian_fight` debug scenario, `GameData.load_test_mob(gid)`, after `--mob` is read.
3. `data/test_mobs/gideon.json`: his test def (Evelyn's fight-1 numbers, his 7 abilities + judgement as enrage, script
   res://scripts/enemies/gideon.gd, death clip gideon_kneel, shouts_pending). He is NOT in data/mobs.json, floors or any spawn table.
4. `tests/run_tests.gd`: the same `load_test_mob` line before `Enemy.create` in the clip_events loop, and the new `vfx_gideon` group.
To remove it, delete the function and the two call lines, then move the def into mobs.json when he is wired for real.
Film: `--scenario=guardian_fight --mob=gideon`, floor 12, seed 52, refectory room, game camera zoom 8.

## Checks
- Tests, one run with --retries 0: guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models,
  first_circle_guardians, guardian_clips, clip_events, guardian_death_props, vfx_gideon: ALL TESTS PASSED, 0 SCRIPT ERROR/Parse Error.
  The clean import before it had 0 errors.
- vfx_gideon covers: all 11 effects built; the warning colour is dark and translucent; the sword tip and shield face sit where
  they should on the rig; aim is within 3 deg at 4 yaws; the flare, thrust and lance start within 0.3 m of the shield or sword;
  floor light from 2 spots never passes a wall; shaft top is at most 3.0 m; each real attack fires the expected effects
  (oath 3 blades, judgement 5 columns, and so on); telegraphs are FloorClip'd; the hit lands at the clip's hit frame;
  no Light3D on him and his body is not self-lit.
- Takes: a4 (2056 frames, 0 errors) and showcase s3 (2057 frames, 0 errors). Crops at the hit times were checked before accepting
  (crops/). The judgement columns failed twice as Effekseer columns that read as 1 m cones, so the cause was fixed
  with a real 3 m GDScript shaft rather than retaken blind.
- Strut on the final installed clips: 0 fails. md5 of the installed clips equals k17 c.glb. Every effect md5 is ok.
- True peaks, all under -1.5 dBTP (limited at -1.6):
  - gideon_phone.mp4 -2.0 dBTP (true peak)
  - clips/gideon_charge_z8.mp4 -2.3 dBTP (true peak)
  - clips/gideon_consecrate_z8.mp4 -2.1 dBTP (true peak)
  - clips/gideon_dawnarc_z8.mp4 -1.9 dBTP (true peak)
  - clips/gideon_judgement_z8.mp4 -1.6 dBTP (true peak)
  - clips/gideon_lance_z8.mp4 -1.9 dBTP (true peak)
  - clips/gideon_lastrites_z8.mp4 -2.2 dBTP (true peak)
  - clips/gideon_oath_z8.mp4 -1.8 dBTP (true peak)
  - gideon_showcase.mp4 -1.7 dBTP (true peak)

## Notes / open
- Charge: in the scenario the hero stands close when the charge starts, so the dash is short in the clip. The shield ward is
  deliberately subtle.
- The VFX linter's "no white-hot" warnings are on purpose (warm gold rule). Its similarity warnings are between his own recipes.
- Voice: imported in Fix round 1 (below).
- Oath blade arcs: replaced in Fix round 1 by per-blow blade trails.

## Fix round 1 (coordinator's full-size check, 2026-12-12)
Game: `tripo-rigs-gideon` 2c383303 (WIP 271d80e2, b68ba33b). Clips untouched (k17, md5 8d225738 = gideon_b/k17/c.glb).
Everything above (clips/, gideon_phone.mp4, gideon_showcase.mp4 + contact, sheets/) is RE-CUT from take a8 + showcase s5
(floor 12, seed 52, the refectory, zoom 8), with his voice in. Full-size checks in `crops/fix1/`.

| fix | what changed | check (crops/fix1/) |
|---|---|---|
| 0 voice | George takes (builds `claude/project-thread-mccams` ae9926e) imported: 30 shouts, bark, 2 kneel prayers, 11 efforts. Picked by measurement (table below). Shouts and lines trimmed to speech, his voice_fx (new `voice_fx.json gideon`: pitch 0.94 formant-shifted, hp 80 / lp 9000, stone-hall echo 90/180 ms), loudnorm I -19 / TP -2 (process_voices' settings); efforts by gen_efforts' steps (RMS to the request's level, tanh over 0.89). `voice_cast.json gideon` = George `JBFqnCBsd6RMkjVDRZzb`; `voice_lines.json` bark; `guardian_sounds.json gideon` kits heavy + **voice** (placeholders dropped; stagger:grunt -> vox_gideon_stagger; his kneel's last breath = his breath, no last_breath take); test def: `shouts_pending` -> live `shouts`; `tools/voice/efforts.json gideon`; Gideon._die says one of the two prayers 0.9 s into the kneel. `voice_script.json` untouched: it is generated from mobs.json, where he is not yet. | `audio_req/gideon_voice_picks.json`, `gideon_voice_qa.json` |
| 1 dawnarc | The Effekseer card and the flat floor patch are gone. New GideonTrail (scripts/combat/gideon_trail.gd): samples his real sword every frame from the wind-up; the blow lights the blade's path from 0.42 s before the hit, filled in as a turn about the grip (slerp), so it is a curved gold-edged arc from low at his side up over his head to the sword, 0.45 m past the point; fades by 0.55 s. Plus a short floor sweep (GideonGround cone, 3.2 m, 0.6 s, the running band only). | `gideon_dawnarc_rise_strip.jpg` (+0.84..+1.08 s), `gideon_dawnarc_rise_full.jpg` |
| 2 lance | The thin beam is gone. GideonFx.spear: a GDScript spear of light, 3 m long, 0.5 m thick at its base, tapering, a 0.58 m spearhead and point; tail at the sword point, flies straight down his aim (0.32 s, eases out of the point), blinks out, then the impact burst at the end; core amber-gold (1.0, 0.64, 0.2), rim (0.78, 0.36, 0.07). | `gideon_lance_hits.jpg` (+1.06/+1.10/+1.16 s) |
| 3 oath | Each of the 3 blows draws its own gold-edged blade trail along the path the blade took (same GideonTrail, 0.22 s before the hit). | `gideon_oath_hits.jpg` (blows 1, 2), `gideon_oath_hit3_full.jpg` (blow 3) |
| 4 consecrate | Holy ground is a soft dark-amber wash, rim (0.78, 0.45, 0.14), soft over the last 25 % of the radius; no bright band at the edge. Sigil kept; its point flash/bloom/ring are amber (225/135/45). | `gideon_consecrate_hits.jpg` |
| 5 judgement | The touch-down flare at each column base is amber (225/135/45, smaller), the column core (255/190/100); the GDScript shaft core (1.0, 0.76, 0.4). | `gideon_judgement_hits.jpg` |
| 6 armour | Cause: his body texture's plate is near-white (albedo ~0.65 on the plate, metallic 0, roughness 0.8), a matte off-white that takes the rooms' cool moon/ambient as lavender. Not emission, not a reflection. Fix in his own surface override only (Gideon.armour(), no shared shader): albedo x (0.80, 0.78, 0.72), metallic 0.2, roughness 0.45, specular 0.5, emission off. A first try at metallic 0.45 read black (no reflection probe, lesson 10), so the metal share stays small. GIDEON_ARMOUR=0 gives the old look. | `gideon_armour_before_after_z8.jpg` (same room, z8) |

Global: the whole palette lost its near-white (HOT 255/232/178 -> 255/206/120; every Effekseer flash and spark recoloured;
all 11 effects rebuilt and installed). Every new piece is real 3D, depth-tested, no Light3D, nothing on him; floor light stays FloorClip'd /
wall-clipped. The blade arcs can rise past 3 m because his blade does (they fade out by 4.8 m); the columns stay 3 m.

**Voice picks** (rule as earlier Guardians: no clipping, sounding length in the window, fewest extra bursts / least trailing silence, then loudest):
| line | pick |
|---|---|
| bark | t1: 3.12 s sounding (fit 1.4-3.8 s), trail 0.00 s, rms -17.9 dB, peak -1.1 dBFS |
| kneel prayer | t1: 4.46 s (fit 2.6-6.9 s), rms -20.5 dB, no clip |
| kneel prayer 2 | t1: 3.50 s (fit 2.2-5.7 s), rms -21.2 dB, no clip |
| grunt 1 / 2 / 3 | c0 0.58 s / c0 0.46 s / c2 0.60 s (window 0.15-0.70; c1/c2 of grunt 1 ran 3 s, 2 bursts) |
| hurt 1 / 2 | c0 0.56 s / c1 0.66 s |
| stagger 1 / 2 | c2 0.82 s / c2 0.92 s |
| breath 1 / 2 | c1 0.72 s / c1 0.94 s |
| roar | c2 0.92 s, rms -14.3 dB |
| death | c2 0.84 s (c0/c1 ran 3.8 s, 2 bursts) |
Shouts are one take each: all 30 imported (0.73-3.68 s in game, peaks -2.4 to -6.7 dBFS).

**Tests** (one run, --retries 0, after a clean import with 0 errors): guardian_tripo, joint_lock, held_stow, own_clips_only, skinning,
mob_models, first_circle_guardians, guardian_clips, clip_events (every shout now recorded), guardian_death_props, vfx_gideon:
ALL TESTS PASSED, 0 SCRIPT ERROR / Parse Error. vfx_gideon adds: the spear starts at the sword point (0.00 m), is 0.57 m thick at
its widest with a spearhead, 3.0 m long, flies along the aim; no near-white anywhere (52 colours from the 3 GDScript shaders, the
GideonFx constants and all 12 recipe files: max channel >= 0.85 needs saturation >= 0.45, no colour with every channel >= 0.7);
hallowed ground edge dark amber; the oath draws 3 trails, one per blow, each along a real swing; Dawn Arc's light rises from
0.5 m to 5.1 m along the blade; a real lance throws the spear; his plate override (metallic 0.2, no emission).
**Takes**: a8 2054 frames, s5 2058 frames, 0 errors. Voice heard in the showcase (cross-correlation of its audio with the imported files, > 0.7): oath_2 at 3.6 s, dawnarc_0 7.6 s, lance_2 15.3 s, judgement_0 26.2 s (shouts fire on shout_chance 0.7 / a 14 s gap, so not every move speaks). **Strut** on the final clips: STRUT_FAILS 0.
**Peaks** (true peak, limited at -1.6): phone -1.8, showcase -2.2, charge -2.3, consecrate -2.0, dawnarc -1.8, judgement -2.0,
lance -1.7, lastrites -1.7, oath -1.7 dBTP: all under -1.5.
Checked myself at full size: crops at each hit time, the dawnarc rise frame by frame, the lance flight, the oath's 3 trails, the
consecrate edge, the judgement base, the armour before/after. Dawn Arc failed twice (a5: a flat sheet over the walls; a6: cut
at 3 m and too thin), so the cause was fixed (the arc is now built as a turn about the grip, with its fade above his blade's
height) rather than retaken blind.

## Fix round 2 (coordinator's full-size check, 2026-12-12)
Game: `tripo-rigs-gideon` 254f1177 (WIP 54435d8e). Clips untouched (k17). Everything above (clips/, gideon_phone.mp4,
gideon_showcase.mp4 + contact, sheets/) is RE-CUT from take a11 + showcase s7 (floor 12, seed 52, the refectory, zoom 8).
Full-size checks in `crops/fix2/`.

| fix | what changed | check (crops/fix2/) |
|---|---|---|
| 1 armour | Round 1 overrode his whole body material (one Tripo material for plate, face, hair, beard, tabard and cape), so everything greyed and the plate read gunmetal. Now the body material is kept exactly (a copy, every property the same) and a second pass, his own `assets/characters/guardians/gideon/gideon_plate.gdshader` (no shared shader), lays steel over the plate ONLY, blended by his own mask `gideon_plate_mask.png` (2048, R = plate). The mask: per face of his mesh (Blender dump of UVs + bone weights) the head (face, hair, beard), cloak/cape bones, the back cape over the torso and the warm cream tabard faces are out; per texel only low-saturation, mid/high-value, non-warm albedo counts (gold trim, skin, leather, cloth stay 0). Steel: albedo desaturated to 35 %, contrast 1.15 about linear mid-grey, tint (0.86, 0.95, 0.86) to take the rooms' red-violet cast back to grey, metallic 0.12, roughness 0.32, specular 0.7, no emission. GIDEON_ARMOUR=0 = the old look. | `gideon_armour_strip_z8.jpg` (same frame, before / round 1 / round 2, facing the camera and front-left) |
| 2 lance | The spear is now one round tapered volume: a lathe mesh (16 sides, 40 rings, Catmull-Rom through its profile), 3.4 m, 6 cm at the butt swelling into a leaf head 0.34 m thick at 77 % of its length and closing to the point (no flat triangle, no step). Fresnel shading: gold core (1.0, 0.7, 0.26) where it faces you, amber edges (0.82, 0.36, 0.06), soft silhouette; a 1.6 m fading trail (GideonSpearTrail) grows behind it as it flies. Depth-tested; a wall stops it (its point never passes the ray's hit). The floor scorch under it is narrower and fainter (0.5 m, 0.3). | `gideon_lance_wide_showcase.jpg`, `gideon_lance_wide_full.jpg` (wide), `gideon_lance_z8.jpg` |
| 3 dawnarc | The kink was the blade turning over at the top of the swing (and pulling back in the wind-up). The ribbon is now drawn only over the rise (lowest point to highest point of the blade's path), resampled every 5 cm along its edge and smoothed twice with a 25 cm Gaussian (ends mirrored so it still starts and ends on the blade). | `gideon_dawnarc_z8.jpg`, `gideon_dawnarc_rise_full.jpg` |
| 4 consecrate | Hallowed ground: a deep amber wash (0.46, 0.20, 0.035), patchy, falling off softly over the outer 65 % of the radius to nothing (no running band, no rim, no ring), broken by thin gold cracks (0.95, 0.56, 0.14; Voronoi cell walls, only some, thinning toward the edge, a slow flicker) in world space, so it reads as ground. | `gideon_consecrate_z8.jpg`, `gideon_consecrate_wide_showcase.jpg` |

**Tests** (one run, --retries 0, after a clean import, 0 SCRIPT ERROR / Parse Error): guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, first_circle_guardians, guardian_clips, clip_events, guardian_death_props, vfx_gideon: ALL TESTS PASSED. vfx_gideon adds: the lance is a round
tapered spear (41 rings, 0 not round (radius spread < 3 %), butt 0.06 m -> leaf head 0.34 m at 77 %, 3.4 m, no step steeper than 0.6) with a trail;
Dawn Arc's drawn ribbon turns at most 10.1 deg between 5 cm segments (< 12) and does not drop after its top; Consecrate is deep amber (v 0.46, s >= 0.85),
rim_soft 0.65, band 0, cracks on, crack colour not near-white; his steel is a next pass over the unchanged body material, mask 0 at 11 sampled
face/hair/beard/tabard/cape/gold-trim texels and 1 at 6 plate texels, no emission, metallic 0.12.
**Peaks:** all at or under -1.9 dBTP (phone -2.0, showcase -1.9, clips -1.9 to -3.3; limited under -1.6). **Strut** (k17 dumps; clips unchanged): STRUT_FAILS 0.
**Independent reviewer** (only the fix2 crops + checklist): no HIGH flags; all 4 fixes PASS (armour silver, face/hair/beard/tabard/cape/shield unchanged, gold stays gold; lance a tapered round spear, leaf head in one volume, gold core / amber edges, trail, starts at the sword; dawn top smooth; consecrate deep amber, soft edge, cracks, no ring). It ran on the a10/s6 crops; its MED flags were then fixed for a11/s7: the dawn ribbon's left shoulder corner (ribbon now trimmed to the rise and smoothed in two passes) and the wide pale band under the lance (floor scorch 1.0 -> 0.5 m, 0.45 -> 0.3). Left as is: spark stays at the sword as the spear flies (MED, it is the sword tip flash), a brighter core line for the shaft (LOW), faint dark sheet under the dawn ribbon (LOW, the trail's amber body), judgement column cores bright warm yellow (LOW, not in scope, unchanged).

## Fix round 3 (coordinator's full-clip review, 2026-12-12)
Game: `tripo-rigs-gideon` 10a6a8cc (WIP b816881f). Clips untouched (k17). Everything above (clips/, gideon_phone.mp4,
gideon_showcase.mp4 + contact, sheets/) is RE-CUT from take a13 + showcase s9 (floor 12, seed 52, the refectory, zoom 8).
Full-size checks in `crops/fix3/` (each move at its real hit, `gideon_<move>_a13.jpg`).

| fix | cause | what changed |
|---|---|---|
| CHARGE impact late + ring outlines | The stock dash hurt the hero on contact but ran on its full 12 m (a charging Guardian's collision mask leaves heroes out), so he ran straight through; his bash clip and flare were played at the dash's END (~0.9 s after the hit, by the cauldron). The flare was 3 tilted gold rings. | `Gideon._update_active`: on the frame the dash meets the hero it stops dead (the blow's knockback shoves the hero on); `_end_active` cuts the bash clip in at its hit and plays the shield burst THAT frame. New `GideonFx.shield_flare` = a solid warm-gold shockwave wedge pushed forward from the shield face (GDScript lathe, filled, soft edges) + VFX_Gideon_Shield_Flare rebuilt with no rings (flash, bloom, sparks, kicked dust, grit). A missed charge still bashes at the dash end. |
| LAST RITES rings + short thrust | Same ring flare; the thrust was a 1.6 m Effekseer spike from the point, short of a hero still in the move's 3.6 m reach. | Bash = the same filled burst. Thrust = a gold blade light from the sword's inner edge to the hero's chest (when he is in reach and in front), 0.18 s, plus a 1.5x warm hit burst on him. |
| DAWN ARC hollow loop, hung, wedge pointing away | Ribbon shader drew a bright outer rim over a 0.3 fill (outline look), lit only the last 28 % of the blade, faded over 0.55 s. The floor light was a 170 deg cone swept from his RIGHT to his left: at the hit only its first slice (85 deg off his aim) was lit, so it pointed away from the hero. | Ribbon filled (core + soft edges, no rim), lit along 80 % of the blade, post 0.05 + fade 0.15 s (gone 0.2 s after the swing). Cone removed; `GideonFx.wave`: a low filled gold arc (floor wash + standing lip) running from under the blade's point straight at the hero, stopped short of walls. |
| LANCE hangs; reads as starting at the hero | 0.32 s flight + 0.1 s fade, transparent butt; at the hit only its head (by the hero) showed. | 0.18 s flight, 0.06 s fade, faster tail, floor line 0.45 s; a short blade of light from the sword point into the spear as it launches; opaque butt. |
| CAPE slab (Last Rites, Consecrate kneel, Judgement rise, Oath) | Measured, not the springs: the cape spring bones stay within ~48 deg of hanging in every real move, the same as the clips alone (Blender) and the same with or without the leg capsules. It is the clips' own drape: the cape mesh lies out over the back calf when he kneels or lunges (Blender renders). | No game-side change (pulling the bones down drives the cape into his leg); NOT re-baked. A re-key of those clips' cape is the fix: flagged. Test guards the springs (never > clip + 25 deg). |
| CONSECRATE ring + flat icon | VFX_Gideon_Consecrate had a ground shock ring and a T_Crack01 decal. | Both removed; the cracks are the floor wash's own (GideonGround crack mode). |
| low: judgement column on him | A circle at his feet put the column over him. | Its light lands beside him (>= 1.5 m + shaft radius). |
| low: consecrate wind-up shield arm | Clip pose (shield arm held out); no game-side fix. | Noted, not changed. |
| Oath third blow light over his head | The blow's light took in the raise above his head. | pre 0.22 -> 0.14, fade 0.35 -> 0.2. |

Global: no ring/outline layer in any of his recipes or GDScript (test), warm gold/amber only (near-white test covers the new shaders), no Light3D, he never glows, all depth-tested.
Tests (vfx_gideon, new): no ring layers/meshes; charge burst within 1 frame of the hit at the shield (0.06 m); charge never passes the hero; dawn ribbon gone <= swing end + 0.2 s; dawn wave toward the hero (dot 1.00); lance spear <= 18 frames; thrust light ends at the hero's chest; bash burst at the shield; consecrate has no ring; cape springs vs clip.
Independent reviewer (fresh subagent, full after-only clips as 0.05 s frame strips + hit crops): first pass on take a12 flagged 3 HIGH (dawn ribbon hollow strands, lance reading as starting at the hero, oath third-blow light over his head): all fixed in a13 and confirmed fixed on re-check. Re-check's one new HIGH (Judgement clip 4.80-5.10 s, magenta orb and glow on his boots) is the take's scripted death of Gideon (FIGHTLOG death at clip 4.65 s): the stock loot drop's magenta glow, not one of his effects; it is in the after-only clip's 3.4 s tail. Known MEDs left: consecrate wash held 2.6 s (by design, holy ground), oath first-blow arc ~0.2 s after the sword, cape drape (clip).
Peaks all <= -1.6 dBTP. Strut (k17 clips unchanged) 0 fails (crops/fix3/strut_final.json). Tests: his groups + vfx_gideon ALL PASSED --retries 0, 0 script/parse errors, clean import.

## Final step (cape k18) + k19 elbow fix: package re-cut (2026-12-12)
Game: `tripo-rigs-gideon` dfe99ed3 (k19 install 49dbc2bb before it). Clips = **k19f6** (md5 2b362dc7, = k19f3 + the Consecrate
recovery re-key below), rig = rig19 (md5 3066fadf). Everything above (clips/, gideon_phone.mp4, gideon_showcase.mp4 + contact,
sheets/) is RE-CUT from take **a17** + showcase **s13** (floor 12, seed 52, the refectory, zoom 8).

### Cape (k18, final step)
- k18 = k17 with only the cape bones re-keyed (cloak.l/r + spring_cape_*) in Last Rites, Consecrate and Judgement
  (tools/character_fit/gideon_cape_k18/rekey.py; every other track identical, 15 other clips md5-identical). Mesh gates: 0 cape
  verts in the legs, clearance >= 2.6 cm, cape pop <= 0.074 m/frame (k17 0.143), hem never under the floor.
- In those moves, and now in **Oath** too (AMSA's Oath screenshot: the spring slab behind him between the blows, where the clip's
  own drape hangs clean), the cape springs ease to 0 over 0.2 s so the keyed drape plays (Gideon.CAPE_KEYED); tested per move.
- Before/after at the game camera, same move times: `crops/fix4/gideon_cape_kneel_before_after_z8.jpg` (take a13 = round 3, k17, vs a17; Oath 0.6/1.6, Last Rites 0.9/1.1, Consecrate 1.2, Judgement 3.1/4.0).

### Judgement column foot
- The GDScript shaft already had a foot fade; the Effekseer VFX_Gideon_Column (5 cylinder layers) kept a hard bottom edge
  that read as a ring on the floor. All five now use `T_GideonColumnV` (the top fade of T_GradientV01 times a smooth fade over the
  lowest 16 %; a numpy gradient, recorded in vfx/texture_prompts.json). Rebuilt + installed.

### k19 elbow fix (what changed)
- Rig19: forearm_tw.r re-weighted as a graded twist band (wsum 36 -> 314), per-vertex sums kept, no other joint changed.
- Clips: the right (sword) arm re-keyed in 17 clips so the elbow bends on its hinge (the k18 forearm bent up to 180 deg off it:
  the "inverted elbow") and the forearm roll is carried by the twist band; arm-chain bones + helpers only (diff19: 0 non-arm
  tracks changed, cape tracks identical). Hit frames pinned to the k18 blade.
- Package step (this round, coordinator's must-fix): **Consecrate 1.9-2.4 s recovery**: the k19 blade pointed down/flat (elevation
  -12..0 deg at 2.13-2.33, tip at the floor in the front-left and elbow views) -> re-keyed (tools/character_fit/gideon_elbow_k19/crk.sh:
  lift2.py raises the blade to >= 65 deg over 2.15-2.38 s, interp 2.083-2.200 eases the 2.13 swing, hpush (whole arm) clears the
  head at 2.133 and the hand 2.5 deg at 2.117, capfix). A first cut at 42 deg (k19f5) still read as "pointing down" at the game
  camera (a blade aimed toward the camera at 42 deg projects flat/down from 38 deg above), so the bar is the SCREEN: su.py
  measures the blade's on-screen up share at the game camera for his turns 0/+45/-45: k19f3 2.20-2.40 = +0.06..+0.27 (flat/down),
  k19f6 = +0.40..+0.98 (tip up) in all three. Only consecrate frames 2.03-2.45 moved; its hit frame unchanged.
- Dawn Arc 0.75-0.85: the blade is partly behind the raised fist from the facing/front-right views for ~6 frames (0.1 s) of the
  rising wind-up; accepted as "a few frames" (coordinator's rule), not changed; Dawn ribbon test 5.8 deg (limit 12).

Gates (k19f6; Python unless noted):

| gate | k18 | k19f6 |
|---|---|---|
| elbow rule (elb3: flex>110 roll<=60, flex>60 on the hinge, no flip >15/frame), bad frames | 1810 | **0** |
| elbow_gate.py (rig19 skin, no known list) | FAIL | **PASS** |
| humeral twist > 90 deg, frames | - | 0 |
| rig caps over (capfix measure; Blender capscan on the k19 pipeline) | 0 | 0 |
| hclear fist -> head min | - | 19.8 cm |
| hclear sword -> head min (>= 8) | - | 10.9 cm (Consecrate 2.15) |
| blade hidden behind head/chest at the game camera (<= 30 %) | - | 25 % max |
| strut | 0 fails | 0 fails (k19f6) |
| Godot: elbow rule test, 18 clips x 2 arms every frame | - | ok |

Blade vs k18 (bladecmp, tip 1.1 m up the blade):

| clip | hit frames dir / tip | off-hit max dir dev |
|---|---|---|
| Oath (3 hits) | 5.1 deg / 9.7 cm | 120 deg @1.28 (wind-up window 0.48-0.68: 87) |
| Dawn Arc | 1.2 / 1.9 | 138 deg @0.80 |
| Consecrate | 1.0 / 1.7 | 112 deg @0.47 (+ the 2.1-2.4 re-key: blade raised, by design) |
| Last Rites (2 hits) | 0.2 / 0.4 | 101 deg @2.32 |
| Riposte | 4.2 / 6.5 | 48 deg |
| kneel / lance / stagger | - | 29 / 27 / 18 deg |

Off-hit blade tilts were accepted by the coordinator up to ~87 deg in the Oath wind-ups. Higher: **Dawn Arc 148 deg at 0.80**
(k18's own 1-frame snap frame there), **Consecrate 112 deg at 0.47**, **Last Rites 101 deg at 2.32**, **Oath 120 deg at 1.28**
(the planner's head clearance / readability turns; hit frames stay on k18).

Blade tip below the hilt outside the impact (tipscan.py, every frame): Consecrate's remaining tip-down frames are the drive into
the floor and the planted hold (0.50-2.03, same as k18; the hilt is at chest height and the blade stands in the ground) and its
low wind-up 0.18-0.42 (k18 -21, k19 -20). Kneel (1.1-4.0) = sword planted, the fight-1 end, same as k18.

In-engine pages (game camera pitch -38 ortho, floor 12, seed 52; k18 top, k19 bottom: facing / front-left / front-right / elbow):
`crops/fix4/gideon_elbow_k18_vs_k19_<clip>_<t>_ingame.jpg` (11 clip/times from the install; consecrate 2.13 re-shot on k19f6),
`crops/fix4/gideon_consecrate_recovery_k19f6_2.2_2.3_ingame.jpg` (the re-keyed hold).

### Independent full-clip review
Fresh subagent (had not seen the work), given the whole-clip strips every 0.05 s of all 7 moves (take a17), the hit sheets,
the showcase contact (s13), the Consecrate in-engine pages and the checklist (weapons up; tip never below the hilt outside the impact;
VFX 3D/no rings/no cyan; no glow; elbows/wrists natural, forearm roll; nothing through the head/body; cape; feet; Oath three cuts; z8).
**Result: no HIGH flag on Gideon.** PASS: elbows/wrists at the game camera (k19 elbow hinges correctly; "clearly better than k18"),
nothing through body/head, cape (no flat flap, no floor/leg pass seen), feet, Oath three distinct cuts (overhead diagonal / horizontal
sweep / rising vertical), reads at z8, no cyan, no rings.
MED flags, verified and left open for the coordinator (each is a clip pose, not the package; listed so nothing is hidden):
- Last Rites 1.80-2.45 (MED-HIGH): after the thrust the sword hangs low by his leg. tipscan: k19 tip -6..-14 deg below the hilt
  1.65-2.20 where k18 held +9..+28 (a k19 off-hit change, 62 frames). Cheap fix if wanted: the same crk.sh/lift2 lift on
  lastrites 1.65-2.25 (then gates, install, re-take).
- Oath 1.95-2.25 / 1.05-1.30: follow-through held low after cuts 3 and 1 (k18 the same: -23 / -36 deg); Oath 0.00-0.25: the take's
  cross-fade from the walk into Oath (the clip's own keys start with the blade up).
- Consecrate 0.65-1.00 (reverse-grip wind-up into the plunge) and 1.85-2.05 (pulling the blade out of the floor): the impact itself; same as k18.
- Consecrate close-ups only: the forearm crowds the face at 2.13-2.3 (hclear sword >= 10.9 cm, fist >= 28.9 cm; not visible at z8).
- Lance 1.45-1.65: sword arm low after the throw (clip pose, k18 the same).
- Charge shield burst (1.00-1.20) and Last Rites shield crescent (0.90-1.05) read flat at this angle: they are the round-3 solid
  lathe light shapes (GideonShieldBurst, 3D, depth-tested), unchanged since round 3 (accepted there).
- Judgement ~2.40-2.70: a column's light lands beside him and lights his head/shoulders gold (a light on him, not an emissive glow).
- Hero hit flash (red silhouette / gold in the columns): the stock hero hit flash, not Gideon's.
LOW: Dawn Arc wind-up 0.00-0.85 reads weakly (he is turned away); the kneel end pose with the sword planted (intended).

Peaks (true peak, ffmpeg ebur128): phone -1.7, showcase -2.3, clips -1.6..-1.9 dBTP (all <= -1.5). Tests: his groups + vfx_gideon (with the elbow rule) --retries 0: ALL PASSED, 0 script/parse errors, clean import.

## k19f7 Last Rites / Oath recovery fix (WIP, 2026-12-13) -- NOT READY
Game `tripo-rigs-gideon` 1d60a7e0 (WIP): clips **k19f7** (md5 a9d40a92) = k19f6 + sword-hand-only blade lifts (crl.sh / lift3.py, flat turned to the camera),
hit frames bit-identical. Package above RE-CUT from take **a19** + showcase **s15** (floor 12, seed 52, the refectory, z8). Peaks -1.7..-2.1 dBTP.
- Last Rites after the thrust: screen tip-up (facing / front-left / front-right) min over 1.80-2.45 s: k18 -0.83/-0.67/-0.77, k19f6 -0.70/-0.36/-0.74,
  **k19f7 +0.60/+0.51/+0.75**; tip up in all three views 0.11 s after the thrust (k19f6 0.73 s, k18 0.86 s). Fresh reviewer: PASS (blade back up by the shoulder).
- Oath tip up in all three views after cut 1: 0.15 s (k19f6 0.24, k18 0.27); after cut 3: 0.15 s (k19f6/k18 0.42) in the clip data.
  OPEN (reviewer HIGH): in the take, after cut 3 the raised blade sits over his torso at the take's camera angle and reads as a stub/down for ~0.4 s.
- In-engine pages (k19f6 top, k19f7 bottom): `crops/fix4/gideon_lastrites_k19f6_vs_k19f7_lastrites_{1.9,2.1,2.3}_ingame.jpg`,
  `crops/fix4/gideon_oath_recovery_k19f6_vs_k19f7_oath_{1.0,2.3}_ingame.jpg`.

## k19f8 Oath cut-3 recovery fix (WIP, 2026-12-13) -- NOT READY (one new HIGH at the Oath opening, see below)
Game `tripo-rigs-gideon` b66de67c (WIP): clips **k19f8** (md5 4f0c117f) = k19f7 + the Oath sword arm on 2.09-2.60 s only (crl8.sh: poseh4.py + lift3.py + capfix, spliced onto k19f7).
After cut 3 the whole right arm goes to the Oath 1.05 raised guard (upper arm matched in hips space, turned 30 deg out to his right and 20 deg raised, upper-arm twist kept
within +-85 deg), and the blade is held up leaning back over his right shoulder until the clip ends, so it stands beside him instead of over his torso. Cut 3's hit frame (2.08)
and every other clip and range are bit-identical to k19f7. The package above was RE-CUT from take **a22** and showcase **s18** (floor 12, seed 52, the refectory, z8). Peaks -1.6..-2.7 dBTP.
- Oath 2.20-2.55 s, screen tip-up min (facing / front-left / front-right): k19f7 -0.38/+0.01/-0.46 -> **k19f8 +0.86/+0.62/+0.97** (at 2.30 s: +0.83/+0.64/+0.96 -> +0.98/+0.79/+0.97).
- Blade clear of his body silhouette (vis.py), mean over 2.20-2.55 s at camera yaw -60/-45/0/+45: k19f7 0.17/0.22/0.40/0.66 m -> **k19f8 0.55/0.75/0.95/0.95 m**.
  Frames with the blade over his body: k19f7 17/9/5/0 of 22 -> **k19f8 1/0/0/0**. The tip is up in all views 0.07 s after cut 3.
- Gates (k19f8): elbow rule 0, elbow_gate PASS, twist hum>90 0, caps identical to k19f7, sword/fist to head 10.9/19.8 cm, blade hidden max 25 %, diff19 0 (sword arm only),
  Dawn ribbon 4.4 deg, strut 0, tipscan unchanged. Tests `--only=gideon` --retries 0: ALL TESTS PASSED, clean import.
- In-engine page (k19f7 top, k19f8 bottom): `crops/fix4/gideon_oath_recovery_k19f7_vs_k19f8_oath_2.3_ingame.jpg`.
- Fresh reviewer 3 (strips at 0.05 s, showcase contact sheet): **Oath after cut 3 PASS** ("held at a firm up-left angle ... reads as ready through to the end of the clip").
  NEW HIGH: Oath opening, anim ~0.10-0.35 s (video 0.05-0.55): the blade hangs down or reads edge-on at his hip before rising for cut 1. Screen tip-up in front-left is -0.13..+0.09 there, and the flat is edge-on.
  This range is unchanged since k18 (k18 is worse: -0.41). Fix next: the same crl8 treatment on 0.05-0.45.
  MEDs: shield hand on the crown during cuts 2-3 (1.25-1.85); hilt crosses the face on the raise into cut 3 (1.55-1.60); Last Rites windup blade edge-on behind the head (0.25-0.85);
  plus the earlier MEDs (Oath low between cuts 1-2; showcase dawnarc +1.25 and lance +1.35 with the blade hidden).

## k19 FINAL: k19f9 Oath opening lift (2026-12-13) -- READY
Game `tripo-rigs-gideon` (see the commit "Gideon k19f9 ...") : clips **k19f9** (md5 37daa74d) = k19f8 + the Oath sword arm on 0.02-0.47 s only (poseh4.py toward the Oath 0.47 raised pose,
ramp in 0.02-0.14, held to 0.40, ramp out by 0.47; capfix; tsplice onto k19f8). The clip's first frame (the blend in from walk) and cut 1's hit at 0.78 are bit-identical;
every other clip and range is bit-identical to k19f8 (tdiff: only the 9 right-arm bones, 0.017-0.467 s). The package above was RE-CUT from take **a23** and showcase **s19**
(floor 12, seed 52, the refectory, z8). Peaks -1.6..-2.8 dBTP.

Final numbers (screen tip-up at the game camera, min, facing / front-left / front-right; > 0 = tip up on screen):
- **Oath opening 0.05-0.45 s: k19f8 +0.26/-0.13/+0.67 -> k19f9 +0.75/+0.54/+0.85.** Blade flat to the camera 0.10-0.45 s (1 = flat faces it, 0 = edge-on): k19f8 0.10/0.08/0.49 -> **k19f9 0.79/0.45/0.53**
  (it passes edge-on for 1-2 frames at 0.05-0.08 s while it turns up).
- Oath cut 3 recovery 2.20-2.55 s: **+0.92/+0.66/+0.97** (k19f7 -0.38/+0.01/-0.46).
- Last Rites after the thrust 1.80-2.45 s: **+0.62/+0.56/+0.75** (k18 -0.83/-0.67/-0.77).
- Consecrate recovery 2.10-2.40 s: **+0.46/+0.45/+0.50**.

Gates (k19f9): elbow rule 0, elbow_gate PASS, twist hum>90 0, caps identical to k19f8 (no new excess), sword / fist to head 10.9 / 19.8 cm (>= 8), blade hidden max 25 % (<= 30),
diff19 0 (sword arm only), Dawn ribbon 4.4 deg (< 12), strut 0, tipscan unchanged, pops max 0.131 m (consecrate, unchanged; Oath 0.078), prop_gate unchanged.
Shield hand on the crown (Oath 1.25-1.85): prop_gate shield -> head min 37.4 cm with 0 face crossings; left gauntlet -> head min 47.3 cm (1.2-1.9 s). Near/over it in the
camera's view only, nothing goes into the head: left as is.
Tests `--only=gideon` (his groups + vfx_gideon with the elbow rule) --retries 0: ALL TESTS PASSED, 0 script errors, clean import.

In-engine pages (k19f8 top, k19f9 bottom; facing / front-left / front-right / elbow close-up):
`crops/fix4/gideon_oath_opening_k19f8_vs_k19f9_oath_{0.25,0.15,0.4}_ingame.jpg`. At 0.25 s the blade now stands up beside his right shoulder in every view (it hung at his hip, edge-on, before).

Fresh reviewer 4 (had not seen the work; scoped to NEW/REGRESSED vs k18 + the coordinator checklist; strips of all 7 moves at 0.05 s, k18 strips, showcase contact, the page): **PASS, no HIGH.**
Oath opening: "the blade is clearly upright from about 0.10 s through 0.50 s and reads at z8"; Oath reads as three cuts; elbows natural; no cyan / white rings; feet planted; cape OK.

MEDs (known, accepted):
- Oath low between cuts 1 and 2.
- Shield hand near the crown during Oath cuts 2-3 (visual overlap only, see above).
- The hilt crosses the face on the raise into Oath cut 3 (1.55-1.60).
- Last Rites wind-up blade edge-on behind the head (0.25-0.85).
- Showcase blade hidden at dawnarc +1.25 and lance +1.35.
- Off-hit blade tilts above ~87 deg (planner head clearance / readability, by design).
- Reviewer 4 extra MEDs, all on clips this round did not touch (bit-identical to k19f8; the take's camera side differs from the k18 strips, so the reviewer could not
  confirm them as regressions): Judgement walk-out 4.20-4.75 blade hidden by the body; Lance start / recovery blade hidden and the wind-up held at waist height;
  Last Rites 0.00-0.10 and 1.45-1.80 blade low; Dawn Arc wind-up blade tip-down and hidden behind the head at 0.95-1.05. LOW: Oath 0.00-0.05 blade low (the blend in from walk).

### k19f10 Dawn Arc tail-guard (2026-12-13) -- READY
Coordinator's last item fixed. Clips **k19f10** (md5 3dfcabd6; recipe `tools/character_fit/gideon_elbow_k19/crl10.sh`) = k19f9 + the Dawn Arc sword arm re-keyed on 0.017-0.917 s
(frame 0 and the 0.96 s hit bit-identical) + the Oath sword elbow opened 14 deg at its fold (1.50-1.88 s; cut hits 0.78 / 1.352 / 2.08 bit-identical). Every other clip and range is unchanged (tdiff: right-arm bones only).
- **Dawn Arc wind-up 0.25-0.75 s, before -> after:** elbow 1.66-1.96 m (above the shoulder, forearm vertical, the "hammer" arm) -> **1.31-1.54 m** (low by his side, below the shoulder at 1.66);
  hand 1.37-1.49 m, 0.58 m out to his right -> **1.08 m at his right hip, 0.13 m behind it**; blade el -66..-82 deg (straight down) with the tip **0.29 m** off the floor -> blade **back and out to his right
  (hips az -140), 20 deg down, tip 0.61 m off the floor at its lowest** (>= 20 cm on every frame). The upper arm is drawn back 15 deg (shoulder turned back). The rising cut then sweeps from behind him,
  past his right side, up into the same hit; the elbow stays below the shoulder through the cut (was 2.00 m at 0.77 s). No ground VFX in the wind-up (events: step 0.35, whoosh 0.667, hit 0.967; the floor wave fires on the hit only).
- **Oath 1.6-1.7 s:** peak elbow flex 142.5 -> 129 deg (hand world rotation kept, capfix for the wrist cap); blade direction unchanged.
- Gates (k19f10): elbow rule 0 bad frames, elbow_gate PASS, twist hum>90 0, Blender capscan 0 (no new excess), sword / fist to head 10.9 / 19.8 cm (Oath sword 19.3), blade hidden max 25 % (consecrate, unchanged; Dawn 0 %),
  diff19 0 (sword arm only), Dawn ribbon 2.8 deg offline / 3.8 deg in the game test (< 12), strut 0, tipscan: only the Dawn wind-up changed (min el -20 vs -82), pops max 0.131 m (unchanged; Dawn 0.079),
  hand/blade per-frame step max 24 deg (k19f9 24.6), prop_gate: Dawn sword->skirt crossings 388 -> 0, Oath sword->head 15.9 -> 20.2 cm, other clips identical; floor 0 under. Limb gate Dawn 168 -> 172 (pair,frame) arm_r>trunk touches, worst depth unchanged 3.5 cm.
- Tests `--only=gideon` --retries 0: ALL TESTS PASSED, 0 script errors, clean import.
- Pages (top k19f9, bottom k19f10): `crops/fix4/gideon_dawnarc_windup_k19f9_vs_k19f10_dawnarc_{0.35,0.5,0.7}_ingame.jpg`, `crops/fix4/gideon_oath_elbow_k19f9_vs_k19f10_oath_{1.6,1.667}_ingame.jpg`.
- Package RE-CUT from take **a24** and showcase **s20** (floor 12, seed 52, the refectory, z8). Peaks -1.6..-2.5 dBTP.
- Fresh reviewer 5 (scoped: Dawn Arc 0-1.2, Oath 1.4-1.8, hit frames): **PASS, no HIGH, no MED.** "The hammer arm is gone"; no sparks on the floor; smooth rise, no flip; Oath hits match frame for frame.
  LOWs: the tail-guard blade is partly hidden behind his body/shield at the take's camera side (reads quieter than before); the Oath elbow-guard underside is still faintly visible at 1.667 facing, much less claw-like.
