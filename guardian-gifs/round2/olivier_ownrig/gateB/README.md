# Olivier (Guardian, Balance + ledger), gate B: final bake k31

Game: branch tripo-rigs-olivier, commit 6ef0f97c. It holds:
- `assets/characters/guardians/olivier/olivier_clips.glb`, the 16 clips at 60 fps;
- `assets/models/guardian_weapons/olivier_balance.glb`, the Balance with its swinging pans (`held_<clip>` actions from pan_swing.py);
- the generated `olivier_own` maker in tools/character_fit/gmoves_c1.py;
- pan_swing.py and prop_gate.py.

The clips are not wired into gameplay.

## What changed in part 5 (k30 -> k31)
- **Root cause of the Balance in his robe.** aim_prop turned hand.r about the grip, which left a translation of up to 9 cm on hand.r. The clips never key that translation; they key only rotations there. So legs_clear measured a pose that was not the one played and read the pole as clear. It now drops that translation before it measures and after each turn (hand_true). Its robe volume also reads each 5 cm band from the vertices within 2 bands, because the robe's big faces span several bands.
- **Slam.** The left fist is further forward (sd_ly -0.85), which takes the pole off his left thigh.
- **Hook.** The way home gets a solved in-between at 0.93: the Balance leans out and is spun 45 degrees, where before the wrist was slerped. The pans are also damped harder once he is hauled home (pan_swing PS_HK_T 0.7, PS_HK_D 4).

## Gates (every frame; before = k30, after = k31). Full logs: gates_k31.txt, gates_k30_before.txt
| gate | k30 | k31 |
|---|---|---|
| Balance through robe/legs (prop_gate skirt_legs faces): sweep | 248 @ f85 (k28 435 @ f83) | **0** |
| stagger | 0 (k28 88 @ f47) | **0** |
| slam | 57 @ f59, 3 frames (k28 66 @ f58) | **0** |
| hook: Balance in own sleeve (own_forearm faces) | 972 @ f98 (k28 1202 @ f97) | 628 @ f101, not visible at z8 (residuals_3) |
| head clearance (olgate, rule 8 cm) | under8 0 | under8 0; sweep min 43 cm (k30 9.6), hook 14.6 cm |
| floor (FLOOR_TOTAL) | 0 | 0 |
| past-cap (olgate) | slam arm_across.l 2 frames | slam arm_across.l 2 frames (f18-20, 1-5 deg; documented, not nudged) |
| pops: max hand per frame (rule < 0.15 m) | slam 0.124 | slam 0.107, hook 0.103, death 0.103; hips max 0.065 (death f130) |
| death ledger vs legs | 0 | 0 |
| phase skirt | 0 | 0 |
| strut4 planks/rods | 0 | 0 (all 1572 fails are wing-primary tip runs, see below) |
| silhouettes: top pair IoU (flag > 0.85) | 0.849 | 0.849 (idle f0 ~ walk f20); keys: most alike 0.847, none > 0.9 |
| limb (pair,frame) | 2878 | 2873. This is the rest pose's own overlaps (arm_l>trunk 5 cm, wing>head 2 cm), present in every clip from f0 |
| foot slide | walk 3.8 cm (loop stride), attacks <= 0.2 cm, slam r 7.1 cm (planted step) | unchanged |
| pan_swing (pan_swing_k31.txt) | | chain length error 0.0000 in every clip; pans never under the floor |
| Godot 4.7.2 import + 10 groups* | 423 ok | **423 ok, ALL TESTS PASSED, 0 SCRIPT ERROR / Parse Error** (godot_tests_k31.log) |

\*guardian_tripo, joint_lock, held_stow, pan_springs, skinning, mob_models, guardian_death_props, own_clips_only, clip_events, spring_jumps. Run with glock and --retries 0.

### Strut
strut4 shows 0 real planks or rods in every wing set, hair and robe. All 1572 fails are feather-tip runs on the wing primaries:
- lower wings: 1540, max 0.337 (judgement f54, sweep f36);
- upper wings: 32.

The lower-wing primaries run 0.317 even in idle. Gate A accepted those long primaries, so this is the rig's own feather length, not a pose fault.

## Residuals (accepted; each has a game-camera zoom-8 crop in residuals/)
The independent reviewer judged every row "NO: not visible at zoom 8".

| clip / frame | what prop_gate measures (faces crossing) | crop |
|---|---|---|
| ledger f13 / f0 / f124 | open book through the writing arm 705; book over own left cuff 684; quill in own cuff 190 | residuals_1 |
| tithe f61 (also f0 like ledger) | quill in own cuff 310 | residuals_1 |
| slam f20 / f28 / f8 | two-handed grip: pole in left hand 468, left cuff 226, own cuff 329 | residuals_1 |
| slam f67 | belt ledger under the lower wing feathers 82 | residuals_1 |
| coins f88, hit f12, interest f69, judgement f174, phase f62, death f6, stagger f37, sweep f15 | Balance in its own sleeve cuff 102-349 | residuals_2/3 |
| judgement f105, hook f42, sweep f82 | Balance behind wing feathers 277 / 128 / 145 | residuals_2/3 |
| stagger f84 | pole by the left fist and ledger 77 | residuals_3 |
| hook f101 | the way home: pan chains by the sleeve 628, pan by the chest 84 | residuals_3 |
| every clip f0 | left forearm vs the front hair lock, 4-5 faces | residuals_3 |

## Independent review (subagent; given only the sheets, crops and checklist)
- **HIGH: none left.** It first flagged a slam ledger pop from arm to hip, then withdrew it: the book is on the belt from f0 to f120 (it rides the belt for the whole slam clip).
- **MEDIUM, kept and documented:**
  - Slam f24-66: both hands are on the pole but the fingers read open, a weak two-handed grip. This is the accepted slam grip contact.
  - Hook f48-54: the pole butt shows beside his head at the thrust. olgate head clearance is 14.6 cm (rule 8 cm), so it passes behind the head.
  - Hook f72-96: a pan sits against the shoulder and sleeve on the way home. It is clear by f101 and not visible at zoom 8.
  - Slam f72-108: the pole end runs toward the robe front in recovery. prop_gate measures 0 skirt crossings in slam.
- **LOW:** the belt ledger has no visible strap; the chains swing in front of the chest in stagger; the wings flatten in the slam.
- **Verdict:** sweep and stagger pass; hook is close; slam has no pop; residuals signed off.

## Limits (for wiring)
- **Tithe and phase:** the ledger's snap-shut (tithe) and its slam (phase) cannot swap open/closed mid-clip. Both need a timed ledger swap when wired.
- **Slam:** the ledger moves arm -> belt at clip start and back at clip end, as a clip-wide held swap. Expect a jump inside the blend from idle; watch it once in game.
- **GuardianClips path:** slides of the Balance through the fist (sweep choke, hook, slam) are keyed on handslot.r. In the GuardianClips path they show as the pole sliding through the closed fist.

## Pages
- cs/: every 6th frame of all 16 clips at game zoom 12, zoom 8 and a close-up.
- silhouettes.jpg / siliou.txt: the silhouette IoU page.
- residuals/: the crops above.
- gates_k31.txt: olgate, prop_gate, strut4, slide, limb, pops and keys.
- pan_swing_k31.txt: the pan swing table.
