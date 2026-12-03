# Lazarus, the Cursed Undying: move list draft (text only, no clips)

Sources: `data/mobs.json` (entry `lazarus` and his abilities), `tools/character_fit/gmoves_c1.py` (`lazarus_own`, the clips of the old rig), `tools/character_fit/guardian_events.py` (sound/hit events). Every clip is keyed on the new rig only after gate A is accepted, and must stay inside the caps written in the glb (see README, caps table).

He is a skeleton (rigid bones, bony fingers), axe in the right fist, a large shield strapped on the left forearm. Stance: stooped (spine about 9, chest 4 forward), head lolling, feet a little wide, turned about 12 to his right, the right foot dragging.

## Locomotion and states

| Clip | Game use | Length | Plan |
|---|---|---|---|
| `lazarus_idle` | `idle` | 3.2 s loop | Stooped rest. Head turns about 14 and lolls, small breath in the chest. Axe up at the right shoulder, head of the axe above it, edge forward, elbow down. Shield low across the lower chest, top at the collarbone. |
| `lazarus_walk` | `move` (move_speed 1.7, ground walk 1.10) | 1.1 s loop | A shamble: left step full, right step short and dragged (limp r 0.8 stride / 0.35 lift). Hips lurch toward the dragged foot, head bobs late. Axe swings a little with the step, shield bobs. Feet planted in contact. |
| `lazarus_run` | chase (ground run 4.44) | 0.72 s loop | A lurching run, lean 18, duty 0.4. Axe carried up, shield before him. |
| `lazarus_hit` | stagger | short | Knocked back half a step, head snaps, axe and shield kept in hand. Hit event 0.05. |
| `lazarus_block` | guard hit reaction | short | Shield snapped up before him and jolted by the blow. |
| `lazarus_roar` | enrage | about 2.2 s | Rears back, arms flung wide, then pitches forward screaming. Roar sound 0.25 to 0.55. |
| `lazarus_death` | `death` (`resurrect: true`) | about 2 s | The axe slips out of the fist first and falls on its own. Then the knees go and he folds face down, shield still strapped on. Cry 0.22. |
| `lazarus_rise` | resurrect | about 2 s | From face down: hands under him, up onto a knee, standing, head last. Tug events 0.27 and 0.55. No stance lock. |

## Attacks (abilities)

| Ability (`anim`) | Data | Plan |
|---|---|---|
| `lazarus_chop` | cone 110, length 4.4, windup 0.6, combo 2, knock 9 | Axe raised high over the right shoulder (chop_up), then driven down and across (chop_down). Strike window 0.36 to 0.46. Shield kept in. Two chops for the combo. |
| `lazarus_guard` (also windup of `lazarus_charge`) | guard, hold 2.6, walk 0.7, block 0.85, arc 140 | Shield up before him, axe drawn back ready; walks slowly behind it. 1.6 s loop. |
| `lazarus_charge` (`dash_anim`) | rushes, dash 11, knock 14 | Shoulder behind the shield, running hunched, axe low behind. 0.6 s loop. `lazarus_brace` before it: low behind the shield, scraping a foot. |
| `lazarus_toss` | toss, length 6, slow 0.45 | Scoops a clod of grave earth with the axe head and flings it forward (scoop, fling). Strike 0.36 to 0.46. |
| `lazarus_roots` | roots, length 11, root 1.0, min range 3 | Axe raised high butt down, the haft driven into the floor ahead; the roots run from it. Shield kept up at the chest. Strike 0.37 to 0.47, staff_floor event at the hit. |
| `lazarus_burrow` | burrow, follow 1.8, radius 2.8 | Lowers into a crouch and sinks into the floor (lowering, crouch, under). `lazarus_emerge`: bursts out of the ground (rising, burst). No stance lock. |
| `lazarus_summon` (uses `lazarus_graves`) | summon skel_minion | Calls the dead: low with the free hand toward the ground, then up (call_low, call_up). |

## Enrage

| Ability | Data | Plan |
|---|---|---|
| `lazarus_graves` | graves, count 4, windup 1.0 | Same body as summon, the axe hand raised; cast window 0.3 to 0.5. Strike 0.37 to 0.47. |
| `lazarus_whirl` | spin, spin_time 2.4, 7 hits | Axe held out at full reach while he spins, tucked and extended with the sine of the turn; shield tight to the chest. Loop. |

## Ranges these will need (to check against gate A caps before keying)

- Right shoulder raise up to about 150 (chop_up, roots_up): needs the raise cap.
- Left arm across the chest (shield low and up): arm_in about 45 to 60 and arm_across; proven only as far as the gate shows.
- Elbow up to 140 (axe up at the shoulder).
- Forearm roll on the shield arm (shield face turned).
- Hip forward 60 and knee to about 110 for the crouch, kneel, rise and burrow.
- Spine/chest forward 25 plus for the death and rise.
