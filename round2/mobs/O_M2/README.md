# O-M2 Beggar Soul / Waster (tripo-mobs, worker mob_om2)

Branch `tripo-mobs-om2` (DoH repo). Body `assets/characters/mobs/om2/om2_tripo.glb` (18.9k tris, Rig_Medium + own
helpers, no stock actions), clips `assets/characters/mobs/om2/om2_clips.glb`: Idle, Walk, Run, Plead, IdlePlead,
Fling, Hit, Death (60 fps). Serves `olivier_beggar` (Beggar Soul, tin cup) and `olivier_waster` (verdigris, runs
and flings his weight). Game height 1.75 m (rig 2.35 units x 0.745).

## Rig (rig_om2.py, hooked into rig_a.py)
- Raw islands bound whole: legs+feet, forearm+hand islands (1.5-2.5 cm off) ride their limbs; the hem and cuffs
  cover the gaps in motion.
- Long ragged robe: kilt "legs" mode (hinge z 1.28, leg share 0.95, shin share 0.30, smoothing) with its own springs off.
- Torn outer sleeves (one island a side, 543/547 verts) copy the weights of the nearest arm vertex projected on the
  upper arm, and on the forearm only up to 12 % past the elbow (the cuff hangs from the elbow ring, no forearm roll),
  hook `rig_om2.weights`. Before that they stayed on the trunk and made 40 cm blades when an arm rose.
- Backs: the robe, sleeves and hem are double sided (material), no solidify (budget).
- Caps: shoulder raise 130, back 30, elbow 130, roll 80, wrist 35, hip fwd 45 / back 25 / out 30, knee 105,
  shin back 95 (the kneel), head turn 30.

## Gate A (gateA/, every bone through its range, g6 on the final rig)
Legs, feet, toes, hands, wrists, spine, head: clean (max stretch <= 2.6, no tears).
Known: arm forward/raised past ~60 and abduction show a dark torn opening in the robe's side under the arm
(closed inner surface, not see-through at the game camera). Clips keep arms mostly forward and low;
the death's arms-forward lie shows it from the side at floor level only (accepted minor).

## Gate B (gateB/gate_b.json, every 60 fps frame)
| clip | past cap | roll fail / flips | wrist>40 / snaps | foot slide L/R cm/f |
|---|---|---|---|---|
| Idle 3.6 s loop | 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Walk 1.4 s loop | 0 | 0 / 0 | 0 / 0 | in place: 0.9 = ground speed |
| Run 0.72 s loop | 0 | 0 / 0 | 0 / 0 | in place: 3.9 = ground speed |
| Plead 1.8 s | 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| IdlePlead 2.8 s loop | 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Fling 1.3 s | 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Hit 0.55 s | 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Death 2.4 s | 0 | 0 / 0 | 0 / 0 | 0 / 0 (feet planted until the hips land) |
Wrist max 26.8 (plead), roll max 80.1 (death, cap 80). Ground speed (model units/s): walk 0.44, run 2.0.

## Prop gate (gateB/prop_gate_beggar.txt, MOB_VARIANT=olivier_beggar, cup on handslot.r)
Idle, Walk, Plead, IdlePlead, Hit: 0 crossings, cup never under the floor.
Death: crossings after the fall starts; in the game the cup drops from his hand as he dies (drop_cup), so no cup is
held through Death. Run / Fling are the Waster's (no cup); the beggar never runs (ground run 0).

## Game code (every change)
- `scripts/enemies/olivier_beggar.gd`: on the Tripo body (custom_look "tripo") no adds_look (his own paint); the cup
  (still built in code, same look) mounted at CUP_AT_TRIPO (-0.075, -0.03, -0.15) / CUP_ROT_TRIPO (-65.6, -84.5,
  109.2) on handslot.r (palm, measured on the rig); kneel plays own/Plead held at its end, then own/IdlePlead held
  as a living loop until he gets up (release_pose); on death the cup drops beside him (drop_cup). Stand-in path unchanged.
- `scripts/enemies/olivier_pusher.gd`: on the Tripo body no adds_look; the Waster's paint multiplied toward
  VERDIGRIS (0.58, 0.86, 0.72), texture kept (static verdigris()); at his push spot he plays own/Fling and the weight
  is sent at FLING_AT 0.62 s (the release); the stock path sends at once as before. Miser untouched.
- `scripts/main.gd` (guardian_look shot only): Olivier's adds have no mobs.json entry, so `_olivier_add_def` gives
  their script and DEF (and an OlivierPusher its kind) for in-game takes.
- `data/mob_models.json`: `olivier_beggar` and `olivier_waster` get a "tripo" sub-entry (mob_look); also in
  `tools/mob_tripo/entries/om2.json` (variants: beggar scale 0.993, ground walk 0.44 run 0; waster scale 0.876,
  ground walk 0.44 run 2.0).
- Aliases: Idle/Idle_B/Idle_Combat -> own/Idle, Walking_A/B/C -> own/Walk, Running_A/B/C -> own/Run, Hit_A/B,
  Block_Hit -> own/Hit, Death_A/B -> own/Death, PickUp -> own/Plead.

