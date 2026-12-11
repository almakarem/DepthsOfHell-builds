# Bell Ringer package (voice, foley, wiring, VFX) - round2/bellringer_ownrig/pkg

Branch `tripo-rigs-bellringer` (on the gate-B rig 07fbb1e, bake k20). Everything below was checked in the game at the
game camera (zoom 8, floor 7, seed 11), real game lighting (no dev light).

## Files here
- `ba/bellringer_<move>_z8.mp4`: before | after per move (before = 07fbb1e data and `BELLRINGER_FX=0`, the stock look and
  sounds; after = this package). Sound is the new take's.
- `bellringer_phone.mp4`: phone cut, every move before then after, each with its own sound.
- `bellringer_showcase.mp4` + `bellringer_showcase_sheet.jpg`: the after fight with the hero hidden (real lighting).
- `sheets/after_<move>.jpg`, `sheets/before_<move>.jpg`: the frame strips the reviewers saw (final build).

Code: `tripo-rigs-bellringer` 279b660; fix round a5c3de3 (API guard) + 9a59db4 (VFX) + b170a8b (follow-up).

## Voice (TTS by the coordinator; nothing called from here)

- Request: builds `claude/project-thread-mccams` 68f5015 (merged as b0d993c), `audio_req/bell_ringer_voice/bell_ringer_voice.json`:
  30 shouts (10 moves x 3 different short lines, one take each) and 14 efforts, voice `guardian_spirit` (data/voice_cast.json),
  tags kept short (`[hoarse, wild]`, `[hoarse, pained]`...).
- Takes: 9d29543 `audio_req/bell_ringer_voice_out/` (30 shouts, 42 effort candidates).
- Import: shouts -> `tools/voice/raw/bell_ringer_shout_*.mp3` -> `tools/voice/process_voices.py` (his voice_fx: rubberband pitch 1.08,
  formant preserved, the belfry echo `aecho=0.8:0.8:250|500|750:0.35|0.25|0.18`, loudnorm -19) -> `assets/audio/voice_bell_ringer_shout_*.mp3`.
  `data/mobs.json` minibosses.bell_ringer.shouts (bell_swing, toll, bell_slam, bell_ringer_lash, bell_ringer_climb, bell_ringer_trap,
  bell_ringer_knell, bell_ringer_spin, summon_bones, enrage), `data/voice_script.json` (32/32 of his lines recorded).
- Efforts: the chosen candidate per take -> `tools/voice/gen_efforts.py --only=bell_ringer --candidates=1` (no request: every
  candidate was already on disk) -> `assets/audio/vox_bell_ringer_*.wav` (14), `tools/voice/efforts.json` guardians.bell_ringer.
- QA (W/scripts/vqa.py, vseg.py): every shout's sounding length and segments match its line's sentences (one segment per
  sentence, e.g. "Down!" 1.0 s, "Toll! Toll for the drowned!" two segments), none runs long the way a read-aloud tag does
  (the Lucia failure added ~1-2 s of speech before the line). Not auditioned by ear here: the check is by length,
  segments and level.

