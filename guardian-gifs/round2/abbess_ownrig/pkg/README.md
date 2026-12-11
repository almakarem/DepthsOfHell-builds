# Drowned Abbess package (voice, foley, wiring, VFX) - round2/abbess_ownrig/pkg

Branch `tripo-rigs-abbess` (on the gate-B rig 6644946, bake k7; her clips are not changed). Everything below was checked in
the game at the game camera (zoom 8, floor 12, seed 52: the refectory, a closed room), real game lighting (no dev light).

## Files here
- `ba/abbess_<move>_z8.mp4`: before | after per move (before = take b1z8: 6644946 data and `ABBESS_FX=0`, the stock look and
  sounds; after = the final take f2). Sound is the new take's.
- `abbess_phone.mp4`: phone cut, every move before then after, each with its own sound.
- `abbess_showcase.mp4` + `abbess_showcase_sheet.jpg`: the after fight with the hero hidden (take s6), the death in full
  with about 1.5 s on the body (live summons cleared first, `--clear=1`). Death tiles from `handoff/tools/contact_sheet.py`
  `death_pick` (lessons section 16).
- `sheets/after_<move>.jpg`, `sheets/before_<move>.jpg`: frame strips at fixed offsets from each move's start.

Code: `tripo-rigs-abbess` b92a9af (package commit).

## Voice: recast to the premade voice "Lily" (TTS by the coordinator; nothing called from here)

**Cast.** `data/voice_cast.json` voices.abbess = `pFZP5JQG7iQjIQuC4Bku` (ElevenLabs premade "Lily"; no other character uses it).
Her voice_fx is kept (`data/voice_fx.json` voices.abbess: rubberband pitch 0.88 formant shifted, highpass 100 Hz,
4.5 Hz vibrato, low-pass 4.2 kHz, the cloister echo `aecho=0.8:0.85:300|600:0.32|0.2`).
- **Why the recast (two clashes):**
  1. The first takes (request aee5e617, takes 9731a53, `audio_req/abbess_voice/`) used Sister Madeleine's voice
     (`jCSvOm4wXJTLeE1dvy1j`). Madeleine is a mob in the same circle (mobs.json, Luvart's vessel in the Chapel of Louviers, 3 lines).
  2. The second request (013719de, `audio_req/abbess_voice2/abbess_voice2.json`) picked Kara's voice (the only designed female
     voices in voice_cast.json are guardian_female, madeleine, nyx and kara). The coordinator rejected it: Kara is a Hall
     keeper the player hears constantly, a worse clash. The coordinator recorded the same request with Lily instead
     (`audio_req/abbess_voice2/abbess_voice2_lily.json`, takes 2f42f6a `audio_req/abbess_voice2_out/`: 27 shouts, 48 effort candidates).
- **Rule for the next cast:** before choosing a voice, check that no NPC, boss, mob or narrator in `data/voice_cast.json`
  (and `data/voice_script.json` speakers) uses it, hub keepers included.
- **Open:** her two older lines (`abbess_bark` "Kneel, child...", `death_abbess_back`) were recorded before this package in
  guardian_female and are not re-recorded; they now differ from her new voice. Re-record both with Lily.

**Shouts.** 27 (9 moves x 3 different short lines, one take each; tags kept short, `[cold, devout]`): `data/mobs.json`
minibosses.abbess.shouts (abbess_hook, convent_bell, abbess_splash, abbess_baptism, abbess_sink, abbess_vespers, abbess_flood,
abbess_bellall, enrage), `data/voice_script.json`. Import (W/scripts/vox_import2.py, no network): raw takes kept in
`tools/voice/raw/abbess_shout_*.mp3`; each trimmed to its sounding part first (-42 dB gate, 30 ms lead, 120 ms tail), then
her voice_fx and loudnorm -19 LUFS / -2 dBTP -> `assets/audio/voice_abbess_shout_*.mp3`, 1.3-3.6 s in game (the echo tail
included). Checked by length, burst count and level (vox_qa2.txt, spectrogram sheets), not by ear; none runs long the way a
read-aloud tag does.

**Efforts.** 16 (`tools/voice/efforts.json` guardians.abbess; `chant` is a new kind for her vespers), 3 candidates each.
Picked by measurement (W/scripts/vpick.py): sounding length inside the kind's window, no clipping, a single burst for the
short kinds, then loudest; her voice_fx applied, levelled to the kind's RMS -> `assets/audio/vox_abbess_*.wav`.

