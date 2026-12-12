# Gideon, the Hand of Heaven (fight 2): package

> FIX ROUND 1 (game 3fcb6dbc): see "Fix round 1" at the end. Clips, phone, showcase, sheets and crops in this folder are re-cut from the fix-round takes.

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

## Voice (request; the takes were imported in fix round 1, see below)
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
- Voice: imported in fix round 1 (see below).
- The halo has its own hum (foley) and its own drop sound but no light of its own, by the rule.
- The javelin and throw bolts run the full path to the wall at hit time: long, but broad and broken, not lasers.
- Death: the stock death effect plays (not his); the halo drops with its own sound.

## Fix round 1 (coordinator, 2026-12-12): real 3D lightning, a read per move, armour, voice

Game `tripo-rigs-gideon-hoh` @3fcb6dbc. Everything below was looked at full size at the game camera (z8, floor 12, seed 52, refectory).

### What is new in this folder
- `crops/fix1/gideon_hoh_moves_side_by_side.jpg`: ONE page, every move's peak frame at the game camera, side by side.
- `crops/fix1/heaven.jpg`, `groundstorm.jpg`, `javelin.jpg`: full-size frame strips of the three moves the brief named.
- `crops/fix1/gideon_hoh_armour_before_now_z8.jpg`: the same moment of the take, shipped package (before) and now, at z8.
- `crops/fix1/strips/`: every move's whole after-only clip as frame strips every 0.05 s (what the reviewer watched).
- `clips/`, `gideon_hoh_phone.mp4`, `gideon_hoh_showcase.mp4` + contact sheet, `sheets/`, `crops/`: re-cut from the new final takes.

### 1. Lightning: real 3D bolts, not a floor sticker
`scripts/combat/gideon_hoh_fx.gd` rewritten:
- Every strike is 2-4 short-lived branching ribbons: camera-facing segments along a jagged 3D path (offsets random-walk on BOTH axes
  across the path, so every bolt has depth), 0-2 short side forks each, rebuilt with fresh jags every 0.04-0.07 s, 0.25-0.45 s life.
  The 12-ray floor starbursts (`floor_storm`) and the painted floor light (`disc`) and glow cards are gone.
- Colour: a gold core (0.95, 0.60, 0.16), amber body (0.84, 0.42, 0.08), darker amber edges (0.54, 0.23, 0.04): hue 23-33 deg,
  saturation >= 0.8, no channel over 0.95, so never lemon, never white. Depth-tested, unshaded, no light, nothing on him.