| effort | picked | why (sounding length vs the kind's window, gaps, level) |
|---|---|---|
| grunt_1 "Hrrnh!" | c1 | 0.72 s inside 0.15-0.8, louder than c2 |
| grunt_2 "Hraagh!" | c0 | all run 1.28-1.44 s; shortest and loudest |
| grunt_3 "Hah!" | c0 | 0.40 s, the only one inside |
| grunt_4 "Hnngh!" | c1 | shortest (1.06 s) and loudest |
| hurt_1 "Aagh!" | c1 | 0.80 s, the only one inside |
| hurt_2 "Nngh!" | c2 | 0.74 s inside, loudest |
| hurt_3 "Ughh!" | c1 | 0.92 s (none inside), louder than c0 |
| roar_1 | c0 | 1.72 s, no gap, loudest |
| roar_2 | c2 | all inside, loudest |
| breath_1 | c0 | 1.36 s, the only one with no inner gap inside 0.4-1.6 |
| breath_2 "Hhuuhh... hhuuhh..." | c0 | two breaths in all three; shortest (2.46 s), cut to 2.1 s |
| death_1 "Aaarrghh... the bell..." | c2 | the only one with no inner gap (2.52 s) |
| death_2 | c1 | all inside, loudest |
| last_breath | c2 | all inside, loudest |

## Foley (library only)

Built by `tools/derive_guardian_foley.py` (his `gd_bell_ringer_*` entries), layered, varispeed-pitched and filtered from
files already in `assets/audio`; levelled to RMS with peaks under -1 dBFS. 25 new wavs (peaks -1.0 to -13.9 dB).

| sound (files) | where it plays | built from (source x speed) |
|---|---|---|
| `gd_bell_ringer_step_1..4` | every step (walk, run, attacks), heavy bare feet | gd_step_bare_1..4 x0.78, boss_stomp x1.4-1.55 (low-passed weight), step_dirt x0.7 (grit) |
| `gd_bell_ringer_whoosh_1..3` | the bell's whoosh in every swing | gd_whoosh_heavy_1..3 x0.86, gd_rope_creak_1..3 x1.1, vault_toll x0.5 (low hum) |
| `gd_bell_ringer_rag_1..3` | cloth (his rags, rope tails) | gd_cloak_swish_1/2 x0.8-0.9, gd_cloth_1..3 x0.85, swing_whip_1..3 x0.6 |
| `gd_bell_ringer_rope_1..3` | chain (the rope taking the bell), the climb's pulls | gd_rope_creak_1..3 x0.9-1.0, chain_rattle_1..3 x0.55 |
| `gd_bell_ringer_clang_1..3` | swing:hit, lash:hit | hit_metal_1..3 x0.72 and x0.5, vault_toll x0.86-0.96, break_metal_1..3 x0.6 |
| `gd_bell_ringer_toll_1..2` | toll:hit, knell:hit (x0.9) | vault_toll x0.78/0.79 (two detuned, beating) and x0.39 (sub), hit_metal x0.6 |
| `gd_bell_ringer_slam_1..2` | slam:hit, drop:hit, trap:hit (x1.1) | ground_slam x0.9-0.95, vault_toll x0.7-0.74, hit_metal x0.62, break_stone x0.8 and x1.2, impact_earth x0.85 |
| `gd_bell_ringer_chime_1..3` | choir:hit, choir:cast (x0.8), trap:cast | vault_toll x1.6-1.84 and x2.4-2.6 (upper partials), gem_level_up x0.7-0.8 |
| `gd_bell_ringer_bell_drop_1..2` | death drop/bell, bounce/bell (x1.2) | gd_drop_heavy_1/2 x0.85, vault_toll x0.62, hit_metal_2/3 x0.55 |

Voice: the heavy kit plus "voice" (`vox_bell_ringer_*`): grunt (swing, slam, lash, drop), hit:grunt (hurt), roar, breath (idle),
death:grunt, death:breath (a new breath moment at death 2.03 s, guardian_events.py SPEC). His shouts at each move (Enemy._shout).

## Wiring

- `scripts/combat/bell_ringer_fx.gd` (new, `BellRingerFx`): finds the bell held in `handslot.r` and plays every effect at
  the bell's world point (merged AABB of the bell's meshes) or where the bell meets the floor. Effects are Effekseer, 3D
  world space, depth-tested (`z_test` on every layer), parented to the level (not to him). No Light3D, no light flash:
  nothing lights his body (test checks it). `BELLRINGER_FX=0` gives the old look back (test checks it).
