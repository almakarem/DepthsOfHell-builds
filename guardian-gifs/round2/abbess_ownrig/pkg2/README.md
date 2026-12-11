# Drowned Abbess fix round (coordinator's z8 review): round2/abbess_ownrig/pkg2

Branch `tripo-rigs-abbess` 31aa5b1 (on the package b92a9af; her clips are not changed). All checks were made in the game at
the game camera: zoom 8, floor 12, seed 52 (the refectory, a closed room), with real game lighting. The previous package
is in `../pkg/`.

## Files here
- `ba/abbess_<move>_z8.mp4`: before | after for each move. Before is take b1z8 (the stock look, `ABBESS_FX=0`); after is
  the final take f6 (Tune 1; was f5). Sound is the new take's.
- `abbess_phone.mp4`: the phone cut, every move before and then after, each with its own sound.
- `abbess_showcase.mp4` and `abbess_showcase_sheet.jpg`: the after fight with the hero hidden (take s10, `--clear=1`) and
  the death in full, held on the body (the floor event is at death +1.80 s and the take ends at +3.82 s). The death tiles come from `handoff/tools/contact_sheet.py` `death_pick`.
- `sheets/<move>.jpg`: strips at fixed offsets from each move's start (top row b1z8 before, bottom row f6 after), plus
  `sheets/death.jpg`.

## Tune 1 (after the coordinator's z8 check of 31aa5b1)

Game c8f4663. The `ba/` clips, sheets, phone cut and showcase are all re-cut from the new takes: f6 for the after side
(before is still b1z8) and s10 for the showcase. The sections below this one describe the fix round; where they differ,
this section is current.

1. **Rise (blocked): fixed.**
   - She now comes up in an eruption that reads by shape (`AbbessFx.Eruption`, a real 3D mesh, depth-tested, unshaded,
     no light).
   - Three open shells of murky teal-black water burst up round her: 0.5, 0.8 and 1.1 m across, rising to 1.5, 1.2 and
     0.8 m, with ragged crowns and teal sheen streaks. They rise in 0.16 s, hold, then fall back.
   - 56 drops are thrown up off the crown and fall back under gravity, each a streak stretched along its flight.
   - A dark wet patch is left on the floor (`WaterDisc`, 3.5 s), and the habit drips are kept.
   - Her model now comes up from 1.4 m below the floor over 0.28 s, so she rises out of the water instead of appearing.
     The floor hides the part still below it.
   - **The faint red ring was hers:** her rise warning in `abbess.gd _update_burrow` used the stock red. It is now dark
     water blue (`FLOOD_WARN`), as in the flood fix.
2. **Sink: fixed.**
   - `AbbessFx.Whirlpool` is a dark water disc (about 1.7 m radius, kept on the floor) with teal spiral arms turning
     inward over black and a black throat at the middle.
   - A raised teal lip, 0.16 m at the crest, ripples round it. The whirlpool opens in 0.25 s and closes in over its
     last 0.45 s.
   - She now visibly goes down through it: her model sinks 2.4 m over 0.6 s and the floor hides her below it. Her clip
     is unchanged; only the model's height is tweened.
   - The Effekseer spiral, motes and bubbles stay on top.
3. **Hook ribbon: fixed.**
   - The CrookTrail is now 3 thin strands along the head and the upper shaft. Each strand tapers to about 15% of its
     width at the tail and fades along its length.
   - The strands always face the camera, and the sampled arc is smoothed (Catmull-Rom, 4 steps per frame), so they
     follow the crozier's swing in a soft curve. Nothing reads as a flat bent strip now.
4. **Vespers (optional): done.** The wide cloud is cut: the haze is half the count, smaller and lower alpha. The motes
   are gathered round her and the bell (80 motes in place of 56, a little larger), and the hand motes are a little
   larger.
5. **voice_death_wake_abbess: no request.** In `data/voice_script.json`, `death_wake_abbess` has `"voice": "king"`.
   It is the narrator's after-death line about her ("The Abbess rang and every sister came running..."), like every
   other `death_wake_*` line, not a line in her old voice. Re-recording it in Lily would put her voice in the King's
   mouth, so it is left as it is.

Tests (Tune 1): her 14 groups plus `vfx_abbess` (`--retries 0`) on c8f4663: **ALL TESTS PASSED**, 653 checks, 0 SCRIPT ERROR. The 2 new checks: she rises in a crown of dark water and leaves a wet patch; she sinks through a whirlpool at her feet.

## The 8 items: before and after

1. **Hook.** Before: the only read was a thin teal streak at the hero.
   After:
   - The crozier's head trails drowned-teal water through the windup and the throw (`AbbessFx.CrookTrail`). It is a real
     3D ribbon, depth-tested and unshaded (no light), running from the crook 0.75 m down the shaft and sampled at the head
     every frame. It fades 0.2 s behind the head and ends 0.2 s after the strike, so it does not hang in the air after
     the crozier comes back.
   - The pull is a teal streak on the floor along her aim (`AbbessFx.PullStreak`). Its far end starts at the line's end
     and is drawn back to her feet over 0.5 s (0.95 m wide, teal over dark). Water streaks also race back along the line (Hook recipe, `Pull water`).
   - The outward lash is kept.
