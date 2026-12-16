# Ruth (character R): review package, 2026-12-16 (worker chars_r), round 3 (k14)

## Round 4: Ajvar holds her back, human (k15 + AJ_Embrace, game branch tripo-chars-ruth 7b9a68b2)
- New Ajvar story clip **AJ_Embrace** (4 s loop) in its own file, assets/characters/ajvar/ajvar_story.glb
  (tools/character_fit/ajvar_story.py), loaded by HeroStoryClips from Player.dress. His combat clips in ajvar.glb
  are untouched. His arms go over Ruth's and round her back, the right hand high and the left lower, and his
  cheek is bowed onto her head. Staging: his root 0.36 m in front of hers, facing, both loops started together.
- Gate B on AJ_Embrace (gateB/gateb_AJ_Embrace.json): wrist flex 19.8, side 20.5, roll 0. There are no hand
  snaps, roll fails or flips. Feet slide 2.5 / 3.3 cm per loop, the same as his own AJ_Idle (2.3 / 3.1).
- Contact (closeups/cu_AJ_Embrace_pair_*.jpg, depth list in cu_AJ_Embrace_pair_depth.txt): heads and hands are
  clear. What still crosses is cloth bulk: his sleeves go into her shoulder cape, and her arms go into his coat
  sides by up to 8 cm. It is not visible at the game camera.
- ruth_embrace re-keyed for him (lean 3, arms lower and wider, hands on his flanks), so her head no longer goes
  into his chest. Ruth's clips are k15; the other 19 are identical to k14 (gateB/gateb_k15.json, all zero).
  The Godot probe gives ruth_embrace 0.2 cm / 0.18 deg (probe/probe_cmp_k15.json).
- **Human look**: Player.human_look(model, on) swaps his colour map for ajvar_human_Color.png. In that map the
  horn texels are cut with alpha scissor and their roots are painted the hair's black
  (tools/character_fit/ajvar_human.py). See closeups/cu_ajvar_horned_head.jpg and cu_ajvar_human_head.jpg, and
  showcase/ingame_hero_horned_vs_human_*.jpg. The prologue and memory scenes do not call it yet; the fix is in
  showcase/story_human_look.diff.
- In-game takes at y0 and ±35, with Ajvar human on AJ_Embrace: showcase/ingame_ajvar_*. The showcase mp4's last
  three segments are these takes (106 s).

## Round 3: the hugs staged with their partners (k14, game branch tripo-chars-ruth 7713b486)

- **ruth_hug, re-keyed onto Talitha.** The old hug held the arms at Ruth's ribs. Staged with Talitha's shipped body (origin/tripo-chars-talitha c5364abc, own_scale 0.5319, talitha_hug), Ruth's hands landed on the child's head. Now she bends over the child (lean 22, a little knee give). Her arms go round Talitha's shoulders, the hands crossed on her shoulder blades, her cheek bowed onto the child's head. Staging: Talitha's root **0.22 m** in front of Ruth's, the two facing.
- **ruth_embrace (new loop, 4 s), for Ajvar.** Ajvar (the hero model, assets/characters/ajvar/ajvar.glb at 1.15, about 2 m) is too tall for the child hug. Ruth stands into him, her arms round his middle under his arms, her hands on his back, her cheek on his chest. Staging: Ajvar's root **0.36 m** in front of Ruth's, facing her, Ajvar on his Idle.
- **Contact (Blender, `tools/character_fit/pair_frames.py`, game metres):**
  - Ruth's fingertips are on Talitha's back at her shoulder-blade height, within 2 cm.
  - Talitha's hands are at Ruth's flanks, 1-7 cm short of her back, at 0.84-0.89 m. Ruth's waist is 0.95-1.0 m.
  - Ruth's hands are on Ajvar's back corners.