- `scripts/enemies/bell_ringer.gd`: `_own_swing` (swing, lash: rings thrown off the bell along the blow; lash a long narrow
  chain, swing a short wide burst), `_own_hit` (a bronze chime at the hero instead of the stock orange-white hit burst),
  `_own_fx` (spin: a chime held at the bell plus a short throw of rings; land: the slam at the bell, bigger on the drop
  from the rope), `_own_scorch` (off: no fire scorch), `_strike` (toll/knell: the peal at the bell; choir: three chimes;
  trap: a small slam where the bell lands), each toll/knell ring resolves as his band of force (`VFX_BellRinger_Toll_Ring`
  scaled to the ring's radius) with the stock shockwave as fallback, `_grave_burst` keeps `Chains.burst` (real 3D chain
  links) and adds a ring of force round the trap. Every warning goes through `FloorClip` (stops at walls).
- Effects (`vfx/src/VFX_BellRinger_*.py`, helper `_bellringer.py`; tarnished bronze, brass, verdigris, crypt dust, no fire red):
  - `Peal`: the bell's peal at the bell: staggered camera-facing rings (brass edge torn by noise, thin white-hot inner
    edge, a faint dark-bronze body), glint, chime sparkles, shaken dust and grit.
  - `Toll_Ring`: one ring of the toll on the floor: dark band, brass force band breaking up as it passes, leading edge,
    distortion, kicked dust, grit, glints.
  - `Slam`: dent, cracks, rim glint, boom rings, rocks, stone chips, dust burst, plume and rolling dust.
  - `Wave`: rings travelling out along the blow (+Z), each with a dark body, torn brass band, white-hot core; path dust and glints.
  - `Chime`: small rings and rising glints (hero hit, choir, spin).
- Tests: new group `vfx_bellringer` in `tests/run_tests.gd` (11 checks: built and listed, no fire red, bell found in hand,
  his own look on, FloorClip on all his warnings, each path draws, starts at the bell (0.00 m), ring band at its radius,
  every toll ring passes as his band, no Light3D, `BELLRINGER_FX=0` old look).

## VFX review (vfx-review rubric, /27; 2 fresh scorers per round, never the author)

| move | r1 (A/B) | r1 avg | r2 (C/D) | r2 avg | r2 verdicts |
|---|---|---|---|---|---|
| bell_swing | 15/14 | 14.5 | 18/15 | 16.5 | iterate/iterate |
| bell_ringer_lash | 14/13 | 13.5 | 16/18 | 17.0 | iterate/iterate |
| toll | 15/14 | 14.5 | 16/16 | 16.0 | iterate/iterate |
| bell_ringer_knell | 11/13 | 12.0 | 17/15 | 16.0 | iterate/iterate |
| bell_slam | 20/18 | 19.0 | 25/25 | 25.0 | ship/ship |
| bell_ringer_trap | 15/14 | 14.5 | 18/18 | 18.0 | iterate/ship |
| bell_ringer_climb | 17/16 | 16.5 | 20/20 | 20.0 | ship/ship |
| bell_ringer_spin | 10/10 | 10.0 | 11/11 | 11.0 | iterate/iterate |
| summon_bones | 13/14 | 13.5 | 16/16 | 16.0 | iterate/iterate |

- Round 1 = take a2z8 (first build plus: dimmer toll band, no standing ring on the slam, own hero hit). Common faults
  named by both scorers: rings thin gold wires with no body, no dust, empty tails; spin rings away from the bell; trap slam
  off the bell.
- Round 2 = take a3z8 after one fix round: rings layered (dark-bronze body, brass band torn by scrolling noise, white-hot
  inner edge), more dust and glints, toll band brighter, rocks and a dust burst on the slam, lash a long chain vs swing a
  short burst, choir three chimes, trap slam read where the bell lands (0.15 s later), no peal in the air on the rope drop.
- After round 2 (unscored, per the round cap; checked by eye on the strips): toll band less orange (brass to umber),
  longer dust and glint tails on the waves, spin a chime held at the bell plus a short throw (a4z8); then the
  self-review fix below (a5z8 = the final take, all deliverables cut from it).

