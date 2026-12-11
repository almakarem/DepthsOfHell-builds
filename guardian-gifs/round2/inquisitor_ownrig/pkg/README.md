# Inquisitor package (step 0, voice, foley, wiring, VFX) - round2/inquisitor_ownrig/pkg

Branch `tripo-rigs-inquisitor` (on the gate-B rig 4b592ca). Everything below was checked in the game at the game camera
(zoom 8), real game lighting (no dev light), seed 52 floor 12 (the refectory room).

## Files here
- `step0/`: the confess fix (stills and gate numbers, below).
- `ba/inquisitor_<move>_z8.mp4`: before | after per move. Before = take b1 (`INQUISITOR_FX=0`, his clip events moved aside:
  the stock look and sounds); after = take n4 (this package, final bake k3u). Sound is the new take's.
- `inquisitor_phone.mp4`: phone cut, every move before then after, each with its own sound.
- `inquisitor_showcase.mp4` + `inquisitor_showcase_contact.jpg`: the after fight, hero hidden, death in full.
- `sheets/<move>.jpg`: before | after frame strips (z8) of the final take, the ones the self-review saw.
- `voice_vs_gorger_spectrum.png`: his voice against the Gorger's (same cast voice).

Code: `tripo-rigs-inquisitor` 6f3684b (on 4b592ca): bake k3u, voice, foley, InquisitorFx + 9 effects, tests.

## Step 0: the confess thrust
Confess was the one move whose thrust did not read as a thrust. Two bakes, both installed in turn, the last is final:

1. **k3t** (first worker): the in-between (f58-62) is kept FORWARD (the fist halfway from the draw to the thrust, the haft
   already pointing ahead, never out wide past the hat at yaw 45: `cf_mid_fwd`, `cf_m_i (-0.34,-0.28,-0.10)`), and the haft
   raised from 10/9 deg to 19/18 deg at the hit/hold (`cf_d` z 0.25 -> 0.45). In-between head x -1.16..-1.37 (was -1.58..-1.81).
2. **k3u = final** (coordinator's decision): the haft raised to **25 deg at the hit and the hold** (`cf_d` z 0.45 -> 0.595,
   z = 1.275 x tan 25). Measured on the bake (meas.py, haft elevation): f58 -19, f60 2, f62 14 (k3t 12), f65 hit 24, f70 25,
   f88 hold 25, f110 23 (k3t: 19 / 19 / 19 / 17). The f58-62 in-between is unchanged.

| gate (k3u vs k3t) | k3u | k3t |
|---|---|---|
| CAPWARN (bake log) | none | none |
| prop_gate confess: iron->head (head + hat) | 0.541 m @f73 | 0.504 m @f107 |
| prop_gate: any prop through the body | 0 | 0 |
| floor (body or prop under) | 0 frames | 0 frames |
| slide / foot pops (slide.py, fpop.py) | identical | |
| limb gate confess | 167 pairs (= k3r) | 167 |
| strut a-h / i-z | 13 / 0 fails (the death-belt ones, = k3r) | 13 / 0 |
| cmpclips vs k3t | confess 0.006 m bone heads (the iron turns, the arm barely moves); every other clip 0.00000 | |
| cmpclips vs k3r (before the package) | confess 0.373 m; every other clip 0.00000 | |

The 8 cm head/hat room (HAT_BANDS) is checked again by the Godot test group own_clips_only (below).
Events regenerated from k3u: identical to k3t (confess 12 events). Godot import 0 errors; every still 0 SCRIPT ERROR.

In game (`step0/confess_ingame_before_after.jpg`: `--turns` 0, -45, +20, -20; `step0/confess_ingame_side.jpg`: -90 and +90;
each pair = k3r before | k3u after; rows: in-between f60, hit f65, hold f98; guardian_look, floor 7, zoom 8):
- Side views: at +90 (facing right) the thrust reads level and forward at chest height. At -90 (facing left, the iron on
  the far side) and -45 the iron runs up-left on screen, but k3r at 10 deg runs up-left at the same slope: that slope is the
  camera's pitch on an iron held forward and a little away from the camera, not the 25 deg. It still reads as a thrust
  ahead of him, not at the sky, so 25 deg is kept (the 22 deg fallback was not needed).
- At `--turns=0` (facing the camera) the iron still points down-left on screen: forward is toward the camera, so a
  forward thrust always draws downward at this pitch. The 25 deg makes it a little shorter on screen, not level.