- Floor marks are small and dark: a scorch (EvelynFx.scorch_mark, dark brown, radius <= 0.6 m) where bolts strike, and for groundstorm a
  dark crack decal whose amber seam cools to stone. Cracks and floor arcs are cut at the walls (rays on the walls' layer, as FloorClip);
  sky bolts start under the wall tops (2.9 m). The stock landing-wide scorch is replaced by these.

### 2. A read per move (peak frames: `crops/fix1/gideon_hoh_moves_side_by_side.jpg`)
| move | silhouette |
|---|---|
| combo | two-pronged claw: two short bolts from the hammer head down onto the stone just ahead, small scorch |
| throw / catch | a crack off the hammer down the first 3 m of the line as it leaves, the hammer flying in one trailing ribbon, back the same way |
| shieldthrow | twin streaks: a ribbon off each rim of the skimming shield |
| swordcombo | along the blade: lightning crawls hilt to point and leaps on from the point down the cut |
| heaven | VERTICAL: lightning on the raised blade in the last 0.6 s, then three bolts strike DOWN from the dark 6 m up (each grows top-to-floor in 0.12 s from the hit frame), a column off the top of the screen onto the spot the blade is driven into; a small dark scorch a beat later |
| lunge | level lance: two near-straight bolts off the spear point along his aim |
| javelin | thrown AT the hero (chest height, 0.4 m past him; it used to sail 12 m over his head to the far wall): a short crack off the point as it leaves, the flying spear's own wake ribbon behind it, a little burst rising where it drives in |
| rain | a call up from the hammer, then thin bolts falling from the dark on each circle, away from him |
| thunderstep | dome of arches: a bolt from the hammer to his feet, then four arcs leaping out and landing round him |
| groundstorm | hammer plant: dark radial cracks creep out from it through the wind-up, then run to ~1.8 m while three arcs RISE from the hammer point |
| rapture | columns up from his raised hand into the dark (wind-up glow only in the last 0.45 s), then an umbrella: 3-4 bolts fanning down from one point high over him to a ring a few steps out, a small scorch at each foot |
| prayer | tent: bolts from his clasped hands down to the stone a step round him |

### 3. Armour
Fight 1's ROUND-2 approach (tripo-rigs-gideon 54435d8e/254f1177; the round-1 numbers that read near-black are gone): his body material is
kept exactly and a second pass of his own shader `assets/characters/guardians/gideon_hoh/gideon_hoh_plate.gdshader` (fight 1's shader, the SAME
values: tint 0.86/0.95/0.86, keep_sat 0.35, contrast 1.15, metallic 0.12, rough 0.32, spec 0.7, no emission) lays silver steel over the
plate only, blended by HIS OWN mask `gideon_hoh_plate_mask.png` (his texture and UVs differ): built from his faces (fight 1's tooling, ported:
cape and spring cape out; his great helm by colour only so its hood and crown stay out) and texels (low saturation, mid/high value, not warm:
gold trim, sun emblem, crown, leather and cloth out). His face is behind the visor. The test checks 10 non-plate texels (cape, hood, crown,
gold trim, leather) are 0 in the mask and 6 plate texels are steeled, and that the base material is unchanged.
Before / now at z8: `crops/fix1/gideon_hoh_armour_before_now_z8.jpg`.

### 4. Voice (George, builds claude/project-thread-mccams fd3be32, 81 takes)
Picked by measurement exactly as fight 1 (scratch `vox_hoh.py`: sounding length in the line's or effort's window, no clipping, fewest extra
bursts, least trailing silence, then loudest). Shouts (42, one take each) and the bark and death line trimmed to speech, voice_fx gideon_hoh
(pitch 0.93 shifted, hp 80, lp 9000, echo 110/220), loudnorm -18 LUFS / -2 dBTP; efforts by gen_efforts' steps to WAV.
Picks (full reasons in the import notes): bark t0, death line t2; grunt_1/2/3 c0, hurt_1 c2, hurt_2 c1, stagger_1 c0, stagger_2 c1,
breath_1/2 c2, roar_1 c1, death_1 c2. All in game peak <= -2.4 dBFS (lines) / 0.81 (efforts); no take clipped.
Wiring: data/voice_fx.json gideon_hoh, data/voice_cast.json gideon_hoh = George (JBFqnCBsd6RMkjVDRZzb, the same man as fight 1),
data/voice_lines.json bark, tools/voice/efforts.json gideon_hoh, guardian_sounds gideon_hoh kits heavy + voice (stagger:grunt -> his
stagger, death:breath -> his breath; placeholders dropped), test def shouts live (14 keys), GideonHoh._die says voice_death_gideon_hoh.

### 5. NOTE (not fixed): which other Guardians dismiss props by bone scale
Scanned every glb on every origin/tripo-rigs-* branch (15 branches, 469 glbs) for animation scale tracks that take a bone under 0.1:
- Only Gideon HoH dismisses props by hand-slot scale (handslot.r: catch, empty, heaven, javelin, lunge, prayer, shieldthrow, swordcombo,
  throw; handslot.l: empty, groundstorm, heaven, prayer, shieldthrow). His GideonHoh.slot_scale() handles it.
- Isaac, Lazarus and Lazarus (chained) Spawn_Air / Spawn_Ground scale the WHOLE rig from 0 (root, IK controls, handslots and chains
  included). If their spawn is ever played with props attached, the BoneAttachment3D props would show at full size while the body grows:
  they would need the same slot_scale fix (or the props hidden during the spawn).
- No other Guardian (Abbess, Aria, Bell-Ringer, Cerberus, Evelyn, Evelyn Judged, Gideon fight 1, Gorger, Inquisitor, Lucia, Olivier, Ravus)
  keys a prop bone to 0.

### 6. Tests
vfx_gideon_hoh now checks: amber-to-gold palette (hue 18-45, saturation >= 0.6, max channel <= 0.97, min channel < 0.35, edge darker than
the core; crack and scorch colours dark); real 3D bolts (mesh spread >= 4 cm on all 3 axes, 2-4 main ribbons per strike, 9 strike kinds);
heaven's bolts start >= 1.8 m up and end within 0.3 m of the sword's landing; groundstorm lays one crack decal (>= 4 cracks, <= 2.45 m) and
its arcs rise >= 1.2 m from the hammer point; scorch marks <= 0.6 m; cracks and arcs stop at the walls; the plate mask leaves non-plate
texels unchanged and the base material untouched; fight 1's steel values; the voice is in (every shout, line and effort file present).

### Self-review and independent review
A fresh reviewer agent got ONLY the images (side-by-side page, heaven/groundstorm/javelin strips, the armour strip, the showcase contact
sheet, full-size crops and every move's WHOLE after-only clip as frame strips every 0.05 s) and a checklist (3D bolts not a sticker, each move
distinct, amber/gold no white or lemon, no glow on him, effects start at the weapon or hand on the hit frame, no ring outlines, small dark
floor marks, quick fades, reads at z8, armour silver not lavender or gunmetal, face/cloth untouched). Three passes:
- Pass 1 (take f2): HIGH javelin (a standing stripe, not on the spear). MED: heaven/rain/rapture alike, wind-up flicker on the raised
  sword for 1.7 s and on his arm in rapture, the throw crack running off-screen. All fixed: rapture is an umbrella from one apex, the
  holds only show in the last 0.6 / 0.45 s, the throw crack is the first 3 m, groundstorm's rise lower.
- Pass 2 (take f3): HIGH javelin (the trail ran right while the spear "flew to the hero") and heaven (bolts read as rising from the floor).
  Root causes found by a debug take: the javelin flew 12 m along the aim from a hand 3 m up, sailing over the hero to the far wall, and the
  long horizontal ribbon was the hand's dismiss flash of the thrown spear (the same flash made the throw's "column by his head"). Fixed:
  the javelin is thrown at the hero, its trail is the flyer's own wake, and a thrown prop skips the dismiss flash; heaven's bolts come from
  6 m and grow downward.