## Self-review (guardian_lessons section 13)

One fresh reviewer, given only the before/after strips of a4z8 and a checklist (starts at the bell, never makes him glow,
reads at z8, bronze not fire, floor effects on the floor, chains real 3D, nothing broken, body and bell still read).
It could not save a file (harness); its report is pasted into my notes. Flags and what I did:
- knell 1.10/1.30 s: the peal's dark ring body read as a dark disc over his torso. REAL: the ring body is thinner and
  fainter (alpha 200->120, width .36->.2) and the knell/toll peal smaller (1.25/1.1 -> 1.0/0.95). Checked in a5z8: gone.
- spin 1.30/1.80/3.20 s: rings away from the bell. REAL, partly fixed (throw cut 2.0 -> 0.9 -> 0.5 m, chime at the bell);
  at 0.90 and 2.40 s they sit on the bell, at 1.30 and 3.20 s they still show off the bell. Listed as weak below.
- summon_bones 1.05 s: chimes centred on his hips. Checked: the bell is held low at his hip at that moment and the chime is
  at the bell; not changed.
- death: no change from before. Correct and by design: this package adds no death effect (the death sounds changed:
  death grunt, the new death breath, the bell drop).
- Minor, not changed: a dark arc on the lash at 0.85 s, climb ring touching a wall cap at 2.70 s (floor ring, depth-tested),
  slight purple tint in the slam disc (the floor through the blend), outer rings near white.
- Chains (trap) confirmed real shaded 3D links. No stock orange-white hit burst left. Nothing glows on him.

## Known weak (for the coordinator's z8 check)
- bell_ringer_spin (scores 10 / 11): rings at the bell on some turns only; at others they show off the bell.
- toll / knell (16 / 16): the passes after the first ring read faint under the game's red ring warnings; knell does not read
  much bigger than toll.
- summon_bones (16): one chime burst, short tail.

## Accepted minors (from the gate, not touched)
Swing windup by the hood outline; loose drop/idle and swing/slam pairs.

## Tests
Godot 4.7.2, `--retries 0`: guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, guardian_clips,
clip_events, guardian_death_props, third_circle_guardians, third_circle_movesets, third_circle_mobs and vfx_bellringer:
ALL TESTS PASSED (567 ok, 0 failed), 0 SCRIPT ERROR. Every take log (old_z8, a1..a5z8, show) and every import: 0 SCRIPT ERROR.

## Notes
- No API calls were meant to run from here. One slip: a first `gen_efforts.py` run started before the chosen candidates
  were copied in tried an ElevenLabs request; it was refused (401, no key sent, no audio made, 0 characters). The rerun
  with all candidates on disk recorded 0 characters.
- Voice picks were checked by length, segments and level, not by ear.
- The showcase cut drops four short whole-frame pale washes of the stock room lighting (5.8, 18.1, 28.2, 38.5 s, ~0.5 s each).

## Fix round (coordinator z8 check, 2026-12-11)

Re-cut in this round: `ba/` for swing, lash, spin, knell, toll and choir (after = take f4z8), `bellringer_phone.mp4`,
`bellringer_showcase.mp4` + `bellringer_showcase_sheet.jpg` (take show3), and `sheets/after_<move>.jpg` for those six
moves. Everything else in this folder (slam, trap, climb clips and sheets, the death sheets, voice and foley) is unchanged.
Before/after for every check: take old_z8 (07fbb1e, `BELLRINGER_FX=0`) vs a5z8 (the failed package) vs f4z8 (this round).

0. **API guard.** `tools/voice/gen_efforts.py` now refuses every network request unless `--allow-api` is passed (default off).
   Without the flag it replaces `gen_voices.request`, `urllib.request.urlopen`, `socket.create_connection` and
   `socket.socket.connect`/`connect_ex` with a hard stop, and a missing candidate stops the run ("refused (pass --allow-api
   to record). Nothing was sent."). Checked: the dry run works; a run into an empty folder stops with rc=1; urlopen, request
   and create_connection were all refused.
