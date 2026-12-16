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
- (review round 3) sitting back or lying (hips tipped > 37 deg off upright): legs side by side and long (knee bend at
  most 0.2, each leg 0.025 in from parallel so the ankles meet, feet turned in), so the habit stays closed over them;
- (review round 3) her bow on her knees capped (Wake_Kneel "bowed": hips 12, chest 2, head -6 instead of 30/12/14), and on
  every upright or kneeling key the head leans at most 34 deg off vertical: the face and wimple front show at the game camera;
- one-handed prayer: the censer hand stays at her side (from clasped hands the censer on its 0.55 m chain hung into the habit).

## Gate B (gateB/: 8 frames per clip; gateb.json; hang.json = prop gate for the chains). Clips m10.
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
| Crash | 79 | floor: shin_back 12 frames | 0 | 23/10/26 | 0 | 0 / 0 |
| Collapse | 91 | floor: hip_forward 39 frames | 0 | 23/10/26 | 0 | 0 / 1 |
| Kneel_Pray | 169 | floor: knee, shin_back (kneeling) | 0 | 18/20/4 | 0 | 0 / 0 |
| Wake_Kneel | 172 | floor: hips, knees (sitting, kneeling) | 0 | 23/20/26 | 0 | 1 / 2 |
| Lie_Death | 97 | floor: head_turn 47 (lying, head aside) | 0 | 23/9/26 | 0 | 0 / 0 |
Standing/hovering clips: 0 past caps. The floor clips bend hips and knees past the standing caps by nature (kneel, sit, lie);
judged on the sheets (closeups/floor_poses.jpg, closeups/wake_kneel_bow.jpg = Wake_Kneel f95-171 at the game camera and front).
Prop gate (tools/character_fit/hang_gate_mb3.py): each chain at rest under gravity from its slot, every 2nd frame. The
crossings left are all while she lies on her back with the hand on the floor (the chain lies on her): rosary Collapse 1,
Wake_Kneel 2 (f32, f34); censer Wake_Kneel 1 (f42, the stirring hand pressed down beside her hip). Hovering feet sit ~5 cm
under z 0 in Blender; she hovers 0.22 m in game.

## Review round 3 (floor poses)
1. Wake_Kneel f123 headless bow: fixed. The bowed key is hips 12 / chest 2 / head -6 (was 30/12/14) and no upright or
   kneeling key leans the head more than 34 deg forward. closeups/wake_kneel_bow.jpg: f95-171 every 5 frames at the game
   camera and front, the face and wimple front show on every one; in game: ingame/wake_kneel_f123_bow_z8.png and side_*.
2. Collapse f45 / Wake_Kneel f57 slit skirt: fixed. Sitting back or lying, her legs lie side by side and long, ankles
   together, so the habit stays closed over them: no gap between the shins, no thigh gap. The dark fan at the feet is gone at
   the game camera (Lie_Floor, Crash, Collapse end, Lie_Death); looking straight up the hem from her feet (front column of
   floor_poses.jpg, a view the game never has) the ragged hem's inside still shows around her soles.
3. In-game floor poses (ingame/): main.gd guardian_look with --pose=hold --hold=own/<clip> --frac, --solo (hero hidden) and
   --ahead=-1.5 (she stands where the camera looks), zoom 8. Facing the camera (as the shot mode places her) she lies
   feet-first toward it; side_* are the same holds turned 90 deg (--spin=90). The old lie_kneel shot did hold the poses: the
   hero stood in front of her.
4. Mask: MadeleineLook's mask (MASK_AT 0.26, 2.12, 0.22 on the head bone) floats beside her face at her left cheek, just
   clear of the veil's side flap (ingame/mask_idle_z8.png, mask_closeup_z3.png); on the head bone it follows her down when
   she lies or kneels.
5. Rosary on her 1-2 frames lying: accepted (now also the censer chain 1 frame, Wake_Kneel f42, lying, hand on the floor).
   White trim recolour: skipped.
Emissive check: mb3_tripo.glb, mb3_clips.glb, mb3_madeleine_clips.glb have no emissiveFactor / emissive texture /
KHR_materials_emissive_strength (the censer smoke is MadeleineLook's grey particle effect, not a material).

## Known / accepted
- Seen straight up the hem from her feet, the habit's ragged inside rim shows around her soles (not a game view).
- Kneeling: her shins lie on the floor behind her out from under the hem (as a kneeling nun's would).
- White trim texture variant not made: the base already wears a white wimple; the props make her read as Madeleine.

## In game (ingame/)
guardian_look shots with --mobs=madeleine, Mob look New: idle at zoom 12 and 8 (props and mask on), Censer_Swing/Rosary_Cast,
Pray/Hymn_Sing, Censer_Spin/Incense_Wave (earlier round). Round 3, zoom 8, held: collapse_f45, wake_kneel_f57_sit,
wake_kneel_f123_bow, lie_floor_kneel_pray, lie_death, side_* (turned 90), mask_idle_z8, mask_closeup_z3.
Tests (round 3, clips m10): --only=guardian_tripo,mob_models,own_clips_only,third_circle_mobs,luvart,luvart_vessel,
luvart_chapel,luvart_flow: ALL TESTS PASSED, 0 SCRIPT ERROR, 0 Parse Error, 0 "couldn't resolve track".
