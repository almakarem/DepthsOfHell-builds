# Sister Madeleine on the MB3 nun body

Game repo branch `tripo-mobs-mb3`. Same body as the Penitent Sister (`mb3_tripo.glb`), her own clips
`assets/characters/mobs/mb3/mb3_madeleine_clips.glb` (tools/character_fit/clips_mb3_madeleine.py), data/mob_models.json
`madeleine.tripo` (Mob look New; Classic keeps her old model) and entries/mb3.json `variants.madeleine`. The game scales her
x1.08 (mobs.json scale) on top of the entry's 0.7234. MadeleineLook still hangs the censer (handslot.r) and the rosary
(handslot.l) on their chains and floats the mask: nothing is "held" in the entry.

## Clips (17, the names madeleine.gd and mobs.json play, aliased to own/)
Nun_Idle, Nun_Glide, Censer_Swing, Censer_Spin, Censer_Spin_Start, Rosary_Cast, Hymn_Sing, Incense_Wave, Pray, Nun_Reel, Lifted,
Crash, Collapse, Lie_Floor, Wake_Kneel, Kneel_Pray, Lie_Death; Hit_A/Hit_B/Block_Hit -> Nun_Reel, Death_A/B -> Lie_Death.
Choreography from clips_madeleine.py (her old body's clips), posed on the MB3 rig under its gates:
- arms keyed past her shoulder caps (raise 130, back 30) are brought in toward her front until 4 inside (rosary wind-up, incense);
- wrists 22 at most (the base's wrist-stub lesson), hand roll vs forearm 26 at most;
- knees closer together and thighs kept low when she sits or lies (the habit split between drawn-up knees);
- one-handed prayer: the censer hand stays at her side (from clasped hands the censer on its 0.55 m chain hung into the habit).

## Gate B (gateB/: 8 frames per clip; gateb.json; hang.json = prop gate for the chains)
| clip | frames | joints past caps | roll fails | wrist flex/side/roll | snaps | censer / rosary crossings |
|---|---|---|---|---|---|---|
| Nun_Idle | 193 | 0 | 0 | 10/7/1 | 0 | 0 / 0 |
| Nun_Glide | 97 | 0 | 0 | 10/7/1 | 0 | 0 / 0 |
| Censer_Swing | 61 | 0 | 0 | 15/12/4 | 0 | 0 / 0 |
| Censer_Spin | 37 | 0 | 0 | 13/3/3 | 0 | 0 / 0 |
| Censer_Spin_Start | 61 | 0 | 0 | 15/12/3 | 0 | 0 / 0 |
| Rosary_Cast | 73 | 0 | 0 | 11/22/18 | 0 | 0 / 0 |
| Hymn_Sing | 121 | 0 | 0 | 21/7/12 | 0 | 0 / 0 |
| Incense_Wave | 97 | 0 | 0 | 14/7/1 | 0 | 0 / 0 |
| Pray | 145 | 0 | 0 | 18/19/5 | 0 | 0 / 0 |
| Nun_Reel | 79 | 0 | 0 | 10/7/5 | 0 | 0 / 0 |
| Lifted | 217 | 0 | 0 | 8/1/0 | 0 | 0 / 0 |
| Lie_Floor | 229 | 0 | 0 | 24/9/26 | 0 | 0 / 0 |
| Crash | 79 | floor: shin_back 13, knee 7 frames | 0 | 23/10/26 | 0 | 0 / 0 |
| Collapse | 91 | floor: hip_forward 39 frames | 0 | 23/10/26 | 0 | 0 / 2 |
| Kneel_Pray | 169 | floor: knee, shin_back (kneeling) | 0 | 18/20/4 | 0 | 0 / 0 |
| Wake_Kneel | 172 | floor: hips, knees (sitting, kneeling) | 0 | 23/20/26 | 0 | 0 / 1 |
| Lie_Death | 97 | floor: head_turn 47 (lying, head aside) | 0 | 23/9/26 | 0 | 0 / 0 |
Standing/hovering clips: 0 past caps. The floor clips bend hips and knees past the standing caps by nature (kneel, sit, lie);
judged on the sheets (closeups/floor_poses.jpg). Prop gate (tools/character_fit/hang_gate_mb3.py): each chain at rest under
gravity from its slot (censer 0.55 m + pot, rosary 0.36 m + cross, game metres / game scale), every 2nd frame: a ray down the
chain from under the fist and the end's clearance. The rosary's 1-2 frames in Collapse/Wake_Kneel are her lying on her back
with the hand on the floor (the chain lies on her). Hovering feet sit ~5 cm under z 0 in Blender; she hovers 0.22 m in game.

## Known / accepted
- Lying on her back, the habit's open hem shows as a dark fan at her feet when seen from the feet (Lie_Floor, Crash, Collapse
  end, Lie_Death): the habit is a tube around her legs. Smaller at the game camera; flagged for AMSA.
- Sitting up (Collapse ~f45, Wake_Kneel ~f57): a dark sliver between the thighs in the habit's front.
- Kneeling: her shins lie on the floor behind her out from under the hem (as a kneeling nun's would).
- White trim texture variant not made: the base already wears a white wimple; the props make her read as Madeleine.

## In game (ingame/)
guardian_look shots with --mobs=madeleine at zoom 12 and 8: idle (props and mask on), Censer_Swing/Rosary_Cast, Pray/Hymn_Sing,
Censer_Spin/Incense_Wave, Lie_Floor/Kneel_Pray held.