- The in-between is forward (no wide swing past the hat at -45).
- `step0/attack_page.jpg` is the first worker's attack page (chains re-shot at y45, ahead=-3, off the altar); its confess
  tile is k3t (19 deg). `cmpclips_k3r_vs_k3u.txt`, `cmpclips_k3t_vs_k3u.txt`: the clip comparisons.

## Voice (TTS by the coordinator; nothing called from here)
- Request: builds `claude/project-thread-mccams` 5c0abd19: 27 shouts (9 moves incl. enrage x 3 different short lines) and 14
  efforts on the cast voice `guardian_male` (the Gorger's voice). Takes c1738da imported (`tools/voice/raw/inquisitor_shout_*`,
  `vox_inquisitor_*`), shouts in `data/mobs.json` (brand, shackle, iron_chains, heat, confess, splash, verdict, pyre, enrage),
  `data/voice_script.json`, efforts in `tools/voice/efforts.json` guardians.inquisitor. His two old lines (bark, death_back)
  were re-run through his new voice_fx.
- **His own voice_fx** (`data/voice_fx.json` inquisitor): pitch 1.04 (formant kept), highpass 170 Hz, -4 dB at 320 Hz (the boom),
  +3 dB at 3.2 kHz (a hard edge), and a stone court: `aecho=0.85:0.5:61|97|149|223:0.16|0.12|0.08|0.05` (four sparse early
  reflections). The Gorger is the same cast voice pitched down to 0.8 with a shifted formant, flanged, low-passed at 4.5 kHz,
  with a slap echo.
- **Gorger vs Inquisitor** (same lines through each voice_fx; `voice_vs_gorger_spectrum.png`):

| measure | Gorger | Inquisitor |
|---|---|---|
| spectral centroid | 915 Hz | 1827 Hz |
| 85% roll-off | 1820 Hz | 3219 Hz |
| energy under 300 Hz | 0.269 | 0.123 |
| energy over 3 kHz | 0.039 | 0.193 |
| tail to -30 dB | 1.12 s | 1.09 s |
| median f0 | 147 Hz | 173 Hz |

  He reads as a thinner, colder, harder-edged old man in a stone room; the Gorger as a dark, muffled, wet bulk.
- Effort picks (look-and-measure check, `vox_qa` sheets: inside the kind's length window, one clean event, no stray tail;
  not auditioned by ear):

| effort | picked | sounding length in game |
|---|---|---|
| grunt_1 | c0 | 0.48 s |
| grunt_2 | c1 | 0.74 s (c0 0.96 s, over the window) |
| grunt_3 | c0 | 0.62 s (c2 has two bursts) |
| grunt_4 | c1 | 0.62 s |
| hurt_1 | c1 | 0.74 s (c0/c2 over 1.1 s) |
| hurt_2 | c2 | 0.58 s |
| hurt_3 | c0 | 0.72 s |
| roar_1 | c2 | 1.14 s |
| roar_2 | c0 | 1.72 s |
| breath_1 | c0 | 0.98 s |
| breath_2 | c0 | 1.02 s (one breath; c1/c2 two bursts) |
| death_1 | c1 | 2.36 s (c0 3.8 s, four bursts) |
| death_2 | c1 | 2.06 s |
| last_breath | c0 | 1.30 s |

## Foley (library only)
Built by `tools/derive_guardian_foley.py` (10 `gd_inquisitor_*` recipes), layered, varispeed-pitched and filtered from files
already in `assets/audio`, levelled to RMS. 24 new wavs, peaks -1.0 to -10.7 dBFS. Wired in `data/guardian_sounds.json`
(kits light + voice).

