# The Gorger: step 0, voice, foley, wiring, VFX and showcase package

Worktree `DoH_rigs_gorger`, branch `tripo-rigs-gorger` (on top of the gate-B clips, 53ef109, bake k3g; step 0 bake k4a).
All takes and the showcase use REAL game lighting (no dev `--light`), floor 12, seed 23, zoom 8.

## Files here

| File | What |
|---|---|
| `gorger_<move>_z8.mp4` | each move side by side: the old look (GORGER_FX=0, his clip events moved aside) left, his new look right, same seed, the new take's sound |
| `gorger_phone.mp4` | the phone cut: every move, old look then new, each with its own sound |
| `gorger_showcase.mp4` | the showcase (hero hidden): every move and his fall |
| `gorger_showcase_contact.jpg` | contact sheet of the showcase |
| `strips/<move>.jpg` | the final in-game strips at z8 (6 frames per move, fixed offsets from the move start) |
| `strips/r3_vs_final_{club,devour,retch}.jpg` | the round-3 take (scored) above the final take below |
| `strips/r3_<move>.jpg` | the exact strips the round-3 scorers saw |
| `scores/*.json` | the round-3 vfx-review reports (two fresh scorers, a and b) |
| `step0/forks_before_after.jpg`, `step0/rats_before_after.jpg` | step 0: k3g (keyed at 0.42) above k4a (burst at 0.7), every 5th frame |
| `step0/README_corrections.md` | the correction notes added to the k2 and k3 READMEs |

## Step 0: forks and rats re-keyed to the game's strike (0.7)

`enemy.gd _begin_attack` plays the nova (forks) and summon (rats) shapes at `L * 0.7 / windup`, so the game fires the forks at
f92 and the rats at f101, not at 0.42 as k2/k3 keyed them. Both are re-keyed in `tools/character_fit/gmoves_c1.py`:
the gather starts by f20 (he never looks idle), then shudders/calls build it with a crouch, the burst lands AT 0.7, then the
recover. Bake k4a: `gorger_clips.glb`, `data/guardian_events/gorger.json` (via guardian_events.py; the forks' cast moment
moved to (0.55, 0.15)).

- Gates (k4a): 0 CAPWARN / GGWARN; low, both110 and roll 0; slide 0; LIMB 0; STRUT 0. Hit flat: forks f92 [.778, .73, .73],
  rats f101 [.506, .538, .486]. Holds: forks f101-107, rats f109-113. The other 13 clips are identical to k3g.
- Import 0 errors; the 12 groups ALL PASSED after the bake (0 SCRIPT ERROR).
- **Godot proof** (test vfx_gorger, logged):
  `GORGER_BURST gorger_forks windup ends at 0.687 of the clip (f91), strike at 0.699, 14 spawned on that frame, early false`;
  `GORGER_BURST summon_rats windup ends at 0.692 of the clip (f100), strike at 0.696, 4 spawned on that frame, early false`.
  The test asserts both (the forks fly and the rats come on the clip's burst frame at 0.7).
- **Side finding:** a freshly spawned Guardian's first attack stalls its windup timer during his entrance (the entrance
  freezes the first windup), so a test that fires an attack straight after the spawn measures the wrong frame. The test waits
  for the chase state first. Not changed (shared enemy.gd behaviour); noted for whoever owns the entrance.
- The k2 and k3 READMEs (`../clipsB_k2/README.md`, `../clipsB_k3/README.md`) carry a correction note (copied to
  `step0/README_corrections.md`).

## Voice (TTS, his cast voice; no API calls here)

Request on the builds branch `claude/project-thread-mccams` (`audio_req/gorger_voice/`, Aria's format, short tags such as
"[gluttonous, gravelly]"); his voice is `voice_cast.json` gorger = guardian_male. The coordinator ran the TTS (cb18c3b).
Picks were made by measurement (length, bursts, peak, flatness) plus a spectrogram look per candidate; not auditioned by ear here.

- Shouts, 3 takes each (`voice_gorger_shout_<move>_0..2.mp3`, `data/mobs.json` shouts, `data/voice_script.json`):
  chop "Into the pot!", club "Tenderize!", belly "Make room!", inhale "Come to the table!", devour "Mine! All mine!",
  retch "It wants out!", forks "Cutlery!", feast "Feast!", roll "Out of my way!", rats "Supper, my pets!",
  enrage "More! Bring me more!".