## Tools
`tools/character_fit/rig_om2.py`, `gmoves_om2.py` (clips), `tools/mob_tripo/om2_cup.py` (gate cup glb),
`prop_gate.py` (+ om2_cup), stage hooks in `rig_a.py`, `decimate_rig.py` (from MB2: strips stock actions).

## Game checks
- Tests `--only=guardian_tripo,mob_models,own_clips_only,olivier_mercy,olivier_weights`: ALL TESTS PASSED (248 ok,
  0 FAIL), 0 "couldn't resolve track", no SCRIPT ERROR / Parse Error in import or tests.
- Godot bone probe (tools/probe/mob_probe, olivier_beggar, every 10th frame of all 8 clips, hips / toes / hand.r /
  handslot.r / head) against Blender: worst 1.2 cm (Walk, toes.r), all other clips <= 0.4 cm (ingame/probe_beggar.json).
- No emissive: om2_tripo.glb, om2_clips.glb and om2_cup.glb have no emissiveFactor / KHR_materials_emissive_strength.
- In-game takes (ingame/): main.gd guardian_look shot mode, Mob look New, z12 and z8, beggar idle / IdlePlead kneel /
  Hit, waster Fling.

## Review (one independent reviewer subagent, fixed checklist)
Flags and what was done:
1. Fling gather read as a plain crouch -> FIXED: the load sinks deeper, the trunk coils, both hands drawn back low
   between the knees before the heave (gateB/waster.jpg).
2. Side opening under the armpit (see-into-shell) at arm forward/raised; shows in Death's final lie from the side ->
   ACCEPTED MINOR: not visible at the game camera (death 144 game tile clean), clips keep arms forward and low.
3. Plead free hand low -> FIXED: the left hand raised toward the cup (closeups/plead_kneel.jpg).
Also fixed before the review from my own sheets: Hit recoil too small (now chest back 36 deg, head whip), cup through
the chest in Hit, hit roll flip (stance lock off for Hit), kneel too upright / shins lifted.
Accepted minors (close-up only): knee 100 in gate A pokes the robe front (no clip goes past 101 kneeling, where the
shin leaves under the hem); torn sleeve shards fan at elbow 90+ / roll 80; thumb-root crease at wrist side -30;
a dark ring at the hood back in the death lie; Run reads as a hurried hunched shuffle (in character).

## In-game takes v2 (ingame/v2_*.jpg, z8 and z5, after the verdigris fix)
Left to right: beggar kneeling (own/IdlePlead) with the cup held out, the Waster (verdigris, own paint kept), beggar
in Hit; walk take: beggar Walk, Waster Run, beggar Death lie. The first Waster take (hold_z8) read near black: the
verdigris multiply now keeps brightness (0.82, 1.22, 1.02).
Open: in the shot tool the Waster's held own/Fling frame shows arms low rather than the heave; the Godot bone probe
of Fling matches Blender (<= 0.4 cm), so the clip plays right; a live fling take needs the weights scene (the shot
tool has no weight).

## Fix round 1 (coordinator review)
1. Cup -> a small wooden begging bowl on his Tripo body: top r 0.10, bottom r 0.065, h 0.08 model units (x 0.745:
   about 15 cm across, 6 cm deep), wood (0.30, 0.20, 0.11), rough 0.8, dark mouth disc, thin rim. The code-built bowl
   (olivier_beggar.gd BOWL / WOOD, Tripo body only; the stand-in keeps its old cup) and om2_cup.glb match.
2. Upright: its mouth now lies along the mean "up" of handslot.r over Idle, Walk, Plead and IdlePlead,
   so it is no longer lined up with the palm normal, which was 40 degrees off and tipped it toward pouring.
   CUP_AT_TRIPO is (-0.032, 0.024, -0.044) and CUP_ROT_TRIPO is (-42.5, -20.0, 48.9).
   Tilt from upright (gateB/bowl_tilt.txt): Idle 12, Walk 15, Plead 16, IdlePlead 14 degrees max. Hit swings it
   to 53 degrees during the recoil.
   Prop gate (gateB/prop_gate_beggar.txt), beggar clips: the bowl touches his own hand and fingers, 5-11 faces
   crossing (Idle 8, Walk 11, Plead 11, IdlePlead 5, Hit 11). Nothing reaches the body, the legs or the floor.
   Takes: ingame/v3_bowl_z8.jpg (Idle, Walk, Plead, IdlePlead) and v3_bowl_z5.jpg show it small, upright and held
   forward.
3. Real Fling take: main.gd guardian_look `--weight` gives the Waster one of Olivier's brass weights and runs him
   live (filmed with --write-movie at 30 fps, z6). ingame/fling_sequence_z6.jpg shows the load at 1.4-1.8 s, the
   heave with his hands on the drum at 1.87 s, the release at 1.93-1.97 s when the drum leaves, then the
   follow-through. ingame/fling_release_z6_f58.jpg is the still at the release.
   The take caught a facing bug, now fixed. Turning the node toward the weight with look_at, while Enemy also turns
   the model toward the hero, set him heaving off to one side. The body now turns square to the weight
   (OlivierPusher._face_weight). The stock path is unchanged.
Tests rerun: ALL TESTS PASSED (248 ok, 0 FAIL, 0 "couldn't resolve track"). Probe vs Blender is unchanged, worst 1.2 cm.