1. **White ring outlines.** The air rings (Peal, Wave, Chime) are now 2 concentric copies (was 4-5). Each is an alpha-blended
   brass band (214,156,66) with torn noise edges, a dim bronze glow under it, and a brass hairline (250,200,112) at low alpha.
   Nothing is white: Add over the pale floor read white, so the bands are Blend. The Peal/Chime dark backing is gone; over the
   red warnings it made the bell read as a black ball with a pink rim.
2. **Black hoops.** No dark body on any air ring. The floor rings (toll, knell) keep their dark umber body.
3. **The moves now differ.**
   - **Swing** (`VFX_BellRinger_Shards`): one thick soft brass fan (125-235 deg, 1.35 m wide) on the line of the blow, 16
     brass wedge shards thrown along it, a strike glint and bloom at the bell, and grey-brown dust kicked off the floor.
     No circles.
   - **Lash**: the long narrowing chain of rings is kept and only recoloured (brass, no dark body), with the peal at the bell.
   - **Spin** (`VFX_BellRinger_Spin`): a brass comet at bell height. The head sits on the bell and the tail trails back
     along the turn. It is re-anchored to the bell every frame (`frame_pre_draw`: his flat position, yaw toward the bell,
     radius and height scaled to the bell). A grey-brown dust skirt is left on the floor.
   - **Knell** (`VFX_BellRinger_Knell_Ring`, `_Knell_Ring_Far`, `_Knell_Crack`): the peal is anchored at the bell and is
     smaller (0.85). The floor passes are a dark umber shock band 3.0 m wide (the toll band is 1.2 m; the brass band inside
     is 2.1 m, about 1.75x) with the brass band over it, so it stays visible through the red discs on passes 2 and 3.
     Grey-brown dust lifts off each pass, and cracks plus dust sit at his feet. The far rings (band centre past 5 m) use a
     variant authored at 8 m, so the band keeps its width. Stretching the near ring out there gave an 11 m band that washed
     the whole frame (scorer round 1).
   - **Toll** (`VFX_BellRinger_Toll_Pass`): passes 2 and 3 add a brighter brass band over the passed toll ring, so they read
     over the red warning discs. The first ring is unchanged (it passed).
   - **Choir** (`VFX_BellRinger_Rise`): at each skeleton (`BellRinger._summon` override, one per new summon) there is a small
     brass floor ring, a hairline, a glint, a brass chime flare rising 1.4 m, chime glints, and grey-brown dust thrown up and
     settling.
4. **Spin telegraph.** The package broke it. old_z8 shows the pale crescent at spin +0.8 to +2.4; a5z8 never shows it.
   The stock crescent is drawn only when `_own_fx("spin")` is false. It is restored as `BellRingerFx.spin_tell`: a mesh copy
   of the stock slash_arc (300 deg, the stock colour, alpha x0.3), on the floor at GROUND_LIFT+0.03, with each spoke
   clipped against walls by a raycast (FloorClip HEIGHT/MASK/MARGIN). It fades over 0.3 s. Frames: f4z8 spin +0.9 to +2.4
   (`sheets/after_bell_ringer_spin.jpg`, showcase sheet spin +1.30/+2.00).
5. **Death embers.** They are **stock, not ours, and are left as they are.** The same orange-red embers appear under the
   skeletons at death +0.3 to +1.9 in old_z8 (`BELLRINGER_FX=0`, 07fbb1e data), so they come from the stock skeleton
   summon/emerge. Showcase sheet death +0.60/+2.20.