- Efforts (`vox_gorger_*`, through his voice_fx chain; `tools/voice/efforts.json`): grunt 1-4 (c1, c1, c2, c1), hurt 1-3
  (c2, c1, c2), roar 1-2 (c2, c2), breath 1-3 (chewing/gulping breaths: c0, c0, c1), retch 1-2 (c2, c2), death 1-2 (c1, c1),
  last breath (c1). cN = the candidate picked; lengths 0.34-2.24 s in game, peaks 0.22-0.81.
- Wired in `data/guardian_sounds.json` guardians.gorger (kit "voice", clip keys `retch:roar` = his retch, `feast:grunt` =
  chewing breaths, idle breath = a wheeze).

## Foley (library only: layered, varispeed, filtered; `tools/derive_guardian_foley.py`, his 9 entries)

| Sound (files) | Where it plays | Built from (source x speed) |
|---|---|---|
| `gd_gorger_step_1..4` | walk and charge steps | boss_stomp x1.15-1.27 (low-passed), step_stone x0.6, step_wet x0.7 (belly slosh), hit_metal x0.78-0.93 (the pot at his belt) |
| `gd_gorger_chop_stone_1..2` | chop:hit | hit_stone x0.7, hit_metal x0.66, break_stone x1.1, impact_earth x1.05 |
| `gd_gorger_meat_slap_1..3` | club:hit, the meat dropped in his death | hit_flesh x0.72 and x0.55, impact_water x0.8, break_bone x1.3 |
| `gd_gorger_belly_thud_1..2` | belly:hit | boss_stomp x0.78-0.83, ground_slam x0.9, hit_flesh x0.5, impact_water x0.55 and x0.6 (the slosh after) |
| `gd_gorger_devour_1..2` | devour:hit | hit_flesh x0.8, break_bone x0.9, swing_axe x0.8, then potion_drink x0.55 + impact_water x0.45 (the gulp) |
| `gd_gorger_retch_splash_1..2` | retch:hit | impact_water x0.7, fire_douse x0.7-0.78, cast_water x0.6, step_wet x0.8 and x0.9 |
| `gd_gorger_rattle_1..2` | forks:cast (cutlery rattling as he shudders) | gear_jingle x1.35 and x1.5, chain_rattle x1.6 (high-passed) |
| `gd_gorger_forks_1..2` | forks:hit (the forks fly and clatter down) | swing_dagger x0.9, hit_metal x1.8-2.6 (five, staggered), gear_jingle x1.4 |
| `gd_gorger_rats_1..2` | rats:hit (squeaks and a scurry) | mob_hurt x2.6-3.0, mob_spawn x2.2, step_wood x2.4-2.6 (12 claw ticks) |

`clip_events` passes (every moment inside its clip with a sound that exists).

## VFX (gluttony; Isaac pattern, effekseer-vfx)

Seven effects (`vfx/src/VFX_Gorger_*.py`, helpers `_gorger.py`): Chop, Slap (club), Slam (belly), Retch, Bile (the sludge),
Devour, Forks. Played by `scripts/combat/gorger_fx.gd` (GorgerFx) through hooks in `scripts/enemies/gorger.gd` only.
GORGER_FX=0 gives the old look back.

- Palette: bile green-yellow, rancid grease (amber to brown), meat scraps, bone chips, an olive-grey reek. Mostly Blend (it
  stains, not shines). No glow on him: no Light3D, no light_flash, nothing parented to his mesh.
- Each starts where it is cast: chop at the cleaver's blade (split line ahead along the blade), club at the ham hock
  (the hit on the hero replaces the stock white hit flash with a smaller smear of his grease), belly slam under his belly,
  retch and devour at his mouth (head bone + 0.12 up, 0.3 forward: about 3.37 m), forks off his belly (about 2.30 m).
- The forks fly as dull steel fork meshes (`_dress_shot`), not the stock glowing balls.
- Real 3D in world space; every layer z_test; every warning FloorClip'd.

### Scores (vfx-review, 0-3 x 9 = 27). Two fresh independent scorers per round, averaged; strips at z8, real lighting

