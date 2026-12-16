# Talitha (T): review package

- Branch: `tripo-chars-talitha`. Rig b21, clips c14 (commit aba9f97f; c14 = c13 with the hug re-keyed), shipped to `assets/characters/npc/talitha/`:
  - `talitha.glb`: the body, no animations;
  - `talitha_clips.glb`: clips named `talitha_<name>`.
- own_scale is 0.5319, so she stands 1.25 m tall in game.
- All clips run at 60 fps and are eased.

## Clips
| clip | kind | ground speed |
|---|---|---|
| talitha_idle | loop | 0 |
| talitha_walk | loop (c13: arms swing from the shoulder) | 0.873 rig u/s = **0.464 m/s** |
| talitha_run | loop (c13: flight phase, long strides, arms pumping) | 5.14 rig u/s = **2.734 m/s** |
| talitha_sneak | loop (crouched creep) | 0.411 rig u/s = **0.219 m/s** |
| talitha_scared | loop (c13: shrinks back, leaning away, both hands up palms out, glancing about) | 0 |
| talitha_cower | loop (crouched, hands over the back of her head) | 0 |
| talitha_draw | loop (c13: chalk hand at face height and above, big sweeping strokes, the other arm reached out on the wall) | 0 |
| talitha_cry | loop (face in her hands, sobbing) | 0 |
| talitha_idle_a / _b / _c | fidgets (ribbon / shoulder swing / wrings hands) | 0 |
| talitha_talk_a (c13: gestures at chest height), talitha_talk_b, talitha_plead, talitha_offer | one-shots | 0 |
| talitha_repel, talitha_hit | one-shots | 0 |
| talitha_faint (= talitha_death) | one-shot, collapses to the floor | 0 |
| talitha_getup | one-shot, from lying to standing | 0 |
| talitha_pickup | one-shot: kneels, picks something up, rises | 0 |
| talitha_kneel | one-shot, ends kneeling | 0 |
| talitha_look | one-shot | 0 |
| talitha_hug | one-shot (c13: arms forward and up round a grown-up's waist, hands round their back, face against them) | 0 |
| talitha_turn | one-shot, 180 degrees in four quarter steps | 0 (slide 0.7 cm total) |

## What is here
- `gateA/`: gate A on rig b21, every bone through its range. Each page shows the front, back, side and game-camera views.
- `gateB/`: one sheet per clip, 6 frames spread across the clip, in front, side, back and game views.
- `closeups/`:
  - `<Clip>.jpg`: each clip's extreme arm and shoulder frames. Views:
    - gface (game pitch, facing her);
    - gfl and gfr (game pitch, turned 45 degrees each way);
    - side.
  - `knees.jpg`: the kneel, crouch and get-up knees.
  - `audit/`: the mesh audit (handoff/tools/mesh_audit) on b21 and the shipped clips.
  - `review_flag_*` / `review_fix_*`: the independent reviewer's main flag (b20) and its fix (b21).
- `ingame/`: Godot roster takes of the shipped c13 clips (run 4). The c12 takes are in `ingame/old/`.
  - Command: `--scenario=roster --mobs=npc:talitha --own-scale=0.5319 --npc-anim=talitha_<clip> --zoom=12|8`.
  - All 25 clips at zoom 8 (death is the faint), plus idle, walk, talk_a and run at zoom 12.
  - `hug_pair22_z8`, `hug_pair22q_z8`: the c14 hug with Ruth's re-keyed ruth_hug (tripo-chars-ruth 7713b486, own_scale 0.7234). Talitha's root is 0.22 m in front of Ruth's, facing her, side on and three-quarter. Uses the new roster flags `--mobs=npc:talitha,npc:ruth --own-scale=0.5319,0.7234 --npc-anim=talitha_hug,ruth_hug --npc-at=R:U,R:U --npc-yaw=D,D`. The 3/4 take reads best: her arms round Ruth's waist, Ruth's round her shoulders.
  - `hug_side28 / side36 / back / front`: the earlier c13 hug with Ruth's d2197fa6 hug, at wider spacings (side28 reads; side36 is too far apart).
  - `faint_mid / _left / _right`: the faint in three open spots (`--npc-at`), turned side on (`--npc-yaw=90`).
  - Each take has a full frame, a 2x crop around her, and a cropped mp4. The room is random per run; walk_z12, scared_z8 and cry_z8 were retaken moved to an open spot.
  - The first ~8 frames of each mp4 show her in the rest (T) pose: see Checks.

## Checks
- **Gate B on c13, every clip:**
  - past caps 0;
  - forearm-roll fails 0, flips 0, hand snaps 0;
  - wrist side ≤ 25.1, flex ≤ 26.2, roll ≤ 14.8.
- **Feet:**
  - Walk slide spread 0.017 / 0.008. Run: steady 5.14 through the stance, but the toe slows over the last 2 frames of toe-off (spread 1.4 / 1.8 u/s, about 2 cm of slip at game scale).
  - Run flight: both feet off the floor in 9 of 31 frames.
  - Kneel, Pickup and Getup slide ≤ 0.14 cm per frame.
- **Godot:**
  - The import is clean.
  - SCRIPT ERROR / Parse Error / "couldn't resolve track" = 0 over the import and all 34 run-4 take logs, the run-5 import and its 5 take logs.
  - The bone probe (tools/mob_tripo/npc_probe.gd plus npc_probe_blend.py) finds the Godot and Blender rests equal. Every clip sampled at 7 times: worst 1.5 cm / 2.4 degrees (run, between keys); all other clips under 0.5 cm / 1.9 degrees.
- **Independent review:**
  - Flagged: shoulder "horns" when she bent forward. Cause: hips weight on her shoulder tops. Fixed in b21; gate A spine/chest bend stretch went from 29-35 to 2-5.
  - Flagged: hug read as hands on her belly. Fixed: arms wider and higher.
  - Flagged: draw was too low and too small. Fixed: shoulder height, wider strokes.
- **Final check (Fable) fixes in c13:**
  - Run read as a walk with frozen arms: duty 0.34 (a flight phase), stride 0.64 U, knees up, bob 0.045. The arms are driven by swing angle (about 23 degrees behind her side to 43 in front, elbow 70 to 94) because the old hand targets were pushed forward by the shoulder-back cap and the swing flattened out.
  - Walk arms swing from the shoulder the same way (gentler: elbow 12 to 34).
  - Hug (c14, commit aba9f97f): arms forward and up, hands closed round the partner. It was re-keyed to Ruth's pair staging (tripo-chars-ruth 7713b486: Talitha's root 0.22 m in front of Ruth's, facing her): each hand 5 cm further forward, 4 cm in and 8 cm up, so they clasp behind Ruth's back. Final pose at game scale: hands 0.97-0.99 m above the floor (Ruth's waist is 0.95-1.0 m), 0.28 m in front of Talitha's chest, 0.17-0.18 m apart. Her head (0.96 m) comes to Ruth's waist. Gate B: clean, wrist flex 23.9, side 18.3.
  - Draw: hand at face height and above, strokes about 3x larger, the left arm reached out.
  - Talk_a: gestures raised to chest height.
  - Scared vs Plead: scared leans back with both palms out; plead leans in, hands clasped under her chin.
  - Faint end: the legs are on the floor (body lowered 0.14 rig, thighs 4 degrees down, feet pointed). The dress flare goes into the floor, which hides it.
- **The T-pose at the start of each take:** it comes from how the model is set up, and is not part of the clips. `CharacterModel.setup` calls `anim.play(base_anim)` with the raw name `"Idle"`. Her player has only `talitha_*` clips, so nothing plays and the skeleton stays at rest. The roster then calls `loop(talitha_<clip>)`, which blends in from that rest pose over 0.25 s (`OWN_BLEND_LOOP`). The game would show the same if a keeper NPC on her own model spawned on screen before its first loop, or if no alias maps `Idle` to `talitha_idle`. Fix (not on this branch; it is shared code): have setup play `clip(base_anim)`, or blend 0 when nothing is playing yet.


## Known minors
- The dress hem dips 3-4 cm into the floor while she kneels (Kneel, Pickup).
- During the Getup push the hem goes up to 10 cm under the floor; the floor hides it.
- Getup starts from the lowered faint end, so its toes start 2 cm under the floor for the first frames.
- Run toe-off: about 2 cm of slip in the last 2 stance frames.
- In Hit and Idle_A the sleeve pokes through the shawl edge for a few frames. It is barely visible at the game camera.
- Sneak: 3 mm toe jitter at landing.
