# inquisitor: gate A round 2, rig b12 (the reviewer's b11 items)

Worktree branch tripo-rigs-inquisitor, commit 391d708 (after 9b11cb9). Not merged. Status: gate A items done except the Godot dark back patch (open, below). b11 files stay for comparison.

Sheets:
- cols/: the b12 gate, all 227 columns.
- weapon/*_b12: the weapon page, the gait page, and inquisitor_brand_read_b11_vs_b12.
- strut/*_b12 and s12_all.txt.
- godot_b12/: Godot PBR pit_shots of b12.
- chain/: the in-game shackle takes.
- closeups/: the cuffs, b11 vs b12.
- ingame/*_b12_*.

## Items
1. **Shackle chain hangs in game (HIGH): PROVEN, plus one fix.** tools/held_chain_take.tscn is a new dev tool.
   - It runs windowed, with the real MobModels dress, arm and HeroSprings live, and the game camera at (-38, 45).
   - It plays the template idle, then walks Walking_A (or runs Running_A at 4.5 m/s) with a gradual turn. A snap turn of more than 50° restarts the springs by design (JUMP_TURN).
   - It reads the chain on Skeleton3D.skeleton_updated, after the springs have run. Bone poses read in _process are the pose before the springs, which is why the b11 headless probe showed nothing, even for Isaac's rosary.
   - Logs are in chain/take12f*_chain_log.txt. The unsprung rest would point the chain 130-172° from straight down. Live:

   | Clip | Drop below the fist | Angle from down | Horizontal |
   |---|---|---|---|
   | Idle | 0.514 m steady | 0.1-0.2° | |
   | Walk | 0.39-0.513 m | 3-11° steady, 38° peak in the turn | 3-25 cm |
   | Run | at least 0.43 m | 7-9°, 23° peak | |

   - Stills: chain/inquisitor_shackle_walk_take_b12.jpg (15 frames: idle then walk), _run_take_b12.jpg and _walk_zoom8_b12.jpg. The links hang and swing; it is not a rod.
   - FIX (from the self-review): on spawn the chain stood up out of the fist (its rest) for about 1 s and showed above the hat in the in-game still.
     - scripts/world/hero_springs.gd now has restart(). When the owner is found, and on a JUMP_TURN, it turns each held chain's root to hang straight down for 5 frames, then resets the springs.
     - The chain is now never above the fist: drop at least +0.056 m at 0.40 s (was -0.29 m, 166° up), and fully down by 0.6 s.
     - Isaac's rosary goes through the same path; held_stow and spring_jumps pass.
2. **Cuff skin wedge: FIXED.** The wedge was the CC0 hand's wrist stub, poking out of the cuff front (ray probe at x ±0.52, z 1.31).
   - A new rig_a FEAT "hand_stub" (len 0.05, from 0.02, shrink 0.85) presses the stub flat inside the sleeve: 441 verts drawn in.
   - closeups/inquisitor_cuffs_b11_vs_b12.jpg: the wedge is gone on both cuffs, and so is the right cuff notch at "up 110 bent" (item 6).
3. **Right-hip dark blot on the cassock back (Godot): CAUSE FOUND.** It was the pit sun's cast shadow of the right fist and brand, not the mesh.
   - With pit_shots --shadows=0, or the sun at -30, it is gone (godot_b12/inquisitor_back_blot_shadow_test_b12.jpg).
   - With the new brand hold it is also gone in the shadowed b12 shots (godot_b12/01-04, rerun at [40]).
   - pit_shots gained --sun=PITCH,YAW, --shadows=0 and --normal_maps=0 for this.
   - See "Still open" for a different patch.
4. **Brand at g_fr20: IMPROVED, marginal.**
   - mob_models inquisitor brand rot changed from [20,0,-25] to [40,0,-25]. I tried 5, 35, 40 and 45 on x, and -15 to -35 on z.
   - At g_front and g_fl20 the head is clear beside him. At g_fr20 it sits at the right sleeve edge instead of over his chest; half overlaps remain (weapon/inquisitor_brand_read_b11_vs_b12.jpg).
   - Turning it further brings it toward the brim, or tips the haft into his body ([45] gave brand-body 0.2 cm in the rest hold of every sheet). [40] gives 2.7 cm.
   - Clearance from head and hat: weapon page at least 49.8 cm, gait page at least 33.9 cm, every gate pose at least 16.2 cm.
5. **Gate B rule: written (below).**
6. **Minors.**
   - Right cuff notch: fixed (item 2).
   - Dark slit at back 25 lo_side (15_upperleg_l_c03): still there, small, medium close-up only. Accepted.
   - Jagged run hems: not addressed; gate B with his own run clip. Strut hems are at most 0.13 m.

## Coordinator rulings applied
- **Sawtooth: Blender-only (accepted).** The Godot stills at hip forward 35, back 25 and knee 60 are godot_b12/00-05 (shadowed). The unshadowed ones are godot_b12/11 (hip fwd 35), 12 (knee 60, also without normal maps) and the shadow-test sheet. The cloth is smooth in Godot.
- **Shackle strut: exempt.** strut/s12_all.txt and inquisitor_strut_b12.jpg show the belt chain at most 0.190 m, the robe at most 0.129 m, the brim at most 0.161 m, so 0 over 25 cm. The 131 rows over 25 cm are all the held shackle, which hangs from the fist (item 1 shows it reads as links).
- **Prop clearance per frame includes the hat and brim for BOTH props.** tools/character_fit/prop_gate.py:
  - HEAD_MIN 0.08 for the inquisitor (env PROP_HEAD_MIN overrides): every prop's "->head" distance (head bone verts, so the hat and brim) must be at least 8 cm in every frame.
  - The shackle chain is hung straight down each frame before measuring (hang_chains, ported from gate_a), and props on their own bones are measured skinned.
  - On the template Walking_A the shackle hangs (lowest z 0.455) and shackle->head is 0.68 m.

## Gate B rules (his own clips)
1. The shackle hand never goes above the shoulder. The gate A poses under 8 cm from head and hat are all left arm forward or raised at 110-160° (shoulderz fwd 120/160: 0.6-0.7 cm; raise 140: 3.3 cm; across 30: 2.9 cm; elbow 130-140: 1.4-2.3 cm; up 110 bent: 6.4 cm; both overhead: 5.5 cm). All idle, gait and weapon poses are clear (shackle at least 18 cm).
2. Both props stay at least 8 cm from the head, hat and brim every frame (prop_gate HEAD_MIN), and the brand never enters the brim cylinder.
3. The brand's ready hold leans the haft near his body: brand-body 0-2 cm only at spine/chest bend back 15, side -15, twist 25, and forearm elbow 90 / roll +80. Clips that bend him back or twist him must open the right arm so the haft clears the robe.
4. The held chain falls from its rest in the first frames after spawn or a JUMP_TURN restart. It now starts hung, but expect about 0.2 s of settle.

## Self-review (section 13: one independent reviewer, given the sheets and the checklist, not my conclusions)
- (a) FLAG, shackle only: the extreme left-arm caps under 8 cm listed in gate B rule 1 (same set the gate reports). The brand is at least 16 cm in every pose. The reviewer also asked about godot_b12/10 (brand shaft near the brim); the gate measures 29 cm there, so it is the camera angle. → gate B rule 1.
- Brand vs body near 0 in the rest hold → [40] gives 2.7 cm; the remaining torso bends → gate B rule 3.
- (b) PASS for holes and wedges: the cuffs are fixed. Minor: a dark capelet fold under the arm at raise 140 up_side (medium close-up), and the back 25 slit (accepted).
- (c) PARTIAL: the belt chain sheets move at fwd 35 and side ±30. The swing-back-25 columns look close to rest (the chain lies against the back). SPRING_DEAD_CHECK passes: 3 sheets, 0 dead. Not visible at z12/z8.
- (d) FLAG:
  - Blender sawtooth at hip fwd 35 / knee 60: ruled Blender-only.
  - Godot: a dark hard-edged patch on the cassock back (godot_b12/05, 12, and the shadow-test sheet). **OPEN**, see below.
  - Godot: the reviewer also saw a dark jagged band on the back of the left sleeve (godot_b12/01). It sits at the cuff fold; I read it as the texture's painted fold, not a mesh fault. Not changed.
- (e) MARGINAL at g_fr20: see item 4.
- (f) PASS after the spawn fix: links hang and swing in the walk and run takes. The hang is long (0.51 m to mid-thigh); that is the prop's chain length, unchanged from b11.
- Other: "shield hidden" lo_side tiles still show the held shackle (the gate hides the shield slot, but the chain is hung on its own; sheet-tool label only). There are max-edge warnings at shoulder raise 140-160 (caps only, not seen at the game camera).
- Other: the reviewer read the brand as being in his left hand in the in-game z8 stills.
  - The game and held_chain_take use the same MobModels dress/arm path, and the takes show the brand in his right fist and the shackle in his left.
  - At z8 with the template idle both props sit low at his sides and read poorly (ingame/inquisitor_ingame_z8_b12_*: rerun with the final hold; the shackle is no longer above the hat).
  - The read at the game camera waits for his own clips (gate B).

## Still open
1. **Godot dark patch on the cassock back** (godot_b12/05 and 12). It is a small dark trapezoid just below the belt on his left at knee 60, visible from behind at medium close-up, not at z8.
   - It stays with shadows off and with normal maps off (godot_b12/12). It is also in b11.
   - It is not in Blender. It is not >8 influences (2 verts only, no weight lost). Posed loop normals there deviate at most 37° from the face normals.
   - Likely a texture/UV-seam or smoothing-group difference in Godot's import. Not found in b12.
2. Brand at g_fr20: a partial overlap remains (item 4).

## Tests (b12 final, --retries 0, 0 SCRIPT ERROR / Parse Error): ALL TESTS PASSED
- Group 1: guardian_tripo, joint_lock, held_stow, skinning, mob_models, guardian_death_props, spring_jumps.
- Group 2: third_circle_floors, _mobs, _guardians, _rain, _movesets, _way.
- Also: SPRING_DEAD_CHECK ok, and the strut test, both above.
