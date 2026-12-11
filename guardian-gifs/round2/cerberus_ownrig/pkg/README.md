# Cerberus: sound, wiring, VFX and showcase package

Worktree `DoH_rigs_cerberus`, branch `tripo-rigs-cerberus` (on top of the gate-B clips, 3560cf6, bake k2e).
All takes and the showcase use REAL game lighting (no dev `--light`), floor 12, seed 23 (an open room), zoom 8.

## Files here

| File | What |
|---|---|
| `cerberus_<move>_z8.mp4` | each move side by side: the old stock look (CERBERUS_FX=0, his clip events moved aside) left, his new look right, same seed, the new take's sound |
| `cerberus_phone.mp4` | the phone cut: every move, old look then new, each with its own sound |
| `cerberus_showcase.mp4` | the showcase: every move, the pounce's leap arc, the death, a far-head check |
| `cerberus_showcase_contact.jpg` | contact sheet of the showcase |
| `cerberus_pounce_leap_arc.jpg` | the pounce leap, 0.1 s steps |
| `cerberus_far_head_check.jpg` | far-head check, 2x crops at the game camera, real lighting |
| `strips/<move>.jpg` | the in-game evidence strips each effect was scored on |
| `scores/*.json` | the independent vfx-review reports (final round of each; the maul has two) |
| `strips/howl_final.jpg` | the howl after the section 13 fix |

## Sounds (beast, no speech, no TTS, no API)

Every sound is built from the EXISTING library in `assets/audio` by layering, varispeed (pitch down) and doubling
(`tools/derive_guardian_foley.py`, his entries; voice layers end in his `data/voice_fx.json` "cerberus" chain:
chorus, crusher, low-pass). 33 new wavs. Peaks -1 to -12.6 dB, no clipping. Not auditioned by ear here.

| Sound (files) | Where it plays | Built from (source x speed) |
|---|---|---|
| `vox_cerberus_grunt_1..4` (snarls) | each head's strike on snap and three (one per head), maul, pounce, lap, hit | miniboss_roar x0.76 and x0.83 (two heads, offset, his voice chain), vox_malakar_grunt x0.64, hit_wood (teeth clack) |
| `vox_cerberus_hurt_1..3` (yelps) | hurt | mob_hurt x1.12 and x1.28, vox_lilith_hurt x0.86, miniboss_roar head x0.9 |
| `vox_cerberus_death_1..2` | death | mob_death x0.8, vox_aria_hurt x0.82, miniboss_roar x0.64, vox_aria_last_breath tail x0.92 |
| `vox_cerberus_last_breath` (whimper into a last breath) | end of death | vox_aria_last_breath x0.95, vox_malakar_last_breath x0.7, cast_breath_1 x0.6 |
| `vox_cerberus_roar_1..2` | roar clip | boss_roar x0.7 and x0.77 (doubled), vox_malakar_roar x0.72, miniboss_roar x0.6 |
| `vox_cerberus_breath_1..2` | panting (run, land, death) | vox_malakar_breath_1/2 x0.7 and x0.77, cast_breath_1 x0.6 |
| `gd_cerberus_howl_1..2` (three-voice howl) | howl | gd_ravus_wail_layer_1/2 at x0.78, x0.85, x0.71 (three voices, detuned, offset), boss_roar x0.66 under |
| `gd_cerberus_growl_1..3` (three-headed growl) | idle, brace | boss_roar x0.5 and x0.545 (trimmed, low-passed, offset), vox_malakar_breath x0.55, mob_spawn x0.6 |
| `gd_cerberus_fire_1..2` (fire-breath rush) | hell breath cast | fire_breath x0.8, travel_fire x0.7, boss_charge x0.6, fire_cast x0.75 |
| `gd_cerberus_step_1..4` (heavy paws) | walk and run, hind and fore paws | boss_stomp x1.5, step_dirt x0.6 (low-passed), hit_flesh x0.55 (pad), gd_claw_rake x1.6 (claw tick, -24 dB) |
| `gd_cerberus_land_1..2` | land, pounce landing, body falls | ground_slam x0.8, boss_stomp x1.1, gd_claw_rake x0.8, impact_earth x1.0 |
| `gd_cerberus_chain_1..3` | his collar chains (spring motion) | chain_rattle x0.72, gear_jingle x0.6, hit_metal x0.5 |
| `gd_cerberus_jaws_1..3` | jaws closing on snap, three, lap | hit_wood x1.25, break_bone x1.3, hit_flesh x0.8 |