6. **Mix peak.** The game take itself peaks at -0.3 dBFS after AAC: the game's own master limiter (scripts/autoload/sfx.gd,
   ceiling -0.5 dB, shared code, not changed here) and `--full_volume` both feed into that. The previous showcase was also
   -0.3 dBFS. The delivered cuts are trimmed: `bellringer_showcase.mp4` has -1.5 dB gain and peaks at **-1.56 dBFS**.
   `bellringer_phone.mp4` (its before halves come from the older take, which runs hotter) has -1.5 dB plus a -2.5 dB
   limiter and peaks at **-2.02 dBFS**. The `ba/` clips keep the take's sound as it is (peak about -0.3 dBFS).

**Pipeline.** Every effect rebuild was followed by a Godot import (0 errors) and an md5 check of every
`effects/VFX_BellRinger_*.efkefc` against `.godot/imported` (12/12 ok, last at f4). Takes f1z8, f2z8, f3z8 and f4z8 all had
0 SCRIPT ERROR. Nothing glows on his body, and every floor effect is placed at the floor (GROUND_LIFT).

**Scores** (vfx-review, /27, 2 fresh scorers each round, swing/spin/knell/choir only, 2 rounds as allowed):

| move | round 1 (f2z8) A / B / avg | round 2 (f3z8) A / B / avg |
|---|---|---|
| swing | 12 / 13 / 12.5 | 15 / 13 / 14.0 |
| spin | 13 / 16 / 14.5 | 14 / 13 / 13.5 |
| knell | 17 / 18 / 17.5 | 18 / 19 / 18.5 |
| choir | 15 / 15 / 15.0 | 16 / 15 / 15.5 |

Every verdict was "iterate" (the rubric fails anything with a criterion at 1).

- Round 1 led to: neutral grey-brown dust (the old DUST read olive on this floor), one thick swing fan, the spin as a comet
  instead of a full hoop, the far knell ring, and the rising choir flare.
- Round 2 still flags:
  - Swing reads small, with a faint tail.
  - Spin is thin and faint at z8.
  - Knell tail is empty after +2.2.
  - Choir bursts are flat.
  - No move has a hot core or dark rim.
- After round 2 (unscored, from the self-review below) the spin comet is 1.7x wider with a denser dust skirt, and the shards
  are a duller brass.

**Self-review (section 13)** on the f3z8 sheets: one independent reviewer, given the sheets and the checklist only.

| flag | verdict | what was done |
|---|---|---|
| peal at the bell (toll/knell/lash +1.10) is a black ball with a pink halo | real | dark backing removed from Peal and Chime. f4z8 toll +1.10: the bell reads, brass ring round it |
| lash +0.70: stray thin white ellipse | real (Wave hairline 255,224,156) | hairline recoloured brass (240,184,96,120) |
| spin streak and dust skirt faint at z8 | real | comet widths 0.5/0.38/0.26 changed to 0.85/0.62/0.42, alphas up, dust skirt 16 x 0.6-0.95. f4z8 spin +0.9/+1.3: a wide brass comet on the bell |
| swing shards read like flame tongues | partly | shards recoloured duller brass (198,146,72) |
| toll +1.50: fiery yellow ring, white edge at +1.10 | not changed | that is the toll's first ring, which passed and is to be kept unchanged |
| lash rings over his waist | not a fault | the chain starts at the bell, and he holds the bell at his waist for the lash |
| spin arc dips to knee level at +1.30 | not a fault | the comet is a flat ring at bell height; seen from the iso camera, the near side draws lower |
| choir +1.05: chime dot at his hood | not a fault | the rise for the skeleton standing behind him |
| choir +2.40: embers in the red discs | stock | same as item 5 (old_z8 has them) |
| knell +2.20: outer pass across the gate | not a fault | that floor is open there; FloorClip-style wall clipping applies to telegraphs only, and the pass is on the floor |

**Tests** (`--retries 0`): the 12 groups plus vfx_bellringer (guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, guardian_clips, clip_events, guardian_death_props, third_circle_guardians, third_circle_movesets, third_circle_mobs, vfx_bellringer): ALL TESTS PASSED, 572 checks ok, 0 failed, 0 SCRIPT ERROR (run t_all3 on the final build). vfx_bellringer now also checks: the swing's shards start at the bell, the spin streak sits on the bell (within 0.25 m) and keeps its floor warning, toll passes 2+ get the brass band, every knell ring passes as the heavier band and no far ring is stretched past 2x.