| sound (files) | where it plays | built from (source x speed) |
|---|---|---|
| `gd_inquisitor_step_1..4` | every step | gd_step_boot x0.92, step_stone x0.8 (low-passed), gd_cloth x1.0 (the robe brushing after) |
| `gd_inquisitor_robe_1..2` | confess/splash/roar whoosh, robe moments | gd_cloth x0.85, gd_coat_swish x0.8 |
| `gd_inquisitor_iron_hiss_1..3` | heat:hit (three pulses) | fire_douse x1.3-1.5, fire_crackle_loop x1.1, aura_smolder x0.9, cast_fire x1.2 |
| `gd_inquisitor_brand_press_1..2` | brand:hit, confess:hit | hit_metal x0.8, impact_fire x0.85, fire_douse x1.15 (sizzle), hit_flesh x0.9 |
| `gd_inquisitor_chain_rattle_1..3` | chain moments, shackle whoosh, the death's shackle drop | chain_rattle x0.85, gear_jingle x0.7, gd_chain_swing x1.0 |
| `gd_inquisitor_chain_whirl_1..2` | chains:whoosh, pyre:whoosh | gd_chain_swing x0.9, swing_whip x0.75-0.8 (two), chain_rattle x1.1 |
| `gd_inquisitor_shackle_clank_1..2` | shackle:hit, chains:hit | hit_metal x0.7, break_metal x1.2, chain_rattle x0.9, hit_stone x0.8 |
| `gd_inquisitor_gavel_1..2` | verdict:hit | ground_slam x0.85, hit_stone x0.6, hit_metal x0.55, break_stone x0.9, impact_earth x0.9 |
| `gd_inquisitor_pyre_1..2` | pyre:hit | fire_breath x0.75-0.8, fire_explode x0.85, travel_fire x0.7, boss_charge x0.8 |
| `gd_inquisitor_holy_hiss_1..2` | splash:hit | impact_water x0.9, fire_douse x1.05-1.15, cast_holy x1.0, cast_water x0.9 |

## Wiring
- `scripts/combat/inquisitor_fx.gd` (new, `InquisitorFx`): draws his moves, called only from `scripts/enemies/inquisitor.gd`
  (`_make_telegraphs`, `_special_strike_own`, `_own_pool`, `_fire_ring`). Effekseer, 3D world space, depth-tested, parented to
  the level. No Light3D, no light flash: nothing lights or tints his body. Every warning goes through `FloorClip`.
  `INQUISITOR_FX=0` (or the Classic look) gives the stock look back.
- Effects (`vfx/src/VFX_Inquisitor_*.py`, helper `_inquisitor.py`; hellfire iron: amber hairline, ember orange, iron red,
  charred black; holy: seared gold seal, pale-blue holy water and steam):
  - `Brand`: the hot iron's sear streak out along the thrust from the iron's head (origin moved to his feet in round 2),
    hellfire licks, embers, a seared mark at its end; `Sigil`: the holy brand under the caught sinner.
  - `Shackle`: sparks scraped along the 3D chain (real links from his left fist to the cuff), a drag mark, the cuff's clank
    (sparks, dust, dented crack). The links are dull iron with a dull red heat (emission 0.62,0.11,0.03 x0.9; they read gold
    in round 2).
  - `Chains`: hellfire cracks where each circle's 3D chains (`Chains.burst`) burst up.
  - `Heat`: the iron's head flares in three pulses, embers swirl off it (at the iron, never on his body).
  - `Confess`: the seal of confession burnt under the sinner.
  - `Splash`: holy water on hot stone: a crown of pale-blue drops, a filled pale-blue water body (added after round 2: the
    pool was too faint), a dark wet pool drying ragged, thick steam, gold glints.
  - `Verdict`: a burning cross split into the stone (continuous arms since round 2).
  - `Pyre`: each ring of the pyre rolls out as 2 m pieces of hellfire laid round the circle, only where the floor reaches
    (no fire past walls). **The first wave is the ability's own 10-11.8 m hellring** (data: inner 10 m, step -2.6, 3 waves):
    that is gameplay size, and the stock look is as big.
- Tests: new group `vfx_inquisitor` in `tests/run_tests.gd` (built and listed; all eight moves have his look; no pure white;
  no cold colours but the holy water; the iron found in his right hand; warnings stop at walls; each move draws, with chain
  links; each starts where it is cast (< 0.1 m; the brand from his feet); no Light3D; the chain reeled back and gone;
  `INQUISITOR_FX=0` old look).

## VFX review (vfx-review rubric, /27; 2 fresh scorers per round, never the author)
Takes: round 1 = n1, round 2 = n2 (both seed 52 floor 12, z8; before = b1). Two scored rounds were allowed and used.
Moves that shipped in round 1 (confess, chains) were frozen and not scored again; brand was frozen after round 2.

