# Gideon, the Hand of Heaven (fight 2): package

> FINAL ROUND 3 (2026-12-13, WIP, NOT READY): clips, phone, showcase and sheets are cut from take **f19** / showcase **s15** (game 50abc17d, the one-hand Sword of Heaven). Ruling (b) passes its gates, but the coordinator's new arm check (wrist gate, forearm volume, great shield) fails across the clip library. See "Final round 3" at the end.
> (superseded) FINAL ROUND (2026-12-13, WIP, NOT READY): clips, phone, showcase, sheets and crops are cut from take **f18** / showcase **s14** (game a12b216f, clips v5). Review 7 found one HIGH left (the heaven hold hides the visor at side camera angles). See "Final round (f18 / s14)" at the end.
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

## Fix round 2 + k13 elbow fix (2026-12-12): package re-cut on the final clips

> Game `tripo-rigs-gideon-hoh` @9cf0e590 (WIP; clips k13e unchanged since 95a5a472, installed gideon_hoh_clips.glb md5 2a8c1b84...). Every clip, the phone cut, the
> showcase, sheets and crops in this folder are re-cut from the new final takes **f16** (after-only) and **s12** (showcase, hero hidden),
> z8, floor 12, seed 52, the refectory. Fix round 2's VFX (heaven lands in front of him, groundstorm low, throw one strand, rapture off the
> armour) and the k13 elbow fix are both in these takes.

### Fix round 2 VFX (scripts/combat/gideon_hoh_fx.gd)
- heaven: the bolts land 1.6-3.0 m in FRONT of him toward the hero (`heaven_land()`), from the sky offset along the camera's right; they no longer
  stand on the sword at his own feet and run through him.
- groundstorm: no rising column; two low strands haul into the cracks and four "hop" waves arc low (<= 0.36 m) along the longest cracks.
- throw: ONE strand from the hand, no side branches. rapture: columns lean out from the raised hand only; ring bolts start 0.9-1.2 m out round
  him, off the armour. LOW: javelin wake thicker (0.3), rain scorch gone by 1.1 s.

### k13 elbow fix (AMSA, lessons 18): what changed per clip
k12 had elbows bending backwards (elbow cap into the chest) in lunge / javelin / throw / combo / swordcombo (right) and combo / shieldthrow
(left), and forearm-roll breaks in 6 clips. k13 re-keys ONLY the arm chain (upperarm / lowerarm / forearm_tw / wrist / hand + the arm
helpers); the rig's skin changed only in the lowerarm / forearm_tw / wrist band (graded forearm twist). Tools and reports:
`tools/character_fit/gideon_hoh_elbow_k13/` in the game (build.sh, rekey/rekey.sh, rekey/rekey2.sh, rekey/k13e/k13e.sh).

| clip | change |
|---|---|
| all clips | true hinge about the rig's rest bend, elbow on the swivel circle, hand world kept at the keys, hand roll about the forearm spread (<= 12 deg/key at flex > 105), forearm twist re-fit |
| throw (r) | cocked pose hand-keyed: elbow out at shoulder height, forearm up, hammer up and back (was folded over the helmet). Upper-arm twist 170 -> 88 deg; forearm/elbow to helmet/crown 0.34 m (k13c 0.04); release direction 1.6 deg / tip 2.3 cm from k12 |
| javelin (r) | drawn-back hold hand-keyed overhand, spear forward (k13 had the upper arm 86 deg behind the shoulder cap); twist 52; spear to head 0.31 m |
| swordcombo (r) | weapon hand re-keyed: twist 96 -> 82; hits 1.4 deg / 2.5 cm from k12 |
| lunge (r), combo (r) | were bent backwards: re-hinged; hand roll spread (lunge 14 deg); combo r upper arm/hand + helpers |
| shieldthrow (l) | re-hinged; hand.l turned -16 deg about the shield's long axis 0.36-0.667 s + swivel -4 (hand exact): shield through his own left forearm 261 faces @f28 -> 0; release keys untouched |
| combo (l), heaven (l) | small swivel -6 deg (1.75-1.97 s) / 0.4 deg swing (0.58-0.70 s) to clear the left-arm caps |
| prayer | cape hem lifted off the floor (spring_cape_*_2 only): floor frames 27 -> 0 |
| groundstorm, rain, rapture, heaven | hinge/roll re-key only (no shape change at the game camera) |