**New effects:** VFX_BellRinger_Shards, _Spin, _Rise, _Toll_Pass, _Knell_Ring, _Knell_Ring_Far, _Knell_Crack.
**Changed:** _Peal, _Wave, _Chime, and `vfx/src/_bellringer.py` (air ring, arc and brass_band helpers).

## Follow-up (coordinator z8 check 2, 2026-12-11)

The coordinator passed swing shards, toll, knell, choir rises, the restored spin telegraph and the API guard. The death
embers are stock and stay as they are. This round:

1. **Slam +1.25, climb +2.70, trap +1.20/+1.50: no more cream or white full rings.**
   - The slam's two boom rings (`VFX_BellRinger_Slam`, also the climb's landing, at x1.25) now use the new
     `_bellringer.floor_ring`: a blended brass band with torn edges (T_NoiseTile01), a warm bronze glow under it, and a
     faint brass hairline. Sizes (4.2 m and 3.0 m) and timing are unchanged.
   - The trap used the toll ring, so it gets its own `VFX_BellRinger_Trap_Ring` (`BellRingerFx.trap_spot`, `TRAP_RING`).
     This is the toll ring with a blended brass band (0.9 m), no Add glow, and a faint brass hairline instead of the pale
     leading edge. The toll keeps its passed ring.
   - Frames: f6z8 `sheets/after_bell_slam.jpg`, `after_bell_ringer_climb.jpg`, `after_bell_ringer_trap.jpg`, and the
     showcase sheet at slam +1.25, climb +2.70, trap +1.20/+1.50.
2. **Spin +1.30.** Every comet layer is 1.3x in alpha and width (head 0.85 to 1.1 m), with the outer radius pushed out so
   the band stays centred on the bell. It is still re-anchored to the bell every frame. f6z8 spin +0.9/+1.3/+2.4 and the
   showcase sheet at spin +1.30/+2.00.
3. Swing is left as it is.

Re-cut from take f6z8 / show5: `ba/` slam, climb, trap and spin, `bellringer_showcase.mp4` + sheet, `bellringer_phone.mp4`,
and `sheets/after_` for those four moves. Mix peaks after the -1.5 dB trim and limiter: showcase **-1.81 dBFS**, phone
**-1.94 dBFS**.

**Self-review** of the f5 sheets (one independent reviewer, sheets plus checklist only). Each flag was checked against
the frames:

| flag | verdict | what was done |
|---|---|---|
| trap +1.10: ring fills the circle orange, like fire | real | narrower blended band, no Add glow, dimmer start, narrower dark band (f6). Over the red warning disc and the hero's red hit flash it still reads warm orange for about 2 frames at +1.10. By +1.20 it is a brass ring. Left as a known minor |
| spin +1.30: streak in front of his lower body | not a fault | it is the bell's path at bell height passing in front of him. It is depth-tested and adds no light on him |
| spin dust skirt faint; loose sparkles | minor / intended | the sparkles are the shed glints of the comet |
| trap chains flat, cube rocks, climb floating rock, olive debris on slam/climb | not changed | these are the passed trap (3D chains), climb landing and slam debris, all kept unchanged as briefed |

**Pipeline:** Godot import 0 errors, md5 13/13 ok (f5 and f6), takes f5z8, f6z8 and show5 with 0 SCRIPT ERROR.
**Tests** (the 12 groups plus vfx_bellringer, `--retries 0`): ALL TESTS PASSED, 573 checks ok, 0 failed, 0 SCRIPT ERROR.
The new check is that the trap draws `VFX_BellRinger_Trap_Ring`, not the toll ring.

