# Gideon, the Hand of Heaven (fight 2): package

Game: branch `tripo-rigs-gideon-hoh`, 8bcd0758 (WIP before it: 0d585ca7, 0093e9db). Clips untouched: gate B bake k12 (d3c78848;
the installed gideon_hoh_clips.glb md5 146cd951... equals gideon_hb/k12/c.glb). Not merged, and his real fight wiring is NOT here (see "Test spawn").

## What is in this folder
- `clips/gideon_hoh_<move>_z8.mp4`: AFTER-only (he has no "before"), one per attack (12), game camera zoom 8, floor 12 seed 52, the refectory, with sound.
- `gideon_hoh_phone.mp4`: every attack in one phone cut.
- `gideon_hoh_showcase.mp4` + `gideon_hoh_showcase_contact.jpg`: hero hidden, camera on him, all 12 attacks, then his death.
- `sheets/<move>.jpg`: six frames per attack from the move start (wind-up, hit, after), plus death.
- `crops/<move>_<offset>.png` (full size, 1280x720) and `crops/<move>_sheet.jpg`: frames at the hit times, what was checked before the take was accepted.
- `armour/gideon_hoh_armour_before_after_z8.jpg`: the same room and moment at z8, the Tripo plate (GIDEON_ARMOUR=0) vs his plate override.
- `audio_req/gideon_hoh_voice.json`: copy of the voice request.

## Voice (request only; nothing generated or called on this PC)
- Request: builds `claude/project-thread-mccams` 9d2168da, `audio_req/gideon_hoh_voice/gideon_hoh_voice.json`: 55 takes (2050 chars), eleven_v3:
  bark, aggro alternates, 3 shouts for each of his 12 moves (keys = ability ids, what Enemy._shout looks up), hurt, stagger, death lines, efforts.
  Exalted and wrathful delivery tags.
- Voice: the SAME **George** (`JBFqnCBsd6RMkjVDRZzb`) as fight 1: one man in two forms; only the tags and voice_fx differ.
  voice_fx proposal `gideon_hoh`: pitch 0.93 formant-shifted, hp 80 / lp 9000, wider hall echo 110/220 ms (fight 1: 0.94, 90/180).
- Silence-safe now: `shouts_pending` in the test def (`shouts` stays empty until the takes are imported); guardian_sounds `gideon_hoh` has empty
  grunt/breath/hit/death/stagger/roar/cry placeholders, kits [heavy] (add "voice" on import).

## Foley (local library only, no downloads)
tools/derive_guardian_foley.py, 25 new takes `assets/audio/gd_gideonh_*.wav`, wired in data/guardian_sounds.json `gideon_hoh` (inserted before "aria"):
| id | what | wired to |
|---|---|---|
| gd_gideonh_step (x4) | armoured plate step | steps |
| gd_gideonh_whoosh (x3) | heavy hammer / spear whoosh | swings, throw |
| gd_gideonh_hammer (x3) | hammer impact on plate/stone | combo hits, floor/staff_butt (groundstorm plant), drop/hammer |
| gd_gideonh_return (x2) | the hammer slapping back into his hand | catch |
| gd_gideonh_thunder (x3) | thunder crack and rumble | rain, thunderstep, groundstorm, rapture, prayer hits |
| gd_gideonh_spear (x3) | spear thrust / javelin hiss | lunge, javelin |
| gd_gideonh_heaven (x2) | the Sword of Heaven's ringing stroke | heaven; swordcombo hits (pitch 1.25, -10 dB) |
| gd_gideonh_shield (x3) | shield bash / skim | parry, shieldthrow, drop/shield, bounce/shield |
| gd_gideonh_halo (x2) | subtle halo hum | cast, drop/halo |
Events: data/guardian_events/gideon_hoh.json regenerated (guardian_events.py spec `gideon_hoh`: + prayer/rapture hits at 0.6, staff_floor groundstorm 0.22).

