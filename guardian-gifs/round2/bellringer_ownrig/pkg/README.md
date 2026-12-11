# Bell Ringer package (voice, foley, wiring, VFX) - round2/bellringer_ownrig/pkg

Branch `tripo-rigs-bellringer` (on the gate-B rig 07fbb1e, bake k20). Everything below was checked in the game at the
game camera (zoom 8, floor 7, seed 11), real game lighting (no dev light).

## Files here
- `ba/bellringer_<move>_z8.mp4`: before | after per move (before = 07fbb1e data and `BELLRINGER_FX=0`, the stock look and
  sounds; after = this package). Sound is the new take's.
- `bellringer_phone.mp4`: phone cut, every move before then after, each with its own sound.
- `bellringer_showcase.mp4` + `bellringer_showcase_sheet.jpg`: the after fight with the hero hidden (real lighting).
- `sheets/after_<move>.jpg`, `sheets/before_<move>.jpg`: the frame strips the reviewers saw (final build).

Code: `tripo-rigs-bellringer` 279b660.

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
