# Bell Ringer: his own clips (gate B), bake k11

His own body (rig b16, gate A passed, tripo-rigs-bellringer de74573) now plays only his own 16 clips, 60 fps,
eased (smooth_clips) and stance-locked, from `tools/character_fit/gmoves_c1.py` `bell_ringer_own` (MAKERS
"bell_ringer"). Installed as `assets/characters/guardians/bell_ringer/bell_ringer_clips.glb`.

| clip | frames (60 fps) | what it is |
|---|---|---|
| idle | 181 (loop) | hunched stance, bell carried at the shin, forearm near vertical, breathing, head watching |
| walk | 55 (loop) | hunched shuffle, hump leading (lean 9), short stride, bell swaying |
| run | 49 (loop) | heavy lope, lean 16, the hump driving, bell swinging a little |
| hit | 28 | stagger: chest knocked back, bell kept down (forearm <= 34 deg), left hand thrown out |
| roar | 133 | gathers, then flings both arms out low and wide |
| swing (bell_swing) | 109 | bell hauled back out wide and high behind him, swept through across his front, dragged on through |
| toll | 85 | bell swung back low, then a full forward swing up to a high ring (ua 122-130), hauled back down |
| slam (bell_slam) | 109 | bell heaved high over his head (both arms), brought down in an arc into a deep bow, mouth near the floor |
| lash | 79 | deep lunge, bell flung out at full reach, left hand on his knee |
| trap | 109 | calls, then rings the bell high out at his side, left hand down |
| knell (enraged) | 133 | Y pose: bell high and wide, left arm flung up; rings at 0.42 and 0.75 |
| spin (enraged) | 73 (loop) | 360 turn per loop on 4 steps a foot, bell out at arm's length |
| choir (summon_bones) | 121 | left hand thrust up calling the dead, the bell held low at his side and shaken; a bow |
| climb | 145 | crouch, leap at the rope with the left hand, hauls up 2.3 m (the game holds its end) |
| drop | 109 | hangs, tucks with the bell heaved up, lands hard in a deep crouch (HIT 0.42), rises |
| death | 145 | knees buckle, he pitches forward over his feet, lies face down; the bell leaves his hand and lies at his right |

Game mapping (data/mob_models.json bell_ringer tripo, "clips": null, own anims): Spellcast_Summon/Raise -> choir,
2H_Melee_Attack_Spinning -> spin, 2H_Melee_Attack_Slice -> swing, 2H_Melee_Attack_Chop -> slam,
1H_Melee_Attack_Chop -> toll, 1H_Melee_Attack_Slice_Horizontal -> lash; the moveset's own names (bell_ringer_*)
resolve directly. Ground speeds: walk 0.79, run 2.43 rig units/s (measured from the clips).

## Checks (numbers from k11)

- Bell gate (bell_gate_b.py, every frame of every clip): BELL_GATE_B ok, 0 failing frames. Worst bell to skull
  0.214 m (toll f40), to hood 0.300 m (swing f51). Elbow never > 130, roll rule (|roll| <= 60 above elbow 110)
  0 frames. Carried forearm off vertical: idle 32, walk 32, run 34, hit 34, climb 32 (all <= 35).
- Prop gate (bell vs his body, floor, every frame): 0 frames with the body or bell under the floor.
  The bell crosses no face of his head, torso, arms or legs in any frame (0 crossings, every clip); nearest to the
  legs 9.9 cm (roar), to the head 0.21 m (toll).
- Foot slide (planted toe and heel): walk 1.7 cm, run 6.5 cm (contact speed eases +-20% about the treadmill
  speed, see Known), climb 0.9, drop 0.7, death 1.2 (before he leaves his feet), all attacks 0.
  Spin 11 cm is the metric's edge frame: the planted heel holds within 1 cm while the toes pivot round it.
- Limb gate (hands into trunk/legs/head, arms into trunk; depth > 1.5 cm at >= 3 vertices; the upper arm's
  first 0.45 m from the shoulder left out: his sleeve rests against his side in every stance, a fold, as at
  rest in gate A): 26 failing (pair, frame) of 1,663 frames, all small: roar f23-36 left forearm/hand against
  his chest 1.6-1.9 cm (3 vertices), slam f46-50 one fingertip vertex 3.8 cm at the knee.