## Final fix (coordinator final check, 2026-12-11)

Re-cut: `ba/` toll, knell and climb (after = take x2z8); every `ba/` clip re-limited; `bellringer_showcase.mp4` + sheet
(take show6); `bellringer_phone.mp4` (old_z8 vs x2z8); `sheets/after_toll.jpg`, `after_bell_ringer_knell.jpg`,
`after_bell_ringer_climb.jpg`. Nothing else changed (moves, body, death clip).

1. **Toll first ring.** `VFX_BellRinger_Toll_Ring`'s leading edge was a pale Add ring (250,230,180) that read as a
   crisp near-white outline for about 0.15 s. It is now the brass hairline of Toll_Pass / the air rings: (226,172,86),
   alpha-blended, no emissive. Its size (R+0.7, 0.08 thick) and timing (10 frames from HIT) are unchanged. The knell's
   cream edge (`_Knell_Ring`, `_Knell_Ring_Far`) gets the same blended brass edge. Frames: `sheets/after_toll.jpg`
   (+1.07/+1.12/+1.25; in ba/toll at about 1.27-1.40 s the edge is a brass ring) and `after_bell_ringer_knell.jpg`
   (+1.4/+1.5 big pass: brass, no cream). The soft brass force band inside the first ring is unchanged (it passed).
2. **Climb framing.** The staging scenario has a new flag, `--focus_up_<move>=M` (scripts/main.gd). The camera looks M m
   higher while that move is in windup or he is up the rope, eases in at 3 m/s, and comes back at 6 m/s for the drop.
   Both takes use `--focus_up_bell_ringer_climb=3.0`. He stays on screen through the climb, the rope phase and the drop
   (`after_bell_ringer_climb.jpg` +0.5 to +3.0; showcase sheet climb +1.80/+2.70/+3.00). The game camera is not changed.
3. **Death.**
   - The showcase take now has a `regroup` with `--clear=1` after the choir. The skeletons, their stock cream rings and
     the lava pits are gone before he dies.
   - The take runs `--after=3.6`. He lands at +1.92, so the cut holds about 1.7 s on the body.
   - Showcase sheet: death +1.55 (mid-fall) and +2.52 (on the ground). The choir's own shot is a little shorter (the cut
     comes 1.6 s after the summon).
4. **Contact-sheet tool (shared).**
   - Every worker had its own showcase.py, each with fixed death frames at +0.60/+2.20. The fixed tool is now shared at
     `handoff/tools/contact_sheet.py`; this package's showcase.py uses it.
   - How it picks: landing comes from the death clip's body `floor` event (data/guardian_events), matched to the take
     through the logged clip position. Without events, it is the last big bone motion. Mid-fall is the largest motion in
     the 0.9 s before landing; on the ground is landing + 0.6 s.
   - It agrees with the motion check on the Bell Ringer, Gorger and Cerberus takes. See guardian_lessons section 16.
5. **Audio.** Every `ba/` clip is now limited (4x oversampled limiter, checked after AAC) to -1.5 dBTP or lower:
   swing -1.7, toll -1.8, slam -1.7, lash -1.9, trap -1.7, climb -1.9, knell -1.9, spin -1.6, choir -1.6 dBTP.
   Showcase -1.7, phone -1.7 dBTP.

**Self-review** (strips x2z8 toll/knell/climb, showcase sheet show6): no white or cream edge on the toll's first ring
or the knell's passes; he is in frame for the whole climb; no skeleton, cream ring or pit near the fall.
**Pipeline:** effects rebuilt (3), Godot import 0 errors, md5 13/13 ok; takes x2z8 and show6 with 0 SCRIPT ERROR.
**Tests** (the 12 groups plus vfx_bellringer, `--retries 0`, t_all6): ALL TESTS PASSED, 573 ok, 0 failed, 0 SCRIPT ERROR.
Code: `tripo-rigs-bellringer` cc591d9 (final fix).