| effort | picked (measured) | in game |
|---|---|---|
| breath_1 | c0: 1.16 s sounding (window 0.40-1.60), 1 burst(s), rms -24.9 dB, clip 0 | 1.38 s, peak 0.27 |
| breath_2 | c1: 1.00 s sounding (window 0.40-1.60), 1 burst(s), rms -20.0 dB, clip 0 | 1.32 s, peak 0.18 |
| chant_1 | c1: 2.20 s sounding (window 0.80-4.00), 2 burst(s), rms -21.9 dB, clip 0 | 2.92 s, peak 0.50 |
| chant_2 | c1: 2.86 s sounding (window 0.80-4.00), 2 burst(s), rms -20.3 dB, clip 0 | 3.48 s, peak 0.51 |
| death_1 | c1: 2.16 s sounding (window 0.70-2.20), 2 burst(s), rms -24.6 dB, clip 0 | 2.70 s, peak 0.80 |
| death_2 | c2: 2.26 s sounding (window 0.70-2.20), 2 burst(s), rms -21.1 dB, clip 0 | 2.70 s, peak 0.73 |
| grunt_1 | c0: 0.34 s sounding (window 0.15-0.80), 1 burst(s), rms -21.4 dB, clip 0 | 0.88 s, peak 0.68 |
| grunt_2 | c2: 0.66 s sounding (window 0.15-0.80), 1 burst(s), rms -15.8 dB, clip 0 | 1.30 s, peak 0.72 |
| grunt_3 | c1: 0.64 s sounding (window 0.15-0.80), 1 burst(s), rms -19.6 dB, clip 0 | 1.20 s, peak 0.75 |
| grunt_4 | c2: 0.72 s sounding (window 0.15-0.80), 1 burst(s), rms -20.9 dB, clip 0 | 1.22 s, peak 0.75 |
| hurt_1 | c2: 0.62 s sounding (window 0.15-0.80), 1 burst(s), rms -17.6 dB, clip 0 | 1.18 s, peak 0.77 |
| hurt_2 | c0: 0.62 s sounding (window 0.15-0.80), 1 burst(s), rms -19.2 dB, clip 0 | 1.06 s, peak 0.76 |
| hurt_3 | c1: 0.74 s sounding (window 0.15-0.80), 1 burst(s), rms -20.1 dB, clip 0 | 1.30 s, peak 0.89 |
| last_breath_1 | c0: 1.24 s sounding (window 0.70-2.20), 1 burst(s), rms -21.4 dB, clip 0 | 1.54 s, peak 0.39 |
| roar_1 | c1: 1.96 s sounding (window 0.90-2.60), 1 burst(s), rms -8.5 dB, clip 0 | 2.58 s, peak 0.81 |
| roar_2 | c1: 1.54 s sounding (window 0.90-2.60), 1 burst(s), rms -12.5 dB, clip 0 | 2.12 s, peak 0.70 |

## Foley (library only)

Built by `tools/derive_guardian_foley.py` (her `gd_abbess_*` entries; sources in the comments there), layered,
varispeed-pitched and filtered from files already in `assets/audio`. 25 new wavs. Wired in `data/guardian_sounds.json`
guardians.abbess (kits `light` + `voice`) and `data/guardian_events/abbess.json` (tools/character_fit/guardian_events.py:
swish and breath moments added for her).