The scorer is a guide, not the gate (the coordinator's z8 check and Fable decide). Round 3 was the last scored round.

| Effect (move) | r1 | r2 | r3 (a / b) | after r3 | Final strip |
|---|---|---|---|---|---|
| Chop | 7.5 | 13.5 | 15.5 (17 / 14) | frozen | strips/chop.jpg |
| Slap (club) | 12.5 | 7.5 | 6 (5 / 7) | one targeted fix, not re-scored | strips/club.jpg |
| Slam (belly) | 17.5 | 15 | 17 (17 / 17) | frozen | strips/belly.jpg |
| Devour | 3.5 | 9 | 10 (11 / 9) | one targeted fix, not re-scored | strips/devour.jpg |
| Retch + Bile | 20 | frozen | - | frozen | strips/retch.jpg |
| Forks | 9 | 20 | - | frozen | strips/forks.jpg |

(r1 club had the stock white hit flash on the hero, which the scorers counted; r2 replaced it with his own smear.)

What the rounds changed:
- r1 -> r2: the forks were glowing balls: now steel fork meshes. The club's stock white hit flash replaced by his own smear.
  Chop crack, dust and chips stronger. Devour, retch and forks raised to his real mouth (3.37 m) and belly (2.30 m).
- r2 -> r3: chop split = 5 crack decals and bile ooze along the line; the slap played on the floor under the hock with 4 floor
  splats and bigger smears; the slam's 8 grease lip splats at 3.3 m and bigger dust; devour bigger spray, bile drool, bone chips.
- After r3 (one targeted fix, the two that still failed at z8): both scorers found the club smear and splats missing and the
  devour mouth burst lost against his face. Cause: they used T_AmsaSplash, a sheet of thin clear water-splash crowns, which
  vanishes at z8. Club: a thick dark grease arc (T_Slash02, noise-torn as it dries) with a paler fat sheen on it, solid torn
  grease splats on the floor (T_SoftCircle + noise cutoff), bigger gobbets and scraps. Devour: a solid torn blood gout at
  the mouth (about 2x), bigger spray, chips and scraps. While checking that take, the devour drool read as horizontal yellow
  bars across his chest (a horizontal line texture stretched sideways): the drool is now strands thrown DOWN from the jaw.
  Rebuilt, Godot import re-run, md5 root = vfx for all seven. Then frozen; no further scored round.
- After the section 13 review: the mouth now turns with his head (see below), so the retch and devour come from his face
  when he bends over. This is placement code only; the effects are unchanged.

Known weak spots (for the z8 check / Fable):
- Chop: the split line ahead of the blade is faint on the dark floor; the impact reads as dust and chips at the blade.
- Belly: the ring reads; its grease splats and dust are faint.
- **Club is still the weakest.** The fix made it readable in one check take (a fat-yellow arc at his shins),
  but in the final take only the dark grease arc beside him and thin
  amber gobbet streaks show; the paler fat sheen does not come through, and the gobbets can read as sparks. It is also the
  same screen shape whichever way he swings. Frozen after the one fix, as briefed; a candidate for the z8 check.
- Devour: the eaten mob's stock death gore (red cubes, blood pool) is louder than his effect, and a dark square floor quad
  shows near the meal at about +1.25 s (not from his effects; probably the stock Remains).
- Rats use the stock summon look (no effect of his own).

## Shared files touched (merge notes)

- `tools/derive_guardian_foley.py`: his 9 entries (gd_gorger_*).
- `tools/character_fit/guardian_events.py`: the gorger SPEC's forks cast moment (0.5, 0.2) -> (0.55, 0.15).
- `tools/character_fit/gmoves_c1.py`: forks and rats re-keyed (step 0).
- `tests/run_tests.gd`: new group `vfx_gorger`, GORGER_FX in FX_ENV.
- `scripts/main.gd` guardian_fight: `--meal=<mob>` sets a mob down beside him before a devour (it needs a meal within reach).
- Root `vfx_manifest.json` and `vfx/vfx_manifest.json`: his seven entries.
- `data/guardian_sounds.json`, `data/mobs.json`, `data/voice_script.json`, `tools/voice/efforts.json`: his entries.
- `.import` files committed only for the NEW assets (his wavs/mp3s/effects); no shared .import or texture rewrite committed.

## Section 13 review

One fresh reviewer (told nothing about the code) went through the section 13 checklist using only the strips, the step-0
pages and the videos. Each flag was checked here:

| Flag | Checked | Action |
|---|---|---|
| Retch: the bile shows on his crown and forehead, not from a mouth under the head | **Real.** The mouth was the head bone + 0.12 m world-up + 0.3 m forward, so when he bends over to retch the "up" put it on his crown. | Fixed: GorgerFx.mouth() now carries that offset with the head bone's turn from its rest, so it goes forward and down with his face (devour too). Evidence: strips/retch.jpg (final take). |
| Rats wind-up: the ham hock covers his face (+0.70 s, step-0 frames f40-f85) | Not a clip: the k4a prop gate measures meat-to-head at least 0.48 m in gorger_rats. He holds the bait up toward the camera while calling; it hides his face at the game camera for about 0.7 s. | noted for the z8 check / Fable (a step-0 pose choice) |
| Club wind-up: the ham hock overlaps his face (+0.55 s) | Not a clip: meat-to-head 0.22 m minimum in gorger_club (gate B k3, unchanged here). Overlap at the camera only. | noted |
| Death: a soft yellow-green glow on the floor round him | Not his: the old take (GORGER_FX=0) shows the same green floor glow at the same moment (stock death / glutton look). | none (outside this package) |
| Club: thin amber streaks that read as fire sparks; the swing still weak | Partly true: the fat gobbets are thin streaks. The grease arc reads in some takes and is faint in others. | noted (known weak spot); frozen after the one fix |
| Belly slam reads weakly (faint ring and haze) | True at z8 (scorers 17). | noted |
| Forks: black bars on the lit floor; a held pose f20-f80 | The steel forks read dark on the bright floor (tines show on the dark floor). The build-up is a held gather with small shudders and a crouch, burst at f92. | noted (forks frozen at 20) |
| Devour: the meal is a flat yellow-green ghost; a thin drool line on his bib | The ghost is the stock spawned mob (same in the old take). The drool strands are his: thin at z8. | noted |
| Forks start on an old bile pool | The retch's sludge from the move before (gameplay pool, about 4 s). | none |
| Rats have no effect from his body | True: the rats use the stock summon. | noted (known) |
| Before/after not the same moment for retch and belly | Same seed, but the fight drifts (the hero's position differs), so poses differ; the effect timing lines up. | noted |
| Audio peaks at 0.0 dB in the phone cut and showcase | True. | Fixed: both 2 dB quieter. |
| Death strip has 5 frames | The 6th (+2.6 s) is past the end of the take. | none |

Passed: no cleaver clipping into his head; no holes, wedges or faceted patches; the cleaver reads as a full shape; all
moves differ and none looks like idle; the free arm never hangs dead; videos have audio, no black or frozen frames.

## Tests (--retries 0)

Run in one go with `--retries 0` after the last code change (the head-turned mouth):
guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, guardian_clips, clip_events,
guardian_death_props, third_circle_guardians, third_circle_movesets, third_circle_mobs, vfx_gorger:
**ALL TESTS PASSED, 568 ok, 0 FAIL, 0 SCRIPT ERROR** (also 0 SCRIPT ERROR / Parse Error in every import and take log).

vfx_gorger checks: his 7 effects built and in the manifest; chop, club, belly, devour, retch and forks have his look; only
bile, grease, meat and bone colours; his mouth (3.35 m), belly (2.30 m), cleaver and ham hock found on his body; every
warning FloorClip'd; each move draws his look (and the sludge); the retch and devour start at his mouth and the forks at
his belly; no Light3D; the forks fly and the rats come on the clip's burst frame at 0.7 (step 0: forks f91/strike 0.695,
14 spawned; rats f99/strike 0.698, 4 spawned); the forks are unlit steel forks; GORGER_FX=0 gives back the stock look.

One flake fixed in the test (not the game): a solo vfx_gorger run once froze the rats' windup at t 0.46 for 10 s
(the hero had been killed by the forks plus another Guardian's nova, which paused the tree). The burst check now keeps the
hero's hp up and logs `paused` in its trace; it passed in the full run.

## Commits

- DoH_rigs_gorger `tripo-rigs-gorger`: 2dbb3e0 "Gorger package: step 0 forks/rats burst at 0.7, voice, foley, clip events,
  gluttony VFX" (on 53ef109; .import files only for his new wavs, mp3s and effects; no shared .import or texture rewrite).

## Notes on the videos

- The final take (n6) and the showcase (s6) are after every change, real lighting, seed 23, floor 12, zoom 8.
- The showcase ends about 0.4 s after he hits the floor in his death (the take stops there); the contact sheet's
  death tiles are from before the fall. The full fall is in strips/death.jpg.
- The phone cut and the showcase are 2 dB quieter than they were cut (peaks -1.1 and -2.0 dB).