None of them needs a real voice: he is a beast.

## Wiring

- `data/guardian_events/cerberus.json` (new, 94 moments), made by `tools/character_fit/guardian_events.py` (SPEC "cerberus"):
  four paws (hind toes/foot, fore toes/paw "fore" part), steps on walk/run/land only (no steps in air/leap),
  the snap's centre-head hit, three's l/m/r head hits at 0.383/0.55/0.717 s with a snarl each, the maul's whoosh off his
  right fore paw, the breath cast, the roar and the howl, the death cry and last breath, panting, idle growls,
  his collar chains (`spring_collarchain_*`).
- `data/guardian_sounds.json` guardians.cerberus: the "voice" kit (vox_cerberus_*), the sounds above by kind and
  by clip (`breath:cast`, `howl:roar`, `snap/three/lap:hit`, `land:step_*`), floor and body falls.
- His voice_fx (`data/voice_fx.json` "cerberus") already existed; the voice layers are baked through the same chain.
- `scripts/enemies/cerberus.gd`: the stock swing_heavy / fire_breath / miniboss_roar are skipped when his clip
  events voice that moment (ClipEvents.voiced), so nothing plays twice.
- Test: `clip_events` passes (94 moments, each inside its clip with a sound that exists; every kind has a say).

## VFX (hellfire; Isaac pattern, effekseer-vfx)

Ten effects (`vfx/src/VFX_Cerberus_*.py`, helpers `_cerberus.py`): Bite, Fang (the floor lash), Breath, Burn,
Howl, Claw, Land, Chain_Burn, Charge, Wake. Played by `scripts/combat/cerberus_fx.gd` (CerberusFx) through overrides in
`cerberus.gd` only. CERBERUS_FX=0 gives the old look back.

- Hellfire: white-gold core, deep orange body cooling to blood red, ember sparks, black smoke (Blend).
- Never on his body and no glow on him: no Light3D, no light_flash, nothing parented to his mesh except the wind-up
  heat point at the casting mouth (a BoneAttachment marker, released at the strike).
- Each effect starts where it is cast: bite/three/lap at the striking head's mouth (jaw tip + skull tip midpoint of
  that head), breath from the left head's mouth (re-aimed each frame as the head moves), howl at the right head's mouth,
  maul at his right fore paw, rush at his fore paws, pounce where he lands.
- Real 3D in world space, depth-tested (every layer z_test), every warning FloorClip'd; the lap's chains are real 3D
  links (MalakarMarks.floor_chain) in his own heat colours.

### Scores (vfx-review, 0-3 x 9 = 27; ship at 18+). Fresh independent scorers on in-game strips at z8, real lighting

Each round's scorer was a new agent that never saw the recipes. Per the coordinator's rule (single scorers swing about 4
points), effects at 18+ were frozen and the maul was settled on the average of 2 fresh scorers.