| move | r1 A / B | r1 avg | r2 A / B | r2 avg | r2 verdicts |
|---|---|---|---|---|---|
| confess | 23 / 22 | 22.5 | frozen | | ship / ship (r1) |
| chains | 19 / 19 | 19.0 | frozen | | ship / ship (r1) |
| brand | 17 / 17 | 17.0 | 17 / 19 | 18.0 | iterate / ship |
| heat | 16 / 18 | 17.0 | 19 / 18 | 18.5 | ship / ship |
| verdict | 17 / 17 | 17.0 | 18 / 17 | 17.5 | ship / iterate |
| splash | 11 / 13 | 12.0 | 17 / 16 | 16.5 | iterate / iterate |
| shackle | 15 / 14 | 14.5 | 11 / 12 | 11.5 | iterate / iterate |
| pyre | 13 / 14 | 13.5 | 14 / 14 | 14.0 | iterate / iterate |

- Round 1 -> 2 fixes: pyre = 2 m pieces round the circle, skipping walls (was one huge ring); splash lost its caustics
  square, gained a ripple and thicker steam; verdict arms continuous; brand starts from his feet (the warning cone's
  origin; started at the iron's head it ran on past the sinner); heat x2; shackle hot emissive links + cuff glow.
- After round 2 (unscored, the cap): shackle links toned to dull iron red (they read as a flat gold zigzag); splash given a
  filled pale-blue water body (the pool was only faint rings).
- Final check on take n3 (by eye, one targeted fix each allowed): shackle now reads as dull red 3D links from his fist
  to the sinner: frozen. Splash's body still read faint over the checker floor: the water body made near-opaque and paler
  (150,196,228, alpha 240) and kept whole until it dries (cutoff from 0). Pyre: pieces laid up against a wall licked over
  the wall tops (n3 +2.30): each piece now needs clear floor at both ends and 0.8 m past its middle, and a down-ray must
  find no wall standing on its spot (`InquisitorFx._pyre_clear`). Then frozen. Final take: n4.
- Scorers kept asking for a smaller pyre ring. **The pyre's first wave is the ability's own 10-11.8 m hellring**
  (data: inner 10 m, step -2.6, 3 waves): that is gameplay size, and the stock look is as big. Not changed by the look.

## Self-review (guardian_lessons section 13)
One fresh reviewer (subagent, given only the sheets, the showcase contact sheet, the step-0 stills, the videos and a
checklist: reads at z8, nothing on his body, floor effects on the floor and never over walls or the void, no white blobs,
moves differ, death in full, confess forward, nothing broken). Each flag checked against the frames:

| flag | verdict | what was done |
|---|---|---|
| pyre: dark red arcs in the void above the top-left wall while he winds up (showcase ~28.5-29.5 s; also in the BEFORE take) | real, not fixed | these are the pyre's warning rings, not the effect. Waves 2-3's rings are made by the shared `first_guardian.gd` hellring code (`Telegraph.create`) without FloorClip, and the stock look shows the same arcs. Listed below |
| brand +0.85/+0.97: no sear from the iron; thin pale streaks falling in front of his robe | minor, not changed | the streaks are the brand's forward sparks (it starts at his feet, see round 2) seen end-on; they are in front of him, not on him. The fire streak runs from his feet to the target and the gold seal reads. Brand was frozen after round 2 (17 / 19 ship) |
| pyre +2.30: fire on the floor of the next room past a pillar | minor, known | after the final fix (no more flames along the wall tops) a few pieces still reach floor beyond that block; listed below |
| splash: pool only faint pale rings at +1.00/+1.12 | minor | the final fix made the body near-opaque; in n4 it reads as a pale-blue pool from about +1.15 (showcase splash +1.15/+1.35). Frozen |
| death strip: the fall is behind a wall | not a fault | the strip's camera follows the hero; the showcase frames the whole fall (lands +1.90, held 1.5 s) |
| confess at --turns=-90: iron up-left past the brim, shaft steeper than the floor | known, as decided | the up-left slope is the same at k3r's 10 deg (camera pitch on an iron held forward and a little away); 25 deg was the coordinator's call. +90 reads level |
| heat flare left of him by the wall | not a fault | it is at the iron's head (test: each effect starts where it is cast, < 0.1 m) |

Passes per the reviewer: shackle 3D chain fist-to-target, chains, heat, confess, verdict, pyre ring all read; nothing glows
on him; no white blobs in the after row; all eight moves differ and none looks stock; the death plays in full and holds ~2 s.

## Known weak spots
- **Pyre warnings in the void**: the hellring's wave 2-3 warning rings come from the shared `first_guardian.gd` code
  (`Telegraph.create`, no FloorClip) and draw as dark red arcs past the walls in this room (the stock look does the same).
  Fix needs a FloorClip on those two `Telegraph.create` calls in a shared file; not done here.
- **Pyre pieces** (14 / 14 in round 2): a few 2 m pieces still land on floor seen beyond a wall block (n4 +2.30). The
  first wave is the ability's own 10-11.8 m hellring (gameplay size; the stock look is as big).
- **Shackle** (11.5 in round 2, before its unscored recolour): now dull red 3D links; still no reel-back animation of the
  chain shortening from the far end, and few scrape sparks (round-2 scorers).
- **Splash** (16.5): the pool reads from about +1.15 s; before that only drops and rings.
- **Brand** (18.0): no sear running from the iron's head itself (it runs from his feet along the warning cone).
- **Confess at yaw 0** still draws down-left on screen (forward = toward the camera), and at -90 a little raised.

## Tests
Godot 4.7.2, `--retries 0`, one run on the final build (bake k3u, final effects; job r5_tests): guardian_tripo, joint_lock,
held_stow, own_clips_only (incl. the 8 cm HAT_BANDS head room), skinning, mob_models, guardian_clips, clip_events,
guardian_death_props, spring_jumps, third_circle_floors, third_circle_mobs, third_circle_guardians, third_circle_rain,
third_circle_movesets, third_circle_way and vfx_inquisitor: **ALL TESTS PASSED, 623 checks ok, 0 failed, 0 SCRIPT ERROR.**
vfx_inquisitor was also re-run alone after each import (r4, r5: 12 ok, passed), including the updated check that the brand
starts from his feet. inquisitor_fx.gd parse check: 0 Parse Error. Every import (s0b x2, r4, r5): 0 errors. Effect md5:
effects/ = vfx/effects = Godot's imported source_md5 for all 9 (r4 and r5). Takes n3, sc3, n4, sc4 and every still: 0
SCRIPT ERROR.

**Audio peaks** (4x-oversampled limiter, measured after AAC, ceiling -1.5 dBTP; the Bell Ringer's lim.py copied unchanged):
`ba/` brand -1.6, shackle -1.6, chains -1.6, heat -2.8, confess -1.8, splash -1.9, verdict -2.1, pyre -2.8 dBTP;
`inquisitor_phone.mp4` -2.0 dBTP; `inquisitor_showcase.mp4` -1.6 dBTP.

**Showcase** (take sc4, `--after=3.4`, `--clear=1` regroups, hero hidden): death frames from the shared
`handoff/tools/contact_sheet.py` death_pick: mid-fall +1.50, lands +1.90 (the clip's body floor event at 1.85), on the
ground +2.50; the take ends at +3.42, so the cut holds 1.5 s on the body. No washes cut.

## Shared files touched
Only additive or Inquisitor-keyed entries, plus his own files:
- `data/guardian_sounds.json` (inquisitor kits and moments), `data/mobs.json` (inquisitor shouts), `data/voice_fx.json`
  (inquisitor), `data/voice_script.json` (his lines), `tools/voice/efforts.json` (guardians.inquisitor),
  `tools/derive_guardian_foley.py` (gd_inquisitor_* recipes), `tests/run_tests.gd` (new group vfx_inquisitor),
  `vfx_manifest.json` + `vfx/vfx_manifest.json` (VFX_Inquisitor_* entries), `tools/character_fit/gmoves_c1.py` (inquisitor
  confess only: cf_d, cf_mid_fwd / cf_m_i / cf_m_d).
- His files: `scripts/enemies/inquisitor.gd`, `scripts/combat/inquisitor_fx.gd` (new), `assets/characters/guardians/inquisitor/
  inquisitor_clips.glb`, `assets/audio/` (gd_inquisitor_*, vox_inquisitor_*, voice_inquisitor_shout_*, his bark and death_back
  re-run through his voice_fx), `tools/voice/raw/` (his takes), `vfx/src/VFX_Inquisitor_*.py` + `_inquisitor.py`,
  `vfx/recipes`, `vfx/exports`, `vfx/effects`, `effects/VFX_Inquisitor_*.efkefc` (+ .import, new).
- Not touched: hero_springs.gd, dropped_props.gd, first_guardian.gd, floor_clip.gd. Rewritten shared .import and texture
  files were restored, not committed.
