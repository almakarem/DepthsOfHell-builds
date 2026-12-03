# Isaac Blackthorn: move list draft (text only, no clips)

Sources: `data/mobs.json` (minibosses/isaac and the `isaac_*` attack entries),
the old template clips in `tools/character_fit/guardian_clips.py` (`isaac`) and
`tools/character_fit/guardian_attacks_c1.py` (`isaac`). The old clips were
keyed for the template rig. They need re-keying on the new rig in gate B,
inside the caps written into the new glb.

Weapons (owner's rules): he holds one weapon at a time. The sun-staff is in his
right fist, and the rosary is stowed on his belt (HeldStow, `data/mob_models.json`).
The rosary comes to his left hand only while `isaac_ring` and `isaac_brimstone`
play (the `drawn` list). In clips where it is drawn, the left fist closes on its
top loop. His cross necklace rides a damped chain on his chest (see the
necklace page). Clips must not throw it about.

## Locomotion and state clips (mobs.json: idle Idle_Combat, move Walking_D_Skeletons, death Death_C_Skeletons)

| clip | what he does | notes for gate B |
|---|---|---|
| isaac_idle (4.0 s loop) | Upright preacher. The staff is held out in his right fist and its foot is planted. His free left hand rises and falls in a slow sermon, his head turns about 12 degrees, and his chest sways 6 degrees. | The left hand is empty (open, relaxed) because the rosary is stowed. Keep the head turn inside the head cap. |
| isaac_walk (1.8 s loop) | Stately procession. The staff swings forward and plants on every other step. His left hand is at his breast. | The left hand at the breast must not touch the necklace's cross. The coat panels follow the thighs. Stride is 0.24, and hip forward must stay inside the hip cap (30). |
| isaac_roar (2.4 s) | Both arms raised to the sky, head back 35 degrees, spine and chest arched back. | This is the overhead raise (~150-170 degrees). The caps page shows how far the sleeves and capelet stay clean. |
| isaac_death (2.3 s) | Arms flung out as if crucified, then he sinks to his knees and falls backward. | The staff leaves the hand first. Knees bend about 110, beyond his knee cap, so the knees need a re-check or the death must kneel shallower. |
| hit / block / brace | (none yet) | Own clips wanted: own_clips_only lists them as missing. |

## Attacks (mobs.json)

| id | windup / recover | old clip idea | weapon | notes |
|---|---|---|---|---|
| isaac_sunburst | 1.1 / 0.6 | The staff is raised high (both arms overhead, head back), then bursts: the left arm is flung out to the side | staff | Full overhead raise (about 170 degrees). |
| isaac_pages | 0.9 / 0.5 | The chest turns 30 degrees and the left arm sweeps across, then the pages are thrown out to the left | staff in the right hand, left hand empty | The left arm goes across the chest, so arm_in must be proven. |
| isaac_sermon | 0.7, held 4.0 | Both arms preach in alternation and the chest sways | staff | Two cultists are summoned. |
| isaac_ring | 0.9 / 0.6 | Draw-in: he leans forward and the left arm draws in across him. Push: the left arm pushes straight out in front. The staff stays down in the right hand | rosary drawn (left fist) | The rosary hangs from the left fist, and its cross must clear the coat. |
| isaac_brimstone | 1.1 / 0.6 | Point up: the left arm goes straight up and the head goes back 30 degrees. Point down: the spine leans forward 14 and the left arm points down and forward | rosary drawn (left fist) | Overhead raise of the left (rosary) arm. |
| isaac_rapture | 0.6 / 0.4 | Arms spread level (out 90), he rises onto his toes, and he lifts 0.45 | staff | A teleport. Toes down 55 must stay inside the foot cap. |
| isaac_ray (enrage) | 1.0, held 2.4 | The hips sweep 30 degrees each way, and the staff is levelled forward in both hands (left hand on the haft) | staff, both hands | Two hands on the haft: the left fist must close on the staff. The rosary stays stowed. |

## Open questions for gate B

- One weapon at a time also means the staff should be stowed (on his back?) while the
  rosary is out. HeldStow handles one stowed item that comes out for listed clips.
  The staff would need the inverse ("in hand except during ..."), which the script does not support yet.
- The old clips' overhead raises (sunburst, brimstone point-up, roar) need the
  shoulder raise cap from gate A. Any key beyond it is a build error (helpers_drive.check).