| Effect (move) | Starts at | Score history (round: total) | Final | Evidence strip |
|---|---|---|---|---|
| Bite + Fang (bite) | centre mouth, lash from under it | r1 14, r2 19, r3 20 | **20** | strips/bite.jpg |
| Bite x3 + Fang x3 (three) | each striking head's mouth (l, m, r at the clip's strikes) | r1 17, r2 17, r3 18 | **18** | strips/three.jpg |
| Breath + Burn (hell breath) | left mouth, re-aimed every frame | r1 20, r2 23 | **23** | strips/breath.jpg |
| Bite + Howl ring (howl) | right mouth, ring at his feet | r1 16, r2 19, r3 21 | **21** | strips/howl.jpg |
| Claw + hit (maul) | right fore paw | r3 17, r4 15, r5 18 + 18 (two fresh scorers, avg 18) | **18** | strips/maul.jpg |
| Land + scorch (pounce) | where he lands | r1 11, r3 17, r4 19 | **19** | strips/pounce.jpg |
| Chain_Burn + real 3D links (lap) | centre-mouth snap, chains from him | r1 17, r2 15, r3 19 | **19** | strips/lap.jpg |
| Wake (rush) | his fore paws | r3 18 | **18** | strips/rush.jpg |

Reports: scores/*.json (final round of each).

What the rounds fixed (only consistent scorer notes):
- r1 -> r2: smoke and embers too thin to read at z8 (all effects): 2x black-smoke puffs, 1.6x bigger, denser; 2.5x embers,
  bigger. Bite and three's Fang flames bigger; the pounce ring 1.8x wider (it read 1.5 m, not 3.2 m) and the scorch wider;
  maul claws 1.8x and 0.6 m ahead of the paw.
- r2 -> r3: the mouth bursts drifted off the mouth (the gout travelled ~3 m): gout travel cut to 0.35-0.6 m, a bigger jaw
  flash and jaw fire held at the mouth, smoke pushed ahead of the muzzle. The lap's links in his own heat (white-gold,
  deep orange, blood red on dark iron; Malakar's read pale pink). The rush's wake never fired: each dash runs as a "line"
  copy of the rush (_next_rush), so the dash is now known by the "dashes" it carries (test added).
- r3 -> r4/r5: pounce and maul tails cut out: the landing fire burns down over ~1 s, brighter ember scorch; the claw gashes
  hold, leave blood-red residue arcs, rising embers and black smoke.
- After the section 13 review: the howl's mouth burst was 2.4x and its bloom tinted his body: now 1.1x (HOWL_BURST).

Known, not fixed (for the z8 check / Fable): the maul's gashes are thin at z8 (two scorers); the howl ring's white band
is clean rather than torn (shape_change 2); the lap chains appear full length at once (Malakar's FloorChain races out in
0.14 s); the three's lashes are led by a smooth streak.

## Far head and pounce

Checked under the room's own lamps (no dev light), at the game camera (cerberus_far_head_check.jpg: 2x crops of
showcase frames; the showcase's idle, bite, maul and howl frames).

- **Far head: no fix.** At z8 the far head reads as a dog's head (ears, snout, muzzle) in every crop. It is not a black
  blob, and there are no hard-edged pale or dark patches on it. The section 13 reviewer called it "mild": the heads are
  painted a darker blue-brown than his tan neck, so the far head reads as a dark mask next to a lighter neck band. That
  is the gate-A texture, not shadow, and it shows on the near heads too. **Noted for the Fable check**; the render was not
  changed.
- **Pounce: reads as a leap.** cerberus_pounce_leap_arc.jpg: at +1.0 s he is crouched; from +1.1 to +1.3 s his body
  is up off the floor with his shadow left on the stone below; he comes down at +1.4 s and lands at +1.5 s on the fire
  ring and cracks. The arc is the engine's own 0.5 s, 3 m leap (Enemy._start_leap). It is short at full speed, so it reads
  best in the showcase. The coil is still shallow (k2 ruling, accepted).

## Accepted k2 rulings (unchanged)

Death rear 34 cm; the far head's mouth hidden at +-45 degrees; shallow pounce coil; bites close to idle; rush close to
run; 4 cm run slide.

## Section 13 review

One fresh reviewer (not told anything about the code) went through the section 13 checklist using only the sheets,
strips and videos. Each flag was checked here:

| Flag | Checked | Action |
|---|---|---|
| Howl puts fire on his body and tints him red-orange | **Real.** The howl's mouth burst was scaled 2.4x, and its bloom covered his body. | Fixed: HOWL_BURST 1.1. Re-taken: strips/howl_final.jpg and the final showcase show the burst at the right mouth, with no tint on him. |
| Lap chains draw over the hero and Cerberus | Not real. The flames stand on the chain at the hero's feet, in front of him in depth, so they correctly draw over him. Every layer is z_test and the links are opaque meshes. | none |
| Lap chains appear full length at once | True. Malakar's FloorChain races out in 0.14 s. A shared helper, left as is. | noted |
| Far head: blue-black mask with a hard tan neck band | The head reads as a head. The mask is the painted texture, not a lighting artefact. | noted for Fable (see above) |
| Death: red cubes | These are the stock guardian death props (blood chunks and pool), not his effects. CERBERUS_FX does nothing on death. | none (outside this package) |
| Howl burst at his chest | It was the oversized burst. | fixed with the howl item |
| Grey cubes in the rush (vfx scorer) | The game's wall debris when he dashes into a wall (stock). | none |
| Pounce arc short; maul thin; z8 clips side by side | Pounce and maul: see above. The before/after clips are side by side (old left, new right) on purpose. The phone cut plays old, then new. | noted |

Passed: no effect on him otherwise; every effect starts at the casting mouth or paw; depth-tested; the moves all
differ and none looks like idle; videos are not frozen and have sound.

## Tests (--retries 0)

Run in one go, --retries 0, after the last change: guardian_tripo, joint_lock, skinning, mob_models,
guardian_death_props, own_clips_only, third_circle_mobs, third_circle_guardians, guardian_clips, clip_events,
third_circle_floors, spring_jumps, third_circle_movesets, vfx_cerberus: **ALL TESTS PASSED, 578 ok, 0 FAIL, 0 SCRIPT
ERROR** (also 0 SCRIPT ERROR / Parse Error in every import and take log).

vfx_cerberus checks: his 10 effects built and in the manifest; all 8 moves have his look; only hellfire colours; his
three mouths and paws found on his body (left on his left); every warning FloorClip'd; each wind-up gathers heat in the
casting mouth (within 0.06 m); each move draws his look (including a rush dash); no Light3D added; the breath lets go;
CERBERUS_FX=0 gives the old look; no other Guardian's move takes his look.

## MERGE NOTE (do not skip)

- `hero_springs` collarchain kind must be HAND-MERGED with the Inquisitor's shackle change (section 14); then run
  `held_stow` and `spring_jumps`.
- Shared tools changed (merge next to Lucia's entries): `tools/character_fit/guardian_events.py` (a "cerberus" SPEC and
  generalised feet/knees/hands, per-foot step parts, `step_thr`/`step_hold`/`no_steps`/`loops` and a "growl" kind;
  defaults keep every other Guardian's output unchanged) and `tools/derive_guardian_foley.py` (his 13 entries).
- `tests/run_tests.gd`: new group `vfx_cerberus`, CERBERUS_FX in FX_ENV.
- Root `vfx_manifest.json` and `vfx/vfx_manifest.json`: his ten entries added.

## Commits

- DoH_rigs_cerberus `tripo-rigs-cerberus`: e2cf9da "Cerberus package: beast sounds, clip events, hellfire VFX"
  (on 3560cf6; .import files only for the new wavs and effects; no shared .import or texture rewrite committed).

## Coordinator z8 fix (2026-12-11)

- **Howl**: the filled red disc flooded the floor. The fill is now a faint heat shimmer (alpha 55, about 22% of before,
  noise-torn), the dark band and the second filled wave are gone, the white-hot ring's edge is torn by a noise cutoff
  (with an orange glow edge), and a dust ring and embers ride out with the shockwave. Rebuilt, Godot import re-run,
  md5 checked. Evidence: strips/howl_final.jpg; cerberus_howl_z8.mp4, the phone cut and the showcase re-rendered.
- **Lap**: his chains now race out from him over 0.3 s, each 2 m of fire catching as the chain reaches it
  (strips/lap_race.jpg). Done through a per-chain `race` on MalakarMarks.FloorChain that defaults to its RACE (0.14 s);
  only CerberusFx sets 0.3 (CHAIN_RACE). Malakar is unchanged: a test checks a plain floor_chain keeps 0.14 s, and
  vfx_malakar passes.
- Game commit 92395f0. Tests (--retries 0): vfx_cerberus, clip_events, third_circle_guardians, vfx_malakar: ALL TESTS PASSED, 149 ok,
  0 SCRIPT ERROR.

## Fable fix (2026-12-11)

Times below are in the showcase (before = 972bb43; the after showcase keeps the same move times up to the rush).

- **Rush wake** (28.7-31.0): the big opaque black smoke puff is now a thin, low trail of black smoke behind his paws
  (3 small Blend puffs, about a third of the size and half the opacity, rising very little); the claw embers spray
  narrower. The wake is no longer played when a wall is behind or beside his paws (CerberusFx `_walled`: rays from
  the body to the paws and back/sideways from the paws), so neither the streak nor the smoke is drawn over the void.
  Each warning line of the rush is also cut at the walls (FloorClip, Cerberus only). Evidence: strips/fable_rush.jpg.
- **Howl ring** (12.85-13.10): the thick white hoop is now a thin gold-orange ring (Ring renderer, about half the
  width) with a thin pale core and a dark-red glow edge, torn by noise from the first frame. Evidence:
  strips/fable_howl.jpg.
- **Pale paw** (15.91-16.03, 17.45, 21.5): nothing on Cerberus lights it. Checked with instrumented takes: no Light3D
  is made during his moves and his model never flashes. The pale pink-white shape is **the hero's stock damage flash**
  (red when the hounds or the maul hit him, cold white from the rain's chill), seen through the dark at his fore paw.
  The maul has no heat point, so there was nothing to move to the floor. No light or emission was added to his body.
  The pale wedge at 15.91-16.03 and 28.27 is the **stock Swill Hound bite telegraph** (cone 2.2 m, 80 degrees, from
  swill_hound `_begin_attack`), not his own (CerberusFx). It is left as it is. His own maul cone is red and
  FloorClipped. Evidence: strips/fable_maul_paw.jpg.
- **Minor, lap**: a chain laid past him now sweeps outward both ways from the point nearest him; flames let go 0.4 s
  before their links (CHAIN_OUT). This changes Cerberus only: Malakar's default floor_chain is unchanged and
  vfx_malakar passes. Evidence: strips/fable_lap_outward.jpg.
- **Minor, mix**: the showcase is 2 dB quieter (peak -3.4 dB, was -0.2) and the phone cut too (-1.1 dB, was 0.0).
- Re-rendered: cerberus_showcase.mp4 (+ contact), cerberus_phone.mp4, cerberus_rush_z8 / howl_z8 / maul_z8 / lap_z8.mp4
  (real lighting, seed 23, floor 12).
- Rebuilt VFX_Cerberus_Howl and VFX_Cerberus_Wake; Godot import re-run; md5 root = vfx (Howl 2e9e93a4..., Wake
  5d7da541...). Tests (--retries 0): vfx_cerberus, vfx_malakar, clip_events, third_circle_guardians:
  ALL TESTS PASSED, 150 ok, 0 SCRIPT ERROR.
- Game commit b94d68a (tripo-rigs-cerberus).

## Room re-shoot (2026-12-11)

- Showcase, contact sheet and phone cut re-shot on floor 12, seed 52 (a closed refectory, b94d68a, nothing else changed): seed 23's mire room has hard per-cell stepped light/dark floor patches (the same in normal play at the game camera) and the rush ran to the map's edge wall with the void past it, which read as broken; the z8 clips stay on seed 23.