- **Godot (roster):** `showcase/ingame_pair_hug_y*.jpg` and `ingame_ajvar_y*.jpg`, each at y0 and +/-35. Files ending `_x3` are 3x crops; files ending `_full` are the frame.
- **Blender stills:** `showcase/blender_pair_hug.jpg`, `blender_pair_ajvar.jpg` (gface, gfl, gfr, gback, side at frames 40/120/200).
- **Showcase:** `showcase/ruth_showcase.mp4` (100 s, 1280x720, 30 fps). It shows every ruth_* clip at the game camera, zoom 8, titled, about 4 s each; walk and run travel. Then the Talitha hug (y0, -35) and the Ajvar embrace (y0, 35). `showcase/ruth_showcase_sheet.jpg` is its contact sheet.
- **Checks:**
  - Gate B on k14 (`gateB/gateb_k14.json`, `table.md`): all zero.
  - Embrace: shoulder raise 71 at most; the sleeve shows through the cape shoulder in close-up (the known minor).
  - Probe k14: every clip within 0.92 cm / 1.0 deg, except turn's toe (unchanged).
  - Godot logs: 0 errors.

## Round 2: fixes for the final-check FAIL (k13 shipped)

- **Cross / argue (folded arms)**: the forearms now lie folded against the lower ribs, each hand tucked round the other upper arm, fingers curled (the left hand under the right elbow). Gate A for the deeper fold was proven on its own gate B (arm_across up to 26, cap 28). Evidence: `closeups/cu_Cross.jpg`, `cu_Argue.jpg`, `ingame/take_cross_z8_y0.jpg`, `take_cross_z8_y45.jpg` (3/4).
- **Kneel**: she now sits back onto her heels (hips 0.40 back), knees narrower (0.75), shins turned in under the skirt, and the cloak's back swing capped at 4 deg. Settled pose at the game camera and both 3/4 views shows no leg outside the skirt (`closeups/cu_Kneel_knees.jpg` gface/gfl/gfr, frames 120 and 264; `ingame/take_kneel_z8_y-45.jpg`, `_y45_r2`, `_z12_y45_r2`, `_z12_y-45_r2`). Caps: knee 160, hip_forward 70.
- **Takes showing idle (root cause)**: `Npc._process` played the `<id>_idle_*` fidgets whenever the model was not busy, whatever loop was set, so every story loop (and the take's --npc-anim) dropped to standing + Idle_A after 3-13 s. Fixed in `scripts/world/npc.gd`: fidgets only while the base loop is the stance idle. Walk/run were also on the spot (treadmill clips): the roster now has `--npc-move=<m/s>` (walks her to and fro) and `--npc-yaw=<deg>` (3/4 views). All takes retaken on k13; no take shows a fidget (`ingame/take_<clip>_z<zoom>_y<yaw>.jpg`).
- **Hold vs comfort**: hold = right arm low and out to her side, hand closed round a small hand, head turned down to the child, joined hands swinging (5 s). Comfort = a child in front of her: right hand strokes its head at her lower-chest height, one slow 2.6 s stroke from brow to crown and a lifted return, the left hand on its shoulder, bowed over it (4 s). `closeups/cu_Hold.jpg`, `cu_Comfort.jpg`, `ingame/take_hold_z8_y0.jpg`, `take_comfort_z8_y0.jpg`, `take_comfort_z8_y-45.jpg`.
- **Idle_A elbow tear (minor)**: the braid touch sits lower on the braid (elbow bend now 98 at most); the tear is gone at the game views (`closeups/cu_elbows_l.jpg` row 2). Cry sleeve/cape and the green flecks were not cheap: still minors.
- Gate B on k13 (`gateB/gateb_k13.json`, `table.md`): 0 past caps, 0 roll-rule fails, 0 flips, 0 hand snaps; wrists inside 40/25/30. Probe (`probe/probe_cmp_k13.json`): every clip within 0.9 cm / 1.0 deg except ruth_turn's toe (as before).

The text below is round 1 (k12); where it differs, round 2 above wins.

Game repo: branch `tripo-chars-ruth`, see "Commits" below. Shipped files: `assets/characters/npc/ruth/ruth.glb` (body b8) and `ruth_clips.glb` (clips k12, 19 clips, 60 fps).
Roster hook: `--scenario=roster --mobs=npc:ruth --own-scale=0.7234 --npc-anim=ruth_<clip> --zoom=8|12`.

## Clips (`ruth_<name>` in ruth_clips.glb)

| clip | kind | length | what |
|---|---|---|---|
| ruth_idle | loop | 6 s | stance, breathing |
| ruth_idle_a, ruth_idle_b | fidgets | 3.4 s, 4 s | a hair touch; a second fidget |
| ruth_walk | loop | 1.2 s | 0.688 rig u/s = 0.50 m/s at own_scale 0.7234 |
| ruth_run | loop | 0.72 s | 1.932 rig u/s = 1.40 m/s |
| ruth_talk_a, ruth_talk_b | one-shot | 3.6 s, 3.8 s | talking gestures |
| ruth_ribbon | loop | 5 s | (was "hold" before this round) hands playing with a ribbon at the waist |
| ruth_look | one-shot | 5 s | looks round, left and up, then right |
| ruth_kneel | one-shot, ends kneeling | 4.4 s | down on both knees, hands folded in her lap; hold the last frame. She ends ~29 cm forward of her start (knees forward of the feet) |
| ruth_hug | loop | 4 s | arms wrapped round a child at her ribs, rocking |
| ruth_cry | loop | 4 s | bowed deep, face in her hands, shoulders sobbing |
| ruth_turn | one-shot | 1.7 s | 180 deg in place to her left, the root turns: turn the node by 180 deg when it ends |
| ruth_argue | one-shot | 4 s | arms crossed, a sharp right-arm fling ("No!"), crossed again, rest |
| ruth_cross | loop | 6 s | arms crossed, weight foot to foot, a finger tapping |
| ruth_hold | loop | 5 s | holds a child's hand, reached ahead to her right |
| ruth_tend | loop | 4 s | stirring at a waist-height table (no pot prop) |
| ruth_cradle | loop | 4 s | cradling a baby (no prop), rocking |
| ruth_comfort | loop | 3 s | stroking a child's head at her hip |

Wiring (in this branch): `GuardianClips.LOOPED` now also lists hug, cry, cross, hold, tend, cradle, comfort, ribbon; a story NPC with its own `<id>_run` gets Running_A/B aliased to it (Guardians unchanged). The roster hook forces every clip to loop, so one-shots (kneel, turn, argue, look, talk) restart in the takes; that snap is the hook, not the clip. Entry: `tools/mob_tripo/entries/r.json` (story list, looped list, end poses, speeds).

## What was checked

- **Open item 1, black chips** (rig_a joint subdivision): body b8 built without it. Gate A arms/shoulders on b8 (`gateA/b8_*`, `b8_arms_report.json`): stretch equal to or better than b7 on every pose, the bodice clean. Shipped.
- **Open item 2, cloak sawtooth** (Blender walk/run back): judged in Godot as asked. The in-game takes (turn shows her back at the game camera, `ingame/take_turn_z8.jpg`) show a smooth cloak. Not visible in game; closed.
- **Story directions, gate A** (`gateA/story_arms.jpg`, `story_kneel_final.jpg`): arms crossed, cradle, tend, comfort clean; hug clean to shoulder raise ~45 (at 56 the sleeve goes through the cape), face-in-hands at raise 49 showed cape/sleeve shards, so cry is bowed deep (raise now 22). One-knee kneel tore the cloak (rejected); the double kneel is shipped with the cloak drive's back swing capped (back_max 12) and the cape springs laid 8/18 deg over the heels.
- **Gate B, every 60 fps frame of every clip** (`gateB/gateb_k12.json`, `table.md`): 0 past caps (story clips against their own caps, `clip_caps.json`: kneel knee 115 / shin_back 110 / hip_forward 50; hug and cradle arm_across 16 and 9; cross and argue arm_across 24, all inside what gate A proved), 0 elbow roll-rule fails, 0 roll flips, 0 hand snaps, wrists within flex 40 / side 25 / roll 30 (worst: talk_a flex 30.2, tend side 22.7, argue roll 25.3). Feet: 0 slide in every standing clip; kneel 0.82 cm/frame during the toe tuck and settle.
- **Sheets**: `gateB/gb_<Clip>.jpg` (front, side, back, game, gfl, gfr over each clip), `closeups/cu_<Clip>.jpg` (each clip's extreme frames: shoulders, arms, armpits, hands; front, gface, gfl, gfr, lside, side), `closeups/cu_elbows_l/r.jpg`, `closeups/cu_Kneel_knees.jpg`.
- **Godot**: import, and every log of the import, probe and 29 takes grepped for SCRIPT ERROR / Parse Error / "couldn't resolve track": 0.
- **Section 20 in-game bone probe** (`tools/character_fit/npc_probe.tscn` + `npc_probe_cmp.py`; `probe/probe_cmp_k12.json`, on the shipped k12): every clip retargeted by RigClips.retarget exactly as the game does, sampled at 0, 1/4, 1/2, 3/4 and the end, against Blender's reading of the same shipped files. All clips within 0.7 cm and 1.0 deg on every limb segment, except ruth_turn's right toe (8.9 cm / 27 deg at 1.25 s): the toe bone twists ~40 deg in 3 frames there as the foot pivots, and Godot's linear and Blender's curve interpolation part between the sparse exported keys over that snap. It is the boot tip under the hem; not visible at the game camera.
- **In-game takes** (`ingame/take_<clip>_z<zoom>.jpg`, crops of the real game at zoom 8 and 12; frozen-frame guard: every take changes frame to frame): idle, walk, talk_a, kneel, hug, cry at zoom 12 and 8; turn, argue, cross, tend, cradle, comfort, hold, look at zoom 8.
- **Mesh audit** (`mesh_audit/`, handoff/tools/mesh_audit/audit.py, gid ruth, against raw R_ruth.glb): no lost limb or island (raw removed 391 cm2 in all, the hands and small cut clusters); the sleeves are single-surface Tripo cloth, so their sections are open by nature.

## Self-review and the independent review

Self-review (section 13) found and fixed: cry at raise 44 pushed the sleeves through the cape (now bowed deep, raise 22); hold reached down beside her (now reaches ahead); the in-game probe first ran as a bare `--script` and read the rest pose (the game's autoloads were missing), now a scene.
The independent reviewer (sheets only) flagged, and what was done:
- Hug read as hands clasped at the belly, and looked like cradle: fixed (arms wrapped higher round the child; arm_across cap 16, inside the 24 proven).
- Crossed arms (cross, argue) read as hands held out over a table: improved (forearms closer under the breast, fingers curled; reads crossed from the front; at the game camera the top hand's fingers still show past the arm).
- Kneel arms hung dead: fixed (hands folded in her lap).
- Cry sleeve shards / cape patches: the reviewer saw the old cry in two sheets; the shipped cry (raise 22) has none at the game camera (`closeups/cu_Cry.jpg`, `ingame/take_cry_z8.jpg`).
- Idle_A hair-touch elbow tear and look being near idle: kept, listed below.

## Known minors

- Sleeve hem breaks into shards and the cuff shows small black notches at elbow bends past ~90 deg (idle_a hair touch frames 58-117 shows it at the game camera; talk_b, argue, cradle in close-up). The Tripo sleeve is a single open surface.
- Armpit opens at shoulder raise >= 90 (no clip goes there).
- The sleeve shows through the cape at forward raise past ~50 and at chest bend/twist 25 (green flecks on the cape shoulder in tend/hug close-ups).
- No props: no ribbon, child, baby or pot. Hug, hold, comfort and cradle are mimed.
- Kneel: the toes tuck and settle with 0.82 cm/frame slide (8 cm in all), the toe tips touch 0.9 cm below the floor, she ends ~29 cm forward; from behind the boot soles show past the cloak hem.
- Run: speed spread 0.64/0.70 between the feet (about 1.1 cm/frame).
- Look is subtle (head and chest turns, arms easy): close to idle at zoom 12.
- Turn: right toe twist snap (see the probe); cloak swings with the turn.
- Cross/argue: the top hand's fingers show past the forearm at the game camera.

## Commits (game repo, branch tripo-chars-ruth)

- 821d6b39 story clips (first set); 851f855f ship b8 + k11, probe tools, wiring; 428a1b0c review fixes, shipped k12 (head).