2. **Vespers.** Before: nearly invisible, a faint violet halo that read as a red ring on this floor.
   After:
   - The halo is gone. A low haze of drowned teal-green water rises round her, over a dark disc and a teal band, with
     drowned-green motes drifting up.
   - Her handbell and her crozier hand each carry their own motes, haze and drips (new `VFX_Abbess_Vespers_Hand`, kept on
     the bell and on the hand through the hold, freed with the floor's).
   - Nothing is white.
3. **Baptism.** Before: only a faint pale ring (the pool decal and the geyser columns hardly showed).
   After: a font of murky grey-blue water, a solid disc (new `disc()` helper) with a deeper middle and a thick dark teal
   rim. Dark-cored teal water spikes are thrown up, and teal drops and bubbles rise out of the pool while you are held.
   The pale ripple and the wax glint are removed.
4. **Splash.**
   - Before: pale-white crystal spikes. After: murky teal water spikes, each layer paired with dark cores
     (`Crown` + `Crown cores`).
   - Before: pale-white outline rings. After: her own teal rings, thick and low alpha over a dark rim (`water_ring()`).
   - The lingering pool's warning mark was the pale `#8fb8d8`. It is now her teal `#2e7484` (data/mobs.json
     minibosses.abbess abilities.abbess_splash.color, her data only).
   - Drops and mist across all her effects are now murky teal-grey instead of pale silver (`water_ramp`, `droplets`,
     `mist`).
5. **Flood.**
   - Safe spots: before, cream outline rings (`Effects.ring`, a UI reticle). After, filled teal discs at low alpha with a
     darker rim (`AbbessFx.WaterDisc`, no wider than the floor there).
   - **The big red disc under her at +1.8-2.2 s was hers.** It was her flood's danger warnings: `abbess.gd _flood_tele`
     draws each circle as a stock `Telegraph` with the stock saturated red `Color(1.0, 0.12, 0.05)`, and several land
     round her. They are now dark water blue (`AbbessFx.FLOOD_WARN`, 0.12/0.42/0.6). The Telegraph shader, its patterns
     and the player's telegraph-colour setting still apply.
   - The rain streaks are unchanged.
6. **Bellall.** Before: the violet bands (an Effekseer ring, which cannot be cut) crossed the walls into the void.
   After:
   - Her rings are `AbbessFx.ClipBand`, a floor annulus cut at the walls. There are 96 rays from the centre at
     FloorClip's height against the walls' layer.
   - Each ray is also held to the nearest wall of its +-5 neighbours, so a ray through a doorway behind her does not
     paint the passage beyond.
   - This is her code only: `abbess.gd _fire_ring` calls `AbbessFx.ring`. The shared `first_guardian.gd` hellring is
     untouched, and `VFX_Abbess_Toll_Ring` is removed.
   - The convent bell's toll ring uses the same cut band.
7. **Sink and rise.** Before: the sink used the bell's violet closing rings, and the rise read as plain water.
   After:
   - **Sink:** a whirlpool. Teal and soft black spiral arms turn inward over a black pool, a dark funnel draws down, and
     teal motes and bubbles are pulled under. There is no violet. The wake under the floor is teal too.
   - **Rise:** a burst of dark water thrown out round her (dark and teal spikes, dark spray, a black pool, thick teal
     rings). There is no column round her body (a column tinted her habit, which read as a glow).
   - **Drips:** water runs off her habit as she comes up (new `VFX_Abbess_Drips`, kept on her body).
   - The sink and the rise share the teal and black, so they read as one move and not as the bell's violet.