- Strut (Lucia's strut gate, game pitch, yaw 0/+-45/+-70/+-90, every second frame): rags 0 fails (max 7.7 cm);
  robe: the known 2.5 cm left fringe tip speck (as gate A) at yaw +45..+90 and spin; rope: the wrist-rope
  tails hanging, accepted (brief). Strut images: strut/.
- Floor pass: 0 frames under; death settles held so he never rises once down; feet planted (deathplant) till
  his knees go.
- Caps: no CAPWARN in the final bake (every key inside his caps).
- Every-frame sheets: sheets/sheet_<clip>_sNN.jpg, every 60 fps frame of every clip, each cell the game camera
  at zoom 8 (its pixels x2.5) beside his right side (yaw 90) at the same zoom.
- (f) Silhouettes: silhouettes.jpg, every attack's key frame at the game camera, idle first.
- (g) The free left arm: in every hit and hold it does something (thrown out in the hit, on his knee in lash,
  down and splayed in trap, up in knell and choir, out wide in roar and spin, to the floor in drop).
- Godot (k11 installed): tests guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models,
  guardian_clips, clip_events, guardian_death_props, third_circle_guardians, third_circle_movesets,
  third_circle_mobs: all passed, --retries 0, 0 SCRIPT ERROR. own_clips_only gains his checks: all 16 own clips,
  no stock library on his body, stock names resolve to his clips, the bell on a BoneAttachment3D, and the bell
  clears his skull and hood by 8 cm in every clip in game (nearest 0.182 m, swing).
- In-game takes (guardian_fight, floor 7, zoom 8, the hero hidden, a regroup before each move): ingame/.
  Yaw 0 (k9), +20 and -20 (k9; k11 differs only in knell/drop/choir arms): the bell reads in every move.
  The wrist ropes and belt tassels swing (hero_springs): ingame/ropes_swing_walk.jpg.
- Events: data/guardian_events/bell_ringer.json (guardian_events.py SPEC: hits at HIT, knell 0.42+0.75,
  trap 0.42+0.6; grunts; cast windows; the bell dropped at death from handslot.r). Sounds: guardian_sounds.json
  "bell_ringer" uses existing foley only (heavy kit, bare steps, gd_drop_heavy for the bell); his voice silent,
  the toll ring stays vault_toll in bell_ringer.gd.

## Self-review

One independent reviewer (sheets, silhouettes, in-game and strut images only; checklist a-g). Its flags, checked:

Rejected with numbers (side-view depth reading):
- "bell over the face/hood" in roar f48-111 and trap f13-39, "sweeps through the hood" knell f48-50, "sinks into
  the back of the hood" swing f20-37: bell_gate_b measures the bell to his skull and hood every frame: nearest
  0.214 m (toll), roar 0.66 m, trap 0.61 m, knell 0.61 m, swing 0.26 m. prop_gate: 0 face crossings with the head.
- "bell sinks into the thigh" death f24-60: prop_gate 0 crossings, nearest 14.3 cm; limb gate hand_r>legs clean.
- "bell to the floor" spin f37-41: the bell's lowest point in spin is 0.99 m.
- "hit pop f23->24": the head moves 4 mm a frame there (2.049 -> 2.045 m), no jump; f23/f24 are the last and first
  cells of two sheets.
- "backswings hidden behind his body" (toll/lash/knell f12-45): true at the game camera for those frames; the
  bell is behind him there (the wind-up), and clear of the robe (prop gate 0 crossings).

Fixed before the review (from my own pass of the sheets and the silhouette page): the death lying 0.7 m up on
his rope tails (now flat: chest 7 cm, thigh 0.5 cm off the floor, the tails laid along it); the falling hands in
his thighs (loose arms out wide, limb gate clean); climb/drop feet dragging 13/19 cm (now 0.9/0.7 cm); run
shoulder_back.l cap (32 > 30); knell, drop and choir made distinct (knell a Y with both arms up, drop a deep
landing crouch, choir the left hand up with the bell low).

Accepted as real and NOT fixed in this round (open, for the manager):
- choir: the bell is shaken low at his side, not swung (no wind-up / swing / follow-through of the bell).
- trap f44-83: the bell held up at his side for about 50 frames with no strike; his left arm hangs still by his
  knee meanwhile (check g).
- slam: the bell comes down to knee/shin height (bell lowest 0.33 m), not to the floor.
- silhouettes: slam's lift (f16-38) and knell's hold (f50-71) are close (arm up and back, bell high left);
  the follow-throughs of swing, lash and toll end in a similar low-forward crouch.
- death reads soft: a long fold-over with no impact beat.
- the trap forearm near the hood f44-80 was not measured (the bell gate checks the bell, the limb gate the hands).

## Known (left for the manager)

- Run: the planted heel's speed eases at contact, 6.5 cm off an even treadmill over a 17-frame contact.
- Roar and slam: 1.6-3.8 cm hand-to-body contacts at 1-3 vertices (above).
- Robe fringe speck and the hanging wrist-rope tails in the strut gate (accepted in the brief).
- In game the windup of toll is played at about half speed by the fight (ability windup), so its back swing
  is long and the ring quick; the clip itself is a full swing.