### k13 gate numbers (final clips k13e)
- elbow_gate PASS (0/21 clips failing); rule check 0 bad frames (hinge <= 45 deg at flex 60, forearm roll <= 60 deg at flex > 110, flips <= 15 deg/frame); 0 inverted elbows.
- Upper-arm twist max 88 deg (throw r), 0 frames over 90 (shieldthrow l 79, combo l 71).
- Godot test elbow_gideon_hoh: worst hinge 43.8, roll 27.7, flip 10.4 deg (PASS).
- prop_gate 0 crossings (shield vs own forearm min 0.029 m); props vs head: hammer 0.30 m (throw), spear 0.31 (javelin), sword 0.17 (swordcombo), hammer 0.19 (combo), shield 0.36.
- Capscan 17 frames over caps (k12 21): heaven 2 (= k12), groundstorm 15 (= k12), the rest 0.
- Strut 0 fails (21 clips x 7 yaws; cape max 0.21 m, prayer f171 yaw +90; wing/hair 0); pops max 0.138 m (death l, pre-existing) < 0.15; floor 0.

### Before / after crops (`crops/fix2/`)
- `elbow_before_after_<clip>.jpg` (combo, groundstorm, javelin, lunge, rain, rapture, shieldthrow, swordcombo, throw): k12 over k13, game pitch, yaw 0 / 45 / -45 + elbow close-up.
- `rekey_throw_final.jpg` (k12 / k13c / final), `rekey_javelin_final.jpg`, `rekey_prayer_final.jpg`, `rekey_combo_final.jpg`, `rekey_combo_k13e.jpg`, `rekey_heaven_k13e.jpg`, `shieldthrow_final.jpg` (k13d over k13e, left-forearm close-ups), `shieldthrow_f25_k13d.jpg`, `rekey_swordcombo_k12/k13b/k13c.jpg`.
- `gideon_hoh_moves_side_by_side_k13.jpg` (earlier k13 take) and `gideon_hoh_moves_side_by_side_final.jpg` (final take f14).
- `strips/<move>_strip.jpg`: every move's whole clip from the final take, a frame every 0.05 s (what the reviewer watched).

### VFX fixes from the package review (game, this re-cut)
`scripts/combat/gideon_hoh_fx.gd`, `scripts/enemies/gideon_hoh.gd`. The rule behind all of these is the same: no lightning lies over his
own body ON SCREEN at the game camera (each check projects the bolt with the live camera, `_screen_gap`, against his body column).
- javelin (HIGH): the overhand throw comes down the line toward the camera, so the wake and the leave-crack projected straight down over his
  chest, thigh and greave. The crack and the wake now show only from JAV_CLEAR 1.3 m out (flat) and only where they clear his body on screen
  (the wake's tail is shortened to fit). The re-shown spear's summon flash (pointing down at the hero from the follow-through hand) is
  skipped for 1.5 s after a throw, like the dismiss flash.
- prayer (HIGH): the tent's bolts left his clasped hands at random, some down over his kneeling thighs or out from under the cape. Now 3
  bolts, in the directions clearest of him on screen (none toward the camera), each arching out at hand height first.
- throw (HIGH x2): the crack from the cocked hand at his shoulder lay across his chest; it now starts where the line leaves his body on
  screen. The returning hammer's wake only shows clear of him, and there is no "home" flash at the catch (it sat on his belt).
- rain (HIGH): the call clamped to the wall tops pointed DOWN over his helmet and chest when the hammer was high: it now always rises.
  Strikes on circles under or behind him move out (<= 2.1 m; spots behind him move sideways on screen) until clear of him on screen (+0.35 m margin) and his feet (`off_him`).
- thunderstep (MED): the stamp lands under the hammer head, out from him (it used a fixed world offset), and the four arches start 0.6 m out
  in the directions clearest of him on screen.
- Test vfx_gideon_hoh: new check "rain strikes land clear of him and the call rises from the hammer".
- Weapon-borne bolts start where they clear his body on screen (`clear_pt`): the blade crawl (swordcombo), heaven's hold (the sky
  arc now always rises from the raised tip; clamped to the wall tops it used to run DOWN over his helmet), prayer, the combo blow, and the
  summon/dismiss flash along a prop (a prop wholly over him gets a small burst at its far end). Test tolerance: the blow starts on its
  line from the hammer head within 1.2 m (was 0.35).