8. **Convent bell.** The ring at bell +1.30 s was the Peal. It was already kept on the bell every frame (it follows the
   handbell's mesh centre as she swings it up and behind her), but at 1.3 m and 1.9 m it hung in the air like a reticle.
   It is now 0.55 m and 0.85 m, tight round the bell. The toll band on the floor is cut at the walls (item 6).

Rules: every effect starts at the casting part or on the floor where her water lands. Everything is depth-tested. Warnings
and rings are cut at the walls. No Light3D and no light flash. The near-white glints and flashes are now dim wax or teal,
and the tests check that there is no pure white.

## Voice: her 2 older lines re-recorded in Lily

- Request: builds `claude/project-thread-mccams` dba233a (`audio_req/abbess_voice3/abbess_voice3.json`). Voice Lily
  `pFZP5JQG7iQjIQuC4Bku`, eleven_v3, 3 takes each, short tags. Full text is from data/voice_script.json.
  - `abbess_bark`: "[cold, devout] Kneel, child. The water is only cold at first."
  - `death_abbess_back`: "[cold, admonishing] You left your cell without leave, child. The bell calls you back."
- The coordinator ran the TTS (takes abce268, `audio_req/abbess_voice3_out/`). Nothing on this PC called an API.
- Picked by measurement (`vox_import3.py`): no clipping, no gap over 0.6 s (a read-aloud tag shows as a long gap), then
  loudest. Trimmed to speech (-42 dB gate, 30 ms lead, 120 ms tail), then her voice_fx and loudnorm -19 LUFS / -2 dBTP.

| line | takes (speech s, longest gap s, rms dB) | picked | in game |
|---|---|---|---|
| voice_abbess_bark | t0 0.06-4.00, gap 0.48, -17.3; t1 0.08-4.22, gap 0.74, -17.8; t2 0.08-4.62, gap 0.78, -20.5 | t0 | 4.55 s, peak 0.71 |
| voice_death_abbess_back | t0 0.04-4.32, gap 0.50, -15.1; t1 0.16-4.88, gap 0.50, -17.0; t2 0.12-5.44, gap 0.64, -15.2 | t0 | 4.93 s, peak 0.71 |

- The files keep their names (`assets/audio/voice_abbess_bark.mp3`, `voice_death_abbess_back.mp3`), so data/voice_lines.json
  needs no change. The raw takes replace `tools/voice/raw/abbess_bark.mp3` and `death_abbess_back.mp3`.
- `voice_death_wake_abbess` was not in the request and is still the older voice.

## Self-review (section 13): one independent reviewer, given only the sheets and the checklist

A fresh agent that had not seen the code reviewed take g3 (the first full after-take) against the 8 items and the rules.
It passed baptism, splash and the convent bell. It marked vespers borderline, hook, flood and sink/rise weak, and
bellall a FAIL. I checked each flag in the frames myself, fixed the real ones and recorded again (f5, s9):

| flag | verified | fix |
|---|---|---|
| Bellall: violet band over the far wall top and in the passage beyond (+1.4 to +2.0 s) | real: rays went out through a doorway gap behind her | each ray held to the nearest wall of its +-5 neighbours; in f5 the bands stay on her floor |
| Hook: the ribbon hangs in the air after the crozier returns, with a hard kink | real | trail ends 0.2 s after the strike and fades in 0.2 s |
| Hook: the pull does not visibly link the hero to her | real (only Effekseer sparks) | new `PullStreak`: a wide teal floor streak from the line's end drawn back to her feet |
| Flood: safe-disc fill near invisible; danger discs still maroon-red | real | safe fill alpha 0.38 to 0.55; `FLOOD_WARN` now dark water blue |
| Rise: no visible burst; her habit tinted teal | real (the column washed her body) | column removed; spikes thrown out round her; larger drips |
| Sink: hard-edged black wedges | real | black arms at lower alpha and narrower |
| White star sparkles at the crozier and bell; pale grey mist | real (the wax `glints`, the `flash` glints, the grey `mist`) | glints dim teal-violet; flashes dim wax (150,132,92,150); mist teal-grey |
| Vespers haze not clearly from her hands; tints her | partly | hand haze lighter and smaller; the hand motes stay. Still the weakest read |
| Death looks the same before and after | true, out of scope | stock death effect; listed below |
| The Penitent Sisters render as pale cream ghosts | true, not her effect | the mob's own model; listed below |

## Tests

Her 14 groups plus `vfx_abbess` in one run (`--retries 0`), on 31aa5b1: **ALL TESTS PASSED**, 651 checks, 0 SCRIPT ERROR.
The groups: guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, guardian_clips, clip_events,
guardian_death_props, second_circle_guardians, second_circle_movesets, third_circle_mobs, third_circle_guardians,
third_circle_movesets, vfx_abbess. `vfx_abbess` checks the wall-cut rings stop at the walls, the hand motes, the drips
and that the crook trail follows the crozier head. After the import the 14 effect md5s matched.

## Peaks

True peak, measured after encoding (copied `lim.py`, 4x oversampled), every clip under -1.5 dBTP:

| clip | dBTP |
|---|---|
| ba/abbess_baptism_z8.mp4 | -1.80 |
| ba/abbess_bell_z8.mp4 | -1.80 |
| ba/abbess_bellall_z8.mp4 | -1.60 |
| ba/abbess_flood_z8.mp4 | -1.70 |
| ba/abbess_hook_z8.mp4 | -1.90 |
| ba/abbess_sink_rise_z8.mp4 | -1.90 |
| ba/abbess_splash_z8.mp4 | -1.90 |
| ba/abbess_vespers_z8.mp4 | -12.90 |
| abbess_phone.mp4 | -1.60 |
| abbess_showcase.mp4 | -1.70 |

## Known weak spots
- Vespers is still the softest read: drowned-green motes round her and the bell, no strong shape.
- The rise drops are small square-ish streaks up close (they read as spray at z8).
- The flood's danger discs are dark blue over a dark red floor, so they read less strongly than the stock red did. The
  telegraph-colour setting still overrides them.
- Her death is the stock death effect (gold sparks and red gib cubes), unchanged in this round.
- The summoned Penitent Sisters render as pale cream ghosts (the mob's own model and material, not her effect).
- The bellall and convent-bell rings share one violet band (by design: one bell, two sizes).