| sound (files) | where it plays | built from (source x speed) |
|---|---|---|
| `gd_abbess_step_1..4` | every step: soft wet bare feet | gd_step_bare_1..4 x0.92 (low-passed), step_wet_1..4 x1.05, gd_cloth x1.2 |
| `gd_abbess_habit_1..3` | swish: the sodden habit turning | gd_cloak_swish_1/2 x0.72-0.82, gd_cloth_1..3 x0.8, a drip of step_wet x1.35 |
| `gd_abbess_knock_1..3` | the crozier's butt on stone (baptism, flood, rise) | gd_staff_butt_1/2 x0.9, hit_stone_1..3 x0.8, hit_metal_1..3 x1.15 (ring), impact_earth x1.3 (thud) |
| `gd_abbess_chime_1..3` | the handbell rung once (flood cast, vespers' prayer bell, hook) | vault_toll x2.3-2.54 and x3.1-3.3 (upper partials), gd_shield_parry_ring x1.45-1.55 |
| `gd_abbess_toll_1..2` | the handbell's toll (convent_bell, bellall) | vault_toll x1.5/1.515 (two detuned, beating) and x0.75 (body), gd_shield_parry_ring x1.1, hit_metal x1.3 (clapper) |
| `gd_abbess_breath_1..3` | her breath under the vespers chant, idle | cast_breath_1..3 x0.7, cast_wind x0.6, cast_holy x0.6 |
| `gd_abbess_water_1..3` | holy water flung and landing (splash, flood) | impact_water_1..3 x0.9, cast_water x0.95, step_wet x1.25-1.4 (patter) |
| `gd_abbess_sink_1..2` | her sink into the floor and the rise out of it | travel_water x0.6, impact_water x0.6, break_stone x0.6, fire_douse x0.7 |
| `gd_abbess_bell_drop_1..2` | the handbell let fall in her death | gd_shield_parry_ring x1.25, vault_toll x2.0-2.1, hit_metal x1.1/1.3 |

The hook's drag keeps the stock chain haul.

## Wiring

- `scripts/combat/abbess_fx.gd` (new, `AbbessFx`): finds the crozier (`handslot.r`: its crook and its iron butt, measured
  from the mesh) and the handbell (`handslot.l`, its mesh centre). Every effect is Effekseer, world space, depth-tested,
  parented to the level. No Light3D and no `Effects.light_flash`: nothing lights her body (test checks it).
  `ABBESS_FX=0` gives the old look back (test checks it).
- `scripts/enemies/abbess.gd` overrides (no shared code changed):
  - convent bell: the peal at the bell (kept on it while it rings) and the toll's ring of force on the floor; each sister
    wells up out of water;
  - bellall: a smaller peal at the bell per wave, each ring passing as her band of force;
  - hook: the crook's sweep at its own height and a lash of water racing out along the aim, placed on her aim line at the
    crook's reach (`hook_origin`; the crook swung out to her side put it off the line);
  - splash: holy water flung off the crook along the aim (Spray), each circle landing as a crown of water that leaves a pool;
  - baptism: the crozier's butt knocked on the stone at the ferrule (Knock), a geyser in the circle that swirls while you
    are held;
  - sink / rise: a dark pool closing inward as she goes down (Sink), her wake under the floor (Wake), an eruption up out of
    the floor where she comes up (Rise);
  - flood: the crook raised throws its water up (Spray turned up); each circle is water falling (Flood_Fall); the safe
    spots keep a dim candle-wax ring (`AbbessFx.SAFE`), with no stock light;
  - vespers: a small peal at the bell for the tell, then a slow violet halo with candle motes round her through the hold;
  - hit: a slap of cold water on the hero.
  - Every warning of hers goes through `FloorClip` (stops at walls).
- Effects: `vfx/src/VFX_Abbess_*.py` (13), helper `vfx/src/_abbess.py`. Palette: candle-wax at the hottest (a hairline at
  most), tarnished silver, grave violet, murky convent water; the holy water is a saturated convent teal over a dark
  underlay (final fix). Alpha-blended bodies, so nothing adds up to white over the pale floors.
- Tests: group `vfx_abbess` in `tests/run_tests.gd` (built and listed, no fire red, no pure white, bell and crozier found,
  her look on, FloorClip on all warnings, flood safe spots add no light, every move draws her own effect, each starts at the
  bell / the crook / the butt (< 0.2 m), toll ring at its radius, every bellall ring passes as her band, each flood circle
  is a fall, baptism draws its geyser, no Light3D, `ABBESS_FX=0` old look). `ABBESS_FX` added to the env switches
  `_fresh_state` resets.

## Stock bug fixed in her copy: the skyfall with safe spots drew no circles

FirstGuardian's "skyfall" with `safe_spots` (first_guardian.gd ~361) puts the first circle on the hero and retries the
hero's spot on every try until one is placed. A circle within lit + radius (3.5 m) of a lit safe spot is skipped, and the
lit spots are 2-5 m from the hero, so whenever one is that close the loop spends all its tries on the same rejected spot
and the move draws nothing. Her copy (`abbess.gd _flood_tele`) only uses the hero's spot on the first try. Monte Carlo of
the exact loop, 20,000 casts each: stock 87.6% of casts draw NO circle (mean 2.2 of 18); her copy 0% (mean 18.0).
**Lucia's eclipse uses the same stock code and has the bug.** Shared code not touched; written up for AMSA in
`handoff/followups.md` with the one-line shared fix.

## VFX review (vfx-review rubric, /20 as scored; 2 fresh scorers per round, never the author)

| move | r1 avg | r2 avg | after r2 (unscored, the round cap) |
|---|---|---|---|
| hook | 7.5 | 9 | final fix: holy-water teal sweep over a dark underlay, teal lash (was a pale silver arc and a near-white floor streak) |
| convent bell | 12.5 | 12 | - |
| splash | 8 | 9 | final fix: the fling off the crook a bigger teal fan over a dark underlay with more, larger drops (was a grey puff); landing ripples teal |
| baptism | 10.5 | 8 | final fix: teal geyser with a dark core, teal swirl and ripple (the geyser vanished on the pale floor; swirl and ripple read as white rings) |
| sink / rise | 12 | 12 | final fix (rise only): teal eruption with a dark core, teal rings out (was pale silver with near-white rings) |
| vespers | 8.5 | 7 | after r2: outer band dark silver 104,96,120 + violet halo (was near-white) |
| flood | 12.5 | 12 | after r2: safe-spot ring dimmer candle-wax (AbbessFx.SAFE 0.62,0.44,0.2,0.45; was near-white) |
| bellall | 13 | 12.5 | - |

None reached ship (18+). Both scored rounds were used, so the last fixes are unscored and checked by eye on the strips
(`sheets/after_<move>.jpg`, take f1) against take a4z8 (round 2's build):
- Scorers' round-2 wants: more visible water bodies (splash, baptism geyser), the bell's peal disc looks reticle-like, bell
  and bellall too alike, flood / sink / rise read apart (rise the weakest).
- One targeted fix each, then frozen: hook, splash (Spray + the landing's ripples), baptism, rise, all with the same idea:
  holy water as WATER at z8, a saturated convent teal over a dark underlay (`_abbess.HOLY`, `HOLY_DK`; `torn_ring(band=...)`),
  never pale silver. Vespers and flood got their fix after round 2 (above). Bell and bellall unchanged.
- Looked at in takes f1 and f2 (zoom 8; f2 adds the self-review fixes to flood and the peal): hook +0.7/+0.8 a blue-teal arc at the crook's sweep and a teal lash on the floor, no white
  streak; splash +1.0/+1.1 a teal spray off the crook, landings teal crowns and rings; baptism +1.1/+1.3 a dark teal swirl
  and geyser in the circle, no white ring; rise +2.5/+2.6 a teal column racing up round her and teal rings out, apart from
  the sink's violet ring and black cracks (+0.9/+1.2) and the flood's pale falling streaks; vespers a faint violet halo, no
  near-white band; flood safe rings candle-wax, dimmer than a4's; f2 flood falls teal with no pale impact ellipses, the peal at the bell a bronze ring instead of a pale rim.

## Self-review (guardian_lessons section 13)

One fresh reviewer, given only the strips, the showcase contact sheet and the videos of take f1/s5 plus the package's
checklist (reads at z8, no white rings, starts at the crozier or bell, no light on her, moves distinct, water reads as
water, floor effects on the floor, death in full). Its flags, checked against the frames:

| flag | verdict | what was done |
|---|---|---|
| flood: falls near-white, pale-white ripple ellipses at each impact (2.15-2.6 s) | real (rule: no white rings) | falls teal (112,164,182 / 90,140,160), ripple band HOLY teal (`VFX_Abbess_Flood_Fall`); take f2 |
| bell / bellall / vespers tell: the peal at the bell has a pale grey-white rim | real | the peal's ring band is bell metal (WAX_DIM 196,168,108) instead of pale silver (`VFX_Abbess_Peal`); take f2 |
| flood: streams land left of the amber rings, over the shelf and wall | not a fault | each fall is placed on its circle; the streams start 6 m up, so at the iso camera their tops project up-left of the circle. Impacts land in the circles |
| flood: amber safe rings fade before most water lands | not a fault | the circles fall staggered over `spread_time` 1.1 s; the safe rings keep the stock timing |
| bellall: the outer rings run over the void and the wall tops (1.9-2.4 s) | real, NOT fixed | the ring is drawn at the gameplay ring's radius (the hellring passes walls); clamping it would hide where the force is. Listed as weak |
| rise: reads as a tint on her robe, no eruption | partly | the rise got its one fix (teal column with a dark core, teal rings). The column surrounds her as she comes up, so at z8 it reads around her body; no light is cast (alpha-blended). Listed as weak |
| sink: violet rings like the bell | design, not changed | sink is her violet pool closing; flood / sink / rise were scored as reading apart in both rounds. Listed as weak |
| hook: faint, a white star at the bell at 0.9 s | partly | the hook got its one fix (teal sweep, dark underlay, teal lash). The star is the hook's 4-frame candle-wax glint at the sweep's centre (crook height on her aim line, which projects onto her chest at this camera); kept, it is wax, not a ring. The sweep is at the crook's reach on her aim (test: 0.07 m) |
| vespers: near invisible at z8 | partly | the near-white band was removed (rule); the halo is quiet by design (healing prayer). Listed as weak |
| splash: grey mist puffs after the hit | minor, not changed | the mist is the water's spray settling; splash got its one fix |
| baptism subdued | minor | after its fix it reads as a teal swirl round the hero; kept |
| death sheet: purple glow on the wall and a violet crystal by her head | stock | a loot drop (scripts/items/pickup.gd: rarity crystal with its OmniLight3D), not hers; the showcase (hero hidden) has none |
| bell ghost summons flash cream, hero red hit flash, camera cuts | stock | not touched |

## Known weak spots (for the coordinator's z8 check)
- bellall: its outer rings are drawn at the hellring's real radius, so late rings cross the walls and show over the void.
- rise: the teal eruption sits round her body as she comes up; it reads as water on her more than a column bursting up.
- vespers: a quiet violet halo; faint at z8.
- hook: the sweep is faint; the clearest cue is the teal lash on the floor.
- sink uses her violet (like the bell's band); bell and bellall differ mainly in size and number of rings.
- Scores: none reached ship (18/20 bar) in the two allowed rounds; the last fixes are unscored.
- Voice: two old lines (bark, death_abbess_back) still in guardian_female (see Voice).

## Shared files touched (merge notes)
- `tests/run_tests.gd`: group `vfx_abbess` added to the list, `_test_vfx_abbess`, `ABBESS_FX` in the FX env switches.
- `data/mobs.json` (minibosses.abbess.shouts only), `data/voice_cast.json` (voices.abbess), `data/voice_fx.json`
  (voices.abbess), `data/voice_script.json` (her shout lines), `data/guardian_sounds.json` (guardians.abbess),
  `data/guardian_events/abbess.json`, `tools/voice/efforts.json` (guardians.abbess, new kind `chant`),
  `tools/derive_guardian_foley.py` (gd_abbess_* entries), `tools/character_fit/guardian_events.py` (her swish/breath moments).
- `vfx_manifest.json` and `vfx/vfx_manifest.json`: her 13 entries appended.
- New: `scripts/combat/abbess_fx.gd`, `effects/VFX_Abbess_*.efkefc`, `vfx/src/_abbess.py` + `VFX_Abbess_*.py`, her
  `assets/audio` files (`voice_abbess_shout_*`, `vox_abbess_*`, `gd_abbess_*`) and their `.import`, `tools/voice/raw/abbess_*`.
- `first_guardian.gd` is NOT changed (the skyfall fix is in `abbess.gd`).

## Tests and pipeline
- Godot 4.7.2, `--retries 0`, one run (t_full2): guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models,
  guardian_clips, clip_events, guardian_death_props, second_circle_guardians, second_circle_movesets, third_circle_mobs,
  third_circle_guardians, third_circle_movesets and vfx_abbess: **ALL TESTS PASSED, 647 ok, 0 failed, 0 SCRIPT ERROR**.
  (The run before it failed only the old count-based baptism check; it is now by handle identity: t_vfx6 ALL PASSED.)
- Every effect rebuild was followed by a Godot import (0 errors) and an md5 check of every `effects/VFX_Abbess_*.efkefc`
  against `.godot/imported` (13/13 ok, last at the final import before takes f2/s6).
- Takes f1, s5, f2, s6: 0 SCRIPT ERROR, frozen-frame guard on. Floor 12, seed 52 (the refectory), zoom 8, `--clear=1`.
- Audio: every clip limited with a 4x-oversampled limiter and measured after AAC: ba/ baptism -2.5, bell -2.0, bellall -1.9,
  flood -7.0, hook -1.8, sink_rise -1.8, splash -1.6, vespers -1.7 dBTP; phone -1.9; showcase -2.9 dBTP.

## Notes
- No network or API calls from here. The TTS was run by the coordinator.
- Before = take b1z8 (6644946 data via swap_before.sh, `ABBESS_FX=0`), the stock look and her old (silent) voice.
- The death in the takes can drop stock loot (a rarity crystal with its own light) near her; not part of this package.