### Independent review (fresh reviewer agent each pass, whole-clip strips every 0.05 s + hit sheets + side-by-side + showcase contact)
- Pass 1 (take f11): 2 HIGH (javelin wake on his armour, prayer bolts on his legs) -> fixed.
- Pass 2 (f12): 5 HIGH: throw crack across the chest and catch flash on the belt, rain bolt over the chest -> fixed; heaven and rapture
  "arm over the head" = the designed raised-weapon holds (sword / hammer straight up beside the helmet, gate B k12 poses, not changed by k13).
  Later passes were told those three holds are the design and to flag only a real pass through / fold over the head.
- Pass 3 (f13): 6 HIGH: combo blow between his legs, heaven hold arc down over the helmet, summon/dismiss streaks over thigh and lap
  (heaven, prayer, groundstorm), sword crawl in front of the face -> fixed by `clear_pt` / the gather clamp; rain arm "through the head"
  (rain hold, design pose; open, see below).
- Pass 4 (f14, this cut): 2 HIGH: (a) rain 32.85-33.10 s, a rain strike landing BEHIND him stood over his head and shoulders (off_him moved
  it further back, still over him on screen); (b) prayer 50.00-50.10 s, the sword's dismiss flash diagonally over his thigh. Both fixed in
  game 9cf0e590 (spots behind him move sideways; summon margin 0.3 m), NOT yet re-cut (final take f15 / showcase s11 chained, see handoff).
  MED open (animation, not VFX; for the coordinator): heaven two-handed grip hides the visor ~2 s; groundstorm long hunched hold with the
  hammer head at the floor and the raise crossing the face; javelin wind-up upper arm over the crown (k13d hand-key, 0.31 m clear in 3D);
  rapture long T-pose hold; combo/swordcombo carry with the hammer head on the belly plate; lunge thrust foreshortened at this camera;
  the halo slot drifts off the head when he leans (haloslot keyed at the head's rest). LOW: cape heap in combo recovery, thunderstep arcs
  behind the shins, short tip-down transitions (javelin, swordcombo), small rapture arcs on the shoulder.
- Passed every pass: amber 3D bolts, no white rings, no cyan, no glow on him; elbows/wrists/forearm roll natural, no inverted elbow or
  candy-wrapper twist at the game camera; feet planted; cape never through floor or legs; hits land where aimed; death reads.

### Checks (this cut)
- Final takes f14 (after-only, 3464 frames, 0 errors) and s10 (showcase, hero hidden, 3500 frames, 0 errors; death mid-fall +1.77 / ground +2.58 from contact_sheet.death_pick).
- True peaks (dBTP, `crops/fix2/peaks.txt`): clips -1.9 .. -5.2, phone -2.4, showcase -1.9. All <= -1.5.
- vfx_gideon_hoh ALL PASSED on 9cf0e590's predecessor (v13w); clean import 0 SCRIPT/Parse errors (2 known stale uid://bxbxed3ge14y7 lines);
  12 groups --retries 0 on the f14 code: see handoff (t13q) -- the f15 chain reruns all 12 on the final code.
- Strut (clips k13e, unchanged): 0 fails, 21 clips x 7 yaws, cape max 0.21 m.

## Finish pass (f16 / s12, game e01e5170, WIP -- NOT READY)
- Coordinator rulings: (1) the combo blow bolt starts at the hammer head, or at the first point of its line clear of his body on
  screen, within 1.2 m of the head (vfx_gideon_hoh test, passes). (a) Halo: the slot was already rigid to the head bone; it sat 0.30 m
  behind the helm and read as floating in leans. Moved to pos [0, 0.3, -0.2] (halo gate min 0.081 m to his body) and the death clip's
  halo-drop keys were compensated so it still lands flat (floor 0.004 m). See `crops/fix2/halo_lean_f16.jpg`. (b) The combo carry
  hammer only touches the belly plate (0 faces crossing, 0.054 m), so it was left. (c) The groundstorm raise covers the face 0.000 in the
  game view (prop_gate) and passes in about 0.15 s, so it was left.
- Self-check at full size: the rain strikes at about 32.7-33.25 s land on the hero and beside him, none over his head or shoulders
  (`crops/fix2/rain_strike_f16.jpg`). The prayer dismiss at 50.00-50.10 s is beside his hip, and the shield's far-end burst no longer
  lands on his chest (`crops/fix2/prayer_dismiss_f16.jpg`). The rapture ring no longer drops bolts at his feet when he is by a wall.
- Whole-clip strips every 0.05 s: `crops/fix2/f16strips/`. Side by side: `crops/fix2/gideon_hoh_moves_side_by_side_f16.jpg`.
- True peaks (dBTP, `crops/fix2/peaks.txt`): clips -1.9 to -3.1, phone -2.0, showcase -2.1. All are at or below -1.5.
- Tests: t13q (12 groups, 9cf0e590) ALL PASSED. t13r (12 groups, f16 code): 1 FAIL, a rapture ring bolt landing 0.43 m from his
  axis by a wall. That is fixed in e01e5170, and vfx_gideon_hoh (v13z) is ALL PASSED after the fix. Worst elbow hinge 43.8, roll 27.7,
  flip 10.4. The f16 take predates the rapture fix, which only changes rapture next to a wall.
- Review pass 5 (fresh agent, f16 + s12): 8 HIGH, 7 MED.
  - VFX HIGH, open:
    - throw ~8.20 s: the bolt is drawn over his right leg.
    - swordcombo ~15.86 s: a bolt is drawn over his thigh and shin.
    - thunderstep 36.43-36.78 s: the cracks and arcs run over his shield, cape and legs.
    - prayer 52.45-52.60 s: the tent bolts are drawn over his clasped hands and thigh.
    - combo, showcase +0.80 s: the blow bolt runs down over his legs.
  - Overhead holds and arms across the face (animation, for the coordinator):
    - heaven 19.3-21.4 s: both hands at the visor, so the face is hidden about 2 s, and the blade crosses the halo.
    - rain 32.2-33.4 s: the hand and haft are in front of the visor for more than 1 s, and the hammer passes through the halo.
    - groundstorm 41.30-41.70 s: the post-slam raise crosses the visor (the prop_gate game view said 0.000).
  - MED: shieldthrow has no hammer and both arms hang empty; groundstorm cracks touch his front foot, and the hit comes after the hammer
    lifts; rapture's player hit lands about 0.1 s before the bolts, and a bolt crosses his right gauntlet; the halo is flat-looking in
    javelin ~28.8 s; the prayer hit has no visible contact with the player; the swordcombo blade hangs down at the hit.

## Final round (f18 / s14, game a12b216f, WIP -- NOT READY)
### Coordinator rulings applied
- VFX faults are only: a bolt that seems to start from or strike his own body; VFX over his face for more than 0.3 s; depth errors.
  Bolts passing in front of him in 3D are fine.
- Overhead holds are allowed. The face or visor hidden for more than 0.5 s, or anything through his head, crown or halo, is HIGH.
- Accepted MEDs: groundstorm cracks at the front foot; prayer contact; the swordcombo blade at the hit; the halo in javelin; flat ribbons.
### VFX re-judge of pass 5 (on f16 / s12)
- throw 8.20, thunderstep 36.43-36.78 and prayer 52.45-52.60 were judged OK: each bolt comes from the hand or the feet, in front of him.
- The swordcombo off-tip bolt ended on his own foot. It now lands at least BODY_R + 0.4 m out, slides sideways on screen until it
  clears him, and starts where its line first clears his body on screen.
- The showcase combo blow start now rides the hammer head.
- The rapture ring falls on the hit.
### Animation fixes (clips v5; tools/character_fit/gideon_hoh_elbow_k13/rekey/k13e/fin.sh, from the e01e5170 clips)
- **heaven**
  - The left hand slipped about 2 cm on the hilt in the 2.4-2.6 s ramp-down, so the sword went through hand_l (645 faces at f149).
    The cause: the two hands were matched at the wrist joint, and there were 24 fps keys.
    Now the arm keys are 60 fps over 2.3-2.7 s (densify.py) and both hands are matched at the hand joint (armik HM=1).
    Result: 0 crossings, and hand_l min 0.013 m, the same as base.
  - The sky hold is raised 0.32 m (the shoulder raise is capped at 137), moved 0.20 m to his left and 0.14 m back. The sword is carried
    0.10 m forward on the way down.
  - Face more than half hidden, longest run (s), at game pitch:

    | | yaw 0 | +20 | -20 | +40 | -40 | -50 | -60 |
    |---|---|---|---|---|---|---|---|
    | base | 1.85 | 1.68 | 1.75 | 0.47 | 1.70 | - | - |
    | v2 | 0.18 | 1.82 | 0.12 | - | - | - | - |
    | now | 0.12 | 0.08 | 0.02 | 0.15 | 0.05 | 0.22 | 1.68 |

  - Sword to head 0.096 m (at least 0.08); sword to halo 0.454 m.
- **groundstorm**
  - The left hand lets go of the shaft (0.26 m to his left, f117-f177), then from 2.15 s drops 0.16 m and stays a fist at his chest.
    In v4 it rose to the faceplate during the raise (review 6).
  - The hand/hammer crossing at f39 (159 faces, wind-up) is in BASE too: every joint over f0-f110 is identical, and base's worst
    crossing of 848 faces at f127 hid it. It is not new.
- **rain**: the raised hammer hand is 0.12 m forward and 0.04 m out.
- **shieldthrow**: both arms come up to a fists-up guard after the release.
### Gates (clips v5 = installed)
- Upper-arm twist max 88 (0 frames over 90). rule.py 0 bad. elbow_gate PASS (0/21).
- Blender capscan total 15 (k12 17): groundstorm 15 = k12, heaven 0.
- Strut 0 fails; floor 0; pops max 0.138 (death, pre-existing, under 0.15); halo body at least 0.081 m, props at least 0.236 m.
- tdiff: arm chain and helpers only (heaven arm tracks re-keyed 87 -> 107).
- prop_gate: no new crossings.
- Limb gate (base -> v5), per clip:

  | clip | base | v5 |
  |---|---|---|
  | groundstorm | 351 | 337 |
  | heaven | 405 | 442 |
  | rain | 106 | 107 |
  | shieldthrow | 205 | 205 |
  | total | 1067 | 1091 |

  - **Heaven is NOT within base.** arm_r>trunk rises from 166 to 202 frames, and its depth in the hold from 5.1 to 5.9 cm.
  - The cause is the raised right shoulder, which the face clearance needs. A raise cap of 130 or 124 hides the face again for
    1.0-1.9 s. Right-arm swivels of plus or minus 25 deg do not change it.
- Godot: clean import (0 SCRIPT/Parse errors; 2 known stale uid lines). All 12 groups, --retries 0: ALL TESTS PASSED (v3, v4 and v5).
  Elbow worst hinge 43.8, roll 27.7, flip 10.4.
### Takes, renders, peaks
- f18: 3464 frames, 0 errors. s14: 3500 frames, 0 errors. Floor 12, seed 52, the refectory, z8.
- Strips: `crops/fix2/f18strips/`; side by side: `crops/fix2/gideon_hoh_moves_side_by_side_f18.jpg`.
- Before/after: `crops/fix2/final2_*`. Heaven (f60/100/147/149/151 at yaw 0/+20/-20/+40, plus left-hand close-ups) shows the visor
  clear below the gauntlets at yaw 0 and +-20, and the left hand on the hilt with no crossing at f149. The groundstorm v5 left hand
  sits at his chest.
- True peaks (dBTP, `crops/fix2/peaks.txt`): clips -1.9 to -2.9, phone -1.9, showcase -1.9. All are at or below -1.5.
### Review (fresh agents)
- **Review 6 (f18 on v4): FAIL, 2 HIGH, both fixed in v5.**
  - The swordcombo bolt ended on his foot at 15.82 s.
  - The groundstorm left hand was at the faceplate at 41.32-41.55 s.
  - Its verdicts: heaven face, rain, groundstorm face, groundstorm hand and shieldthrow arms FIXED.
- **Review 7 (f18 on v5): FAIL, 1 HIGH, open.**
  - In this take he faces about 60 deg away from the camera (his right side to it). From there his right forearm crosses the visor
    for about 1.6 s (19.70-21.35 s). See `crops/fix2/heaven_hold_f18_review7.png`.
  - meas.py agrees: covered at yaw -60 and beyond, clear from -50 to +40.
  - Its MEDs are:
    - The swordcombo leap appears to start at his sabaton for 3-4 frames at 15.93 s.
    - The shield trail sits over his hip at 12.52-12.67 s.
    - The shieldthrow recovery arm swings across his chest at 12.70-12.90 s.
  - Its verdicts: rain, groundstorm face, groundstorm hand and the showcase combo PASS.
- **NOT READY.** An overhead two-hand grip cannot keep the visor clear from side angles past about 50 deg. For the coordinator:
  accept it at side angles, or change the heaven hold design (for example a one-hand raise, or the left hand off the hilt).


## Final round 3 (f19 / s15, WIP -- NOT READY: the new arm check fails library-wide)

**Coordinator ruling (b), the one-hand Sword of Heaven: done and gated.** (`tools/character_fit/gideon_hoh_elbow_k13/rekey/k13e/oh1.sh` on the v5 clips; the clips file is u2.)
- The left hand lets go of the hilt between 0.50 and 0.75 s. It holds a closed fist in front of his chest: the wrist sits 0.12 m in, 0.24 m below and 0.33 m forward of the left shoulder, and the fingers copy groundstorm's chest fist. It takes the hilt again for the cut between 2.30 and 2.55 s.
- The sword goes up in the right hand alone, out to his right and forward (wrist 0.12 m out, 0.45 m above and 0.26 m forward of the right shoulder), and the blade stays upright.
- On the way back, a bump forward and outward (2.30-2.56 s) keeps the sword and the hands clear of the helm.
- Both ramps are densified to 60 fps. The hit (2.65 s) and the VFX timing are unchanged.
- Face (meas.py, pitch 38): the longest run with the visor more than half hidden, in seconds:

  | yaw | -60 | -50 | -40 | -20 | 0 | +20 | +40 |
  |---|---|---|---|---|---|---|---|
  | v5 | 1.68 | 0.22 | 0.05 | 0.02 | 0.12 | 0.08 | 0.15 |
  | final 3 | 0.13 | 0.07 | 0.05 | 0.05 | 0.05 | 0.02 | 0.02 |

  At pitch 30-46 the run is 0.07-0.17 s at yaw -60. At yaw -65 to -70, with the camera almost at his right side, it is still hidden for about 1.8 s. That angle is outside the ruled range.
- Sword and hands to the head: at least 0.129 m. Halo: meas 0.439 m; halo_gate body 0.083 m, sword 0.300 m.
- Upper-arm twist: heaven r 88 (none over 90). The right-arm target grid showed that forward ≥ 0.26 is needed for twist ≤ 90.
- Elbow rule: RULE_BAD 0 (heaven l flex 121, roll 2). elbow_gate PASS (0/21). The worst hand turn is 14.3°/frame.
- prop_gate on heaven: 0 faces crossing of any kind. The sword does not go through hand_l in the release or the re-grip.
- Floor 0; strut 0.
- Capscan total 17 (k12 21, v5 15): heaven has 2 frames (wrist.r +3° at f147, in the return ramp). That equals k12 (2), but v5 had 0.
- Limb heaven: 442 (= v5), depth ≤ 4.5 cm. That is over the ruling's "about 420". A first try with the fist 0.24 m forward touched the chest plate for 103 frames (545); 0.33 m forward is clear of it. What remains is the arm-to-trunk armpit overlap from frame 0, plus 24 frames of hand_l on hand_r at the re-grip, the same as v5.
- tdiff vs v5: only heaven changed (the arm chain + helpers of both arms, and the left fingers). Nodes and skins are identical.
- **swordcombo bolt (cheap MED):** the leap now starts a third of the way from the first clear point (margin 0.35 m) to the landing. In f19 at 15.93 s it leaves the blade out toward the hero, not at his sabaton.
- Godot: import 0 errors. The 12 groups --retries 0 ALL PASSED on the f7/u1 clips and this fx; and again on the installed u2 clips (import 0 errors, 12 groups ALL PASSED). Elbow worst hinge 43.8, roll 27.7, flip 10.4.
- Renders: `crops/fix2/final3_heaven_yaws_p01.jpg` / `_p02.jpg` (f30-153 at yaw -60/-40/0/+20/+40/+60 and zoom 8). `crops/fix2/final3_ingame.jpg`: f19 at 19.40 s (the two-hand start), 20.40 s (the one-hand hold: visor clear, left fist at the chest) and 15.93 s (the swordcombo leap off the blade).

**NEW coordinator check (AMSA's fight-1 arm rejection, guardian_lessons §19): FAILS. It needs a re-key of every weapon arm, which does not fit in one round.**
- WRIST GATE (`k13e/wg.py`, every frame, both arms, hand vs the visible forearm = the wrist bone, which skins the far 3/4 of this rig's forearm): **WG_TOTAL 1231 frames** fail at least one limit, the same in v5 and in final 3 apart from heaven r. Per clip and arm, frames failing / total (worst value):
  combo r 136/143 (rad/uln 88, flex 100); heaven r 172/216 (rad 77, flex 58, roll 61; v5: rad 71, flex 45, roll 41); heaven l 115/216 (rad 47, unchanged from v5); swordcombo r 103/156 (rad 82);
  groundstorm r 141/191; groundstorm l 35; lunge r 71/96 (flex 99); javelin r 65/108; rapture l 100, r 160 (roll 31-34); rain r 38; throw r 36, l 15; shieldthrow l 13; combo l 10; thunderstep r 9; javelin l 8; catch r 4.
  Against the lowerarm instead, the count is 2181.
  **Cause:** the weapons were held with the hand broken 45-90° in radial/ulnar deviation and flex since the gate-B bake. Fixing it re-grips the weapon on the forearm line in every attack, which changes the weapon's path, the hits, the VFX anchors and the two-hand grips. That is the "planned technique pose set + grip IK" re-animation in §19.
- FOREARM VOLUME (`k13e/fv.py`, the roll step at the seam between the lowerarm and wrist skin bands): 924 frames over 45°. The right arm peaks at 62-73° (combo, groundstorm, heaven, swordcombo, javelin), where the seam keeps about 0.80-0.86 of its width. At the game camera the gauntlets still read full (8-panel page), but the numbers say the wrap is there.
  **Fix:** the rig needs a graded forearm_tw.r band (see forearm_20261212.md: forearm_tw.r has almost no skin), or corrective keys. Re-weighting changes the rig, so it must not be done inside a package round.
- WEAPON VISIBILITY: in `crops/fix2/final3_amsa_8panel.jpg` (AMSA's layout: zoom 8 front-left/front-right + close, for the heaven hold, swordcombo f30/f60 and javelin), the sword and spear read full length from both sides. None is a stub by the face.
- GREAT SHIELD: 1.095 m tall at glb scale (1.16 m model × 0.9423 slot), 1.15 m in game (× 1.05). His shoulder-to-knee is about 1.12 m (1.18 m in game), so it already spans shoulder to knee, like AMSA's reference. It is short of the "1.3-1.4 m" figure, which would be 1.17-1.25 × his shoulder-to-knee. Not rescaled: that needs a ruling, and the full prop_gate / death-drop / burst re-check plus a re-take.
- Review: not run. The take cannot be READY while the wrist gate fails across the library.
- Peaks (cut2, dBTP): clips -1.9 to -2.4 (loudest swordcombo -1.90), phone -2.70, showcase -2.10. All ≤ -1.5.
- Note: f19 / s15 were taken with the u1 clips. u2 moves only the left fist 9 cm forward, off the chest plate; the hold, the sword and the face are identical.