- Pass 3 (final take f7 / showcase s6): NO HIGH flags. PASS: 3D bolts, heaven down from above, groundstorm cracks + rising arcs,
  javelin wake arriving at the hero, colour, no rings, small dark floor marks, quick fades, reads at z8, armour clean silver with gold
  trim, nothing broken. Open MEDs (not fixed this round): heaven and groundstorm are both tall columns at their peaks (groundstorm's cracks
  tell them apart); rapture's umbrella bolts drape over his armour; the throw's crack is in three pieces and its main zigzag starts in
  the air rather than at his hand. LOW: rain's dim amber circles, the thin javelin wake, a slight cool cast in the steel highlights.

### Checks
- Clean import (0 SCRIPT/Parse errors); his 11 groups (guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models,
  first_circle_guardians, guardian_clips, clip_events, guardian_death_props, vfx_gideon_hoh) --retries 0: ALL TESTS PASSED (tf9, after the last change).
- Final takes: after-only f7 (3464 frames, 0 errors), showcase s6 (hero hidden, 3464 frames, 0 errors); clips not re-baked.
- True peaks (dBTP): clips combo -2.2, groundstorm -2.2, heaven -2.0, javelin -2.0, lunge -2.3, prayer -2.0, rain -1.9, rapture -2.4, shieldthrow -2.1, swordcombo -2.1, throw -2.1, thunderstep -2.1; phone -2.4; showcase -2.5. All under -1.5.
- Strut on the final: clips unchanged since bake k12 (gideon_hoh_clips.glb md5 146cd951..., game d3c78848), so the k12 strut stands: 21 clips x 3 yaws, wing/hair/cape, 0 over, longest cape 0.21 m (no stiff slab).
