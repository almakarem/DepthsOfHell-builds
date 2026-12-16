# Whole Knight (mob_wk), option (c): the final build

The flail is in his right hand and the sun shield in his left.

- Game repo: DoH_mob_wk, branch `tripo-chars-wk`, commit 5458cd13. Earlier commits on this branch: 2c4e4283, 41b2f7d9, 3b1c4683, plus the review-fix commit.
- Folder: `ruth-talitha/whole_knight/final_c/`

## What ships

| File | What it is |
|---|---|
| `assets/characters/npc/whole_knight/whole_knight_tripo.glb` | The body: 62,825 tris, 4 materials, none of them emissive. Its 76 stock animations are stripped, it has no morph targets, and `extras.joint_caps` is kept. |
| `assets/characters/npc/whole_knight/whole_knight_clips.glb` (+ `.import`, animation/fps=60) | 10 clips of his own: Idle 3.2 s (loop), Walk 1.2 s (loop), Run 0.767 s (loop), Smash 1.4 s, Sweep 1.6 s (two hits), Slam 1.6 s, Bash 1.0 s, Block 1.0 s, Hit 0.5 s, Death 2.4 s. |
| `assets/models/guardian_weapons/mob_wk_flail.glb` | The flail and its own chain rig. Leather grip, iron haft with three bands, 6 interlocked links, and a spiked dark-iron ball (R 0.122) with a twilight touch. It carries a `held_<Clip>` action for each clip; PropClipSync plays them. |
| `assets/models/guardian_weapons/mob_wk_shield.glb` | Gideon's sun-shield shape, half bright gold and half tarnished dark iron. It is its own file and material; Gideon's shield files are untouched. |

## Gates

- **Gate B, every frame of all 10 clips** (`gates/gateb.json`, sheets in `gate_b/page_00..08.jpg`):
  - No frame is over the caps.
  - Forearm roll stays at or under 80.2.
  - Highest values: Slam elbow.r 109.6 and shoulder_raise.r 99.2; Smash shoulder_raise.r 97.9; Sweep 98.0.
- **Feet**:
  - In the attacks, Hit and Block, a planted foot slides at most 2.4 cm.
  - Walk keeps its planted feet at about 1.0 m/s and Run at about 2.4 m/s. These match the entry's ground speeds, walk 1.0 and run 2.4.
- **Prop gate** (`gates/prop_gate.json`): 0 crossings in every clip, for the flail against the body and the shield against the body.
- **Flail chain** (`gates/flail_rep.json`):
  - Clearance:
    - from the body ≥ 1 cm and from the shield ≥ 0.9 cm in every clip;
    - from the head ≥ 0.49 m in the attacks.
  - The ball reaches the floor in Slam (8.4 cm) and Smash (8.8 cm).
  - The chain settles at the end of every one-shot.
  - The seam between grip and chain is at most 3.0 cm (Run).
- **Godot retarget probe** (`gates/probe3.json`): matches Blender in all 10 clips; the lengths match and the worst bone is 0.74 cm off.
- **Tests**:
  - `guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, pan_springs, clip_events, guardian_death_props`: ALL TESTS PASSED.
  - 0 SCRIPT ERROR or Parse Error; 0 "couldn't resolve track".
- **In-game takes** (`takes/`), under the game's own light:
  - stills at z12 and z8 of every clip, held at chosen fractions;
  - `fight_z12.mp4` and `fight_z8.mp4`: the guardian_fight scenario with the run-in, smash, sweep, slam, bash and death;
  - `fight8_sheet.jpg`: frames from the z8 fight.

## Fixed during the Godot pass

- `hero_springs.gd`: `FLAIL_HITS` used `Vector(...)`, so the constant did not parse and the scripts that depend on it failed to compile. It now uses `Vector3`.
- **Death props stayed in his hands in game.**
  - The probe showed `handslot.l` 105 cm away from Blender's.
  - Cause: `MobModels.own_clips` drops every position track except the hips and root, which removed the death clip's drop of the flail and shield.
  - Fix:
    - a tripo entry may now set `"keep_positions": ["handslot."]`, and own_clips then keeps those bones' position tracks (`mob_models.gd`);
    - WK's entry sets it;
    - DroppedProps then lays both props on the game floor.
  - After the fix the probe is 0.65 cm off on Death.

## The independent reviewer's findings

| Finding | What was done |
|---|---|
| Idle and Block on the sheet showed the stock clips. | The sheet was rendered on the unstripped body. The sheets were re-rendered on the shipped body, and gate B was rerun on it. Fixed. |
| The shield floated 11.5 cm at the end of the death. | The board is now laid flat (PCA) and lowered. It is face up, 2.5 cm off the floor. Fixed. |
| The first swing of the Sweep was tucked and the chain crossed the legs. | The ball is flung out wide at the first hit, with 0 crossings. Fixed. |
| The chain barely moves in the loops. | Step accents and a larger idle sway were added. The swing is still small (RMS 5.5° walk, 7.5° run). Accepted as a minor. |
| Smash and Slam look alike, and the slam crouch is shallow. | Kept. Smash is an overhead chop with the ball ahead; Slam is a side swing into the floor with a ring. Minor. |
| The ball touches the haft in Hit and Bash. | Minor, and not visible at the game camera. |
| The gold reads mustard, and the shield looks flat like a tray at Slam 72 and Sweep 36. | Nits, kept. |
| The chain sinks about 3 cm under the floor at the end of the death. | Minor. It is under the dropped props and not visible at the game camera. |

## Wiring

- **Model entry**: `tools/mob_tripo/entries/wk.json`. This is the `mob_wk` tripo entry for `data/mob_models.json`, which is not committed. It sets:
  - aliases for the stock clip names onto own/...;
  - attacks smash, sweep, slam and bash;
  - ground walk 1.0 / run 2.4;
  - the held flail and shield;
  - keep_positions.
- **Test def**: `data/test_mobs/mob_wk.json`, loaded by `GameData.load_test_mob`, which now merges mobs, minibosses and abilities. It sets:
  - hp 140, damage 22, defence 16, speed 92;
  - guard: arc 110, block 0.75, break 1.2;
  - attacks:
    - smash: cone, windup 0.59;
    - sweep: cone, arc 150, windup 0.67;
    - slam: circle at the target, radius 1.4, range 2.2, windup 0.67;
    - bash: cone, windup 0.42.
- **Still to do for the game**:
  - The real `data/mobs.json` def has to be added; mob_wk is not in it yet.
  - Damage lands at the enemy's 0.42 hit fraction. The clips hit at:
    - Smash about 0.45;
    - Sweep 0.32 for the first hit and about 0.6 for the second;
    - Slam 0.46.
- `scripts/main.gd` guardian_look: `--fracs=a,b,c` gives each mob its own hold fraction.
- `scripts/world/hero_springs.gd`: a held `"flail"` gets springs and `FLAIL_HITS` (thighs, shins, the cloak at the hips' back, and the shield).