## VFX: gold lightning (scripts/combat/gideon_hoh_fx.gd `GideonHohFx`, wired in scripts/enemies/gideon_hoh.gd `GideonHoh`)
Pure GDScript, no Effekseer: jagged ribbon bolts (view-facing, re-jagged every 50 ms, fading), floor storms, a soft floor disc.
Colours: core (1.0, 0.76, 0.34), edge (0.92, 0.5, 0.1), ground (0.85, 0.47, 0.12). GIDEON_HOH_FX=0 = stock look.
| move | look | starts at |
|---|---|---|
| wind-up (all) | small gold crackle | the weapon point (hammer head / spear tip / sword tip / shield face) |
| combo | a fan of floor lightning out along the aim from each hammer blow (2) + a soft floor glow | hammer head |
| throw | the hammer flies out and back trailing lightning, lands with a burst; synced to the catch clip | hammer head |
| shieldthrow | the shield skims out and back trailing lightning | shield face |
| swordcombo | a gold blade cut per blow (3) | sword |
| heaven | lightning crowns the raised Sword of Heaven and runs down it, then the drive: blade into the stone, storm out to 5 m | sword tip |
| lunge | a broad (0.55 m) jagged spear of lightning along his aim + glow | spear tip |
| javelin | the spear flies along the aim trailing lightning, burst at the end | spear tip |
| rain | a bolt leaps up from the raised hammer, then 5 bolts strike the circles (+ splash) | hammer head / circles |
| thunderstep | a stamp of lightning, storm out from a step round his feet | feet |
| groundstorm | plant crackle growing round the planted head, then a bolt joins the hauled hammer to the stone and the storm runs out | planted hammer head |
| rapture | crown on the raised hand during the hold, then bolts up off it and the storm round him | raised hand |
| prayer | bolts off the clasped hands, storm round him | hands |
| any prop scaling in/out | a short warm-gold summon/dismiss flash (0.2 s bolt along the prop + a small glow) at the prop | the weapon |
| a blow landing | three short gold sparks on the hero | the hero |
Rules kept: warm gold only (no white cores, no pale rings, no cyan: test checks every colour); everything depth-tested; floor light and storms
cut at the walls by raycast (FloorClip for the warnings); nothing climbs over the wall tops (sky bolts <= 2.9 m; weapon crowns are short, 0.6-0.9 m);
no thin lasers (bolt width >= 0.12 m, the lunge 0.55 m); telegraphs are the stock warm dark patches (#8a5a20 at 40%) plus a small crackle.
**He never glows**: no Light3D on him, no emission or unshaded material on him (halo included): test.
Mood refs (owner, builds c18b77f concept-art/refs/gideon-fight2, MOOD ONLY): used for colour and feel only: warm gold branching lightning
against dark steel. No design, shape or composition was taken from them (none of their framing, figures or effects' shapes).

## Props restore (his script only)
FINDING: Godot's BoneAttachment3D copies only the bone's position and rotation, NOT its scale. The k12 clips summon and dismiss the
hammer, spear, sword and shield by scaling the hand-slot bones (handslot.r / handslot.l), so in game no prop ever vanished or appeared.
`GideonHoh.slot_scale()` (every physics frame) scales each hand-slot attachment's children by the slot bone's global pose scale
(base kept in meta), and `_watch_props()` fires the summon flash on each scale-driven change. `restore_props()` is a safety net: a slot bone
left below full size by a clip that does not key it is put back to ONE. Every k12 clip keys both slots, so it normally never fires.
(Connecting slot_scale to Skeleton3D.skeleton_updated reset the scales; the physics-frame call works.) Other guardians with
scale-dismissed props would need the same thing; it lives only in his script here, as asked.

## Armour
The Tripo plate (albedo ~0.65 near-white, metallic 0, roughness 0.8) read pale lavender-white at the game camera. GideonHoh.armour() duplicates
his surface material into `gideon_hoh_plate` with fight 1's final numbers (origin/tripo-rigs-gideon b68ba33b Gideon.armour: tint 0.8/0.78/0.72,
metallic 0.2, roughness 0.45, specular 0.5; no emission), so both forms read as the same silver steel with gold trim. Fight 1's first try
(metallic 0.45) read near-black on him too (tried at z8). GIDEON_ARMOUR=0 = the old look; GIDEON_HOH_ARMOUR="r,g,b,met,rough,spec" tries a look.

## Test spawn (ONLY what was added; remove when he is wired)
The SAME hunks as fight 1 (applied from its diff, so a merge sees identical lines), each marked `TEST SPAWN HOOK (gideon package)`:
1. `scripts/autoload/game_data.gd`: `GameData.load_test_mob(id)`: if `id` is not in mobs.json, merge `res://data/test_mobs/<id>.json` (minibosses + abilities).
2. `scripts/main.gd`: one line in the `guardian_fight` debug scenario, `GameData.load_test_mob(gid)`.
3. `tests/run_tests.gd`: the same `load_test_mob` line in the clip_events loop.
New for him: `data/test_mobs/gideon_hoh.json` (hp 1280, damage 38, scale 1.6, script res://scripts/enemies/gideon_hoh.gd, idle gideon_hoh_idle,
death gideon_hoh_death, 9 abilities + 4 enrage (heaven, groundstorm, rapture, prayer), shouts_pending). He is NOT in data/mobs.json or any spawn table.
Film: `--scenario=guardian_fight --mob=gideon_hoh`, floor 12, seed 52, refectory, zoom 8.

## Merge notes
- tests/run_tests.gd: the group list line and FX_ENV line both gain an entry here (`vfx_gideon_hoh`, `GIDEON_HOH_FX`) and in fight 1
  (`vfx_gideon`, `GIDEON_FX`): a textual conflict on those two lines; keep both entries. The test functions are appended at the end (keep both).
- data/guardian_sounds.json: `gideon_hoh` is inserted before `aria`; fight 1's `gideon` sits elsewhere. tools/derive_guardian_foley.py: entries appended at the end
  (may conflict with fight 1's appended entries: keep both).
- The test-spawn hook hunks are byte-identical to fight 1's.

## Checks
- Tests, one run with --retries 0 after a clean import (0 import errors): guardian_tripo, joint_lock, held_stow, own_clips_only, skinning,
  mob_models, first_circle_guardians, guardian_clips, clip_events, guardian_death_props, vfx_gideon_hoh: ALL TESTS PASSED,
  0 SCRIPT ERROR / Parse Error.
- vfx_gideon_hoh (23 checks) covers: the def loads with shouts pending; all 13 moves have their effect; warnings dark and translucent; no
  near-white or cyan colour anywhere in the palette (bright needs saturation >= 0.5, blue <= green, blue <= 0.4); he spawns as GideonHoh with
  his clips; the hammer head sits up the haft from his hand and the shield face on the shield, both full size; the lunge and the javelin run
  along his aim within 5 deg at 4 aims; the throw, rain call and blow start at the hammer head, the rapture at his hand, and the flying
  hammer leaves his hand; no thin bolts; floor storms and discs stop at the walls; sky bolts stay under the wall tops; each real attack fires
  the expected effects (per-move counts, summon flashes included); the shield really vanishes during heaven, groundstorm and prayer; warnings
  are FloorClip'd; the hit lands on the clip's hit frame (+-0.05 s); every prop is back at full size after each move; restore_props puts a
  dismissed slot back; no Light3D, no emission or unshaded material on him or his halo; his plate override is present; GIDEON_HOH_FX=0 = none.
- Takes (z8, floor 12, seed 52, refectory, never 23): a3 (3464 frames, 0 errors) and showcase s3 (3464 frames, 0 errors). Earlier takes
  a1/a2 were checked on FULL-size crops at the hit times and fixed: groundstorm's storm now starts where the hammer bit the stone (it came
  from the raised hammer head), weapon crowns are short instead of pillars from the ceiling, rapture starts at the raised hand (it started
  at his chest: the two hands' midpoint), armour (fight 1's first numbers read near-black). No check failed twice.
- Strut on the final installed clips (gideon_hb strut_gd_dump.py + strut_gideon.py, 2822 poses, 7 yaws at the game pitch): STRUT_FAILS 0
  (cape longest 0.21 m < 0.25). md5 of the installed gideon_hoh_clips.glb equals k12 c.glb (146cd95188eb95a6d39d11851b9f18ce).
- True peaks, all under -1.5 dBTP (limited at -1.9):
  - clips/gideon_hoh_combo_z8.mp4 -1.80 dBTP (true peak)
  - clips/gideon_hoh_groundstorm_z8.mp4 -1.90 dBTP (true peak)
  - clips/gideon_hoh_heaven_z8.mp4 -1.80 dBTP (true peak)
  - clips/gideon_hoh_javelin_z8.mp4 -2.20 dBTP (true peak)
  - clips/gideon_hoh_lunge_z8.mp4 -2.40 dBTP (true peak)
  - clips/gideon_hoh_prayer_z8.mp4 -2.00 dBTP (true peak)
  - clips/gideon_hoh_rain_z8.mp4 -2.10 dBTP (true peak)
  - clips/gideon_hoh_rapture_z8.mp4 -2.00 dBTP (true peak)
  - clips/gideon_hoh_shieldthrow_z8.mp4 -1.70 dBTP (true peak)
  - clips/gideon_hoh_swordcombo_z8.mp4 -1.70 dBTP (true peak)
  - clips/gideon_hoh_throw_z8.mp4 -2.00 dBTP (true peak)
  - clips/gideon_hoh_thunderstep_z8.mp4 -1.80 dBTP (true peak)
  - gideon_hoh_phone.mp4 -2.10 dBTP (true peak)
  - gideon_hoh_showcase.mp4 -1.70 dBTP (true peak)

## Notes / open
- Voice: placeholders until the takes are generated and imported.
- The halo has its own hum (foley) and its own drop sound but no light of its own, by the rule.
- The javelin and throw bolts run the full path to the wall at hit time: long, but broad and broken, not lasers.
- Death: the stock death effect plays (not his); the halo drops with its own sound.
