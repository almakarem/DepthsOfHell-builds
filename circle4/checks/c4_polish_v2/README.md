# c4_polish v2 (branch c4-polish of DepthsOfHell)

**Status (2026-12-28 12:2xZ, a new worker took over after the 12:00Z reboot).**

- **Done, on c4-polish (pushed, NOT merged):** the tools (up to c57f5e18, and 969fcd38: the daytime Blender rules) and the
  Circle 4 / Olivier music hook-up.
- **Usury ub3's gates are complete** (12-26 07:05Z; numbers below). gate_diff shows 2 marginal right-wrist "total" lines
  (contract f61-62, 90 deg vs shipped 89; foreclose f76 / f95, a new 85 at the 85 limit). The coordinator accepts them
  **provisionally**: contract f61-62 and foreclose f76 / f95 are to be judged at full size once rendering is allowed.
- **Rendered 12-26, not yet reviewed** (none of these is in this pack yet):
  - the in-game BEFORE takes (s11): Knight and Usury, game and g22 views, two takes each, 1080p Forward+ D3D12 through
    hiddesk, every end check ok, 0 SCRIPT ERROR lines;
  - the B | C | A carry sheets: charge, walk, run, hit, and idle (shipped | NEW idle);
  - the two wrist-total spots above (to crop: contract f61-62, foreclose f76 / f95).
- **Now (daytime, AMSA may be at the PC):** Blender baking and numeric gates only, BelowNormal, started only under 62%
  commit. Next: the Knight's full bake kfull (hit1 + the five attacks + the C carry), then its full gate set (s12g).
- **Held until rendering / Godot is allowed again:** u3_post (ub3 + rig r1 into c4-polish: import, the test groups,
  commit); s13 (kfull into c4-polish, import, tests, commit); the AFTER takes, the extreme-frame stills (~450 px, upper
  body), the in-game crops, the attack and shield-arm sheets against kfull.
- Nothing is merged: these clips go into a merge only after the takes have been opened at full size.

What changed, for the Gilt Knight's mace arm and Madame Usury's arms, and how it was checked. Every gate runs on every
60 fps frame against the shipped clips; "shipped" below always means the clips in the current release.

## Gilt Knight

### His right arm (the mace arm), on its hinge
The shipped clips bend his right elbow the wrong way (inverted) in most of his moves: bash 42 frames, combo 88, leaf 52,
roar 85, charge 40, hit 24, walk and run on every frame. Each attack's right arm is planned again frame by frame (the mace
kept near its shipped path, the elbow on its natural crease, clear of his helm, trunk, legs, shield and pauldrons), and the
carry in walk, run, charge and hit puts the mace on his shoulder (option C).

| clip | the plan | notes |
|---|---|---|
| bash | hb4 | the strike is faster than shipped (9.1 / 9.4 cm a frame at f26, inside the strike to the hit at f30): intentional, AMSA to judge on the take |
| block | hb10, **proposed, AMSA to judge** | a speed wobble at f22-24 (2.94 / 0.46 / 3.46 cm a frame); the guard holds at 47-50 cm over f15-50 |
| combo | hb8 | the three strikes land lower (hit heights 196 -> 182, 215 -> 200, 174 -> 174 cm) and the wind-up's apex moves from f43 to f48; kept only if the take reads clearly better |
| leaf | hb8 | |
| roar | hb8 | the pull-backs ~5 cm deeper; his right arm is carried up to 10.7 cm by the collarbone after the re-key (judge at the game camera) |
| hit | hit1 | the shoulder carry on f0-12 (12 cm a frame against 7-11 on the C reference), then the flinch on its hinge (az -5..40) |
| walk, run, charge | C (mace on the shoulder) | |
| idle | the new idle knobs (look 10, sway 2.5, breath 0.75) | |

The guard carry (option A) was gated as the fallback and fails (the mace passes through his skirt in charge f11 and run f29;
hit's chest and left arm change): it is not used.

### Gates (kfull vs shipped)
Pending: kfull (kbC's attacks and carry + hit1) is baked next, then the full gate set on all 11 clips (abgate, slide, limb, prop, pops, facegate2, curves; gate_diff, sum_diff, clip_diff vs shipped; each attack's arm_r>trunk no worse than shipped).

## Madame Usury

- Rig r1: an underarm gusset closes the gap between the sleeve and the bodice (rig_same: 81 joints, binds and rests equal).
- Signed Contract: the slam hold and the raise move (sway, eyes, the gather before the slam, the rise).
- Death: her left arm turned out so it no longer lies inside her trunk (limb_gate arm_l>trunk 0).
- Her hands: the right wrist turned 5 deg toward the forearm's line in every clip (the shipped hand sits 29 deg off), per clip,
  and per frame on death (where the shipped deviation changes sign); the elbows kept on their hinge (bolts, contract, death,
  hands, swipe), the shoulder within its cap after that (swipe's left arm swivelled up to 66 deg over f30-65: close-ups owed).
- Known close-up-only faults, not fixed: at both shoulders the sleeve and the corset are separate shells with collapsed UVs
  (a flat cap and gaps when the arm turns), in the shipped mesh, unseen at the game camera (her shoulder ~4-6 px at 1080p).
  Minor: an f100 dark notch under the sleeve, an f126 one-frame white speck on the bodice by the elbow.

### Gates (ub3 vs shipped)
Complete (12-26 07:05Z, every 60 fps frame, vs shipped; every script rc 0):

- limb_gate: 0 failing frames on all 12 clips (shipped death: arm_l>trunk on 62 frames, worst 2.9 cm).
- arm audit, death right wrist: 6 frames over the deviation limit, max 26.3 deg (shipped 19 frames, 31.3 deg); total 27.8 (shipped 28.3).
- facegate: 0 frames over 0.02 on every clip. rules: rule1 0, no shoulder over 85, no hanging elbow, on every clip.
- sum_diff PASS (0 failing numbers). clip_diff PASS (133 changed channels).
- gate_diff FAIL on 2 lines, 32 fixed, 111 frame rules that fail in shipped too:
  - WORSE contract r wrist total f61-62: 90 deg vs shipped 89 (limit 85);
  - NEW foreclose r wrist total f76, f95: worst 85 (limit 85).
  Accepted provisionally by the coordinator; judged at full size when rendering is allowed.
- Files on the PC: E:/doh_work/c4_polish/gates/ub3/ (sum.txt, gate_diff.txt, sum_diff.txt, clip_diff.txt); the run's log
  E:/doh_work/c4_polish/drive/drive_laneU3G-1226084352.log.
- **How ub3's sum.txt was put together:** the gate set was stopped between its holds (the co-op rule until 06:00Z) and re-run
  from facegate (GATES_FROM=fg), which writes only the facegate / curves / rules lines. The abgate, slide, limb, prop and pops
  lines (everything before `RC po 0`) were written in by hand with gates.sh's own post-set commands (the same greps, and
  pgsum.py for prop) from those scripts' logs of holds 1-2 (01:32-02:32Z): agf_ub3.log, sl_ub3.log, lg_ub3.log,
  prop_ub3.log, po_ub3.log, each followed by `RC <script> 0`. The logs are kept unchanged beside it in
  gates/ub3/sum_src_holds1-2/ (with md5.txt, the run_order lines and the exact commands in NOTE.txt), so the gate_diff /
  sum_diff verdict traces back to the real runs.

### Usury uf1 (01-01): the two fixes only, installed on c4-polish-nb
The coordinator narrowed her redo to two fixes, rig r1 (the armpit gusset) and death's left arm, both on her SHIPPED clips.
The contract keys, the wrist dev/twist and the hinge passes of ub1-ub3 are left out.
- uf1 = the shipped clips with one arm pass, c4fix out:l:death. Its profile is ub2/ub3's to the line: 0 to f80, eased to 41 deg
  by f101 and held to f156, steps <= 2.93 deg/frame. clip_diff vs shipped: 11 clips SAME; death changes only shoulder.l,
  deltoid.l, pit.l, upperarm.l and upperarm_tw.l.
- Gates vs shipped, every 60 fps frame, every script rc 0: gate_diff PASS (0 new/worse, the 2268 shipped frame-rule fails
  below untouched); sum_diff PASS (death limb 62 -> 0 frames, worst 2.9 -> 0.0 cm; death hand.l peak 7.6 -> 10.0 cm/frame at
  f95, where the turn eases in, as in ub3); clip_diff PASS; arm_r>trunk and arm_l>trunk no worse than shipped on all 12 clips.
- Scroll gate (the Knight's macegate on her scroll): shipped and uf1 are identical. Nothing comes within 25 cm of her head,
  shoulders or face. The only face cover at the game camera is contract from her right side (270): 31.3% at f27
  (f22-33, 51-60, 62), the shipped clip's own.
- Rig r1: rig_same --targets 0 PASS (489 vertices added inside the underarm box, 0 shipped places missing). It still has 2
  primitives with 0 blend-shape targets (shipped: 2 / 0). The gusset adds no primitive, so no primitive lacks a target.
  surfcheck: 0 fails over the tree's 183 character glbs (hers prims=2 surfaces=2).
  Import log: 0 blend-shape lines, 0 ERROR lines.
- Files: E:/doh_work/c4_polish/uf1/c.glb, r1/madame_usury_tripo.glb, gates/uf1/, gates/mg_uf1/, mgcmp/table_us_uf1.txt.
- Not measured by any gate: the gusset closing the gap itself. That waits for the armpit crops (render clearance).

### Usury: the 2268 shipped frame-rule fails at the game camera
These are the lines gate_diff reads as failing in shipped and uf1 alike. The counts are summed frames: contract, foreclose and
hands each fail several rules at once, so a frame can count more than once.

Game camera: iso orthographic, pitch -38, ortho size 17-25 at 1080p (the dungeon's 22). That is about 2 cm per pixel (1.6-2.3):
her hand is ~5 px long, her wrist 2-3 px wide, her shoulder 4-6 px. A fault must move or bend something by more than ~2-4 cm,
or hold for long, to show at all.

Numbers: arm_b's per-frame csv of the shipped clips (gates/ship_us/ab/frames), read by E:/doh_work/c4_polish/vis/vis.py
(out: vis/vis_ship_us.txt). "Hand swing" = how far the middle of the hand moves in one frame because of the az step alone:
0.34 m x sin(flex) x 2 sin(step/2).

**Visible at the game camera: none.** The nearest to it are swipe f32-35 and contract f77 (below), at ~2 px in one frame.

Death az jumps (the ones asked about): not visible.
- Left arm, f35-36 and f40, worst 111 deg. The elbow is straight there: flex 0.2-0.6 deg over f35-40. az is the direction
  the elbow bends, and on a straight arm it has no meaning. It swings -7 -> -135 -> +9 deg over f33-41 while the forearm
  stays on the upper arm's line: hand swing 0.2-0.3 cm per frame, about 0.1 px.
- Right arm, f36 and f42-43, worst 38 deg. The same: flex 0.7-1.2 deg, hand swing 0.3-0.4 cm per frame.
- Both happen while she is falling (the collapse, f30-45). What moves on screen there is her whole body, not the elbow.

Death r wrist dev, f0-18 and f45-91, worst 31 (limit 25): not visible.
- Her hand's rest pose already sits 29 deg off the forearm's line, in every clip (rig baseline). So the fail is 2-6 deg past
  the limit, held steady. The worst is f12-15 (-31), then +25..+26 once she lies still (f45-91).
- 6.3 deg on a 12 cm hand moves the fingertips 1.3 cm: under 1 px. There is no pop: the dev changes sign once, over f18-44,
  while she falls.

The rest, all not visible at the game camera:
- **r wrist dev, every clip (worst 28-29, limit 25, on most frames).** The same rig baseline (rest 29 deg): 3-4 deg past the
  limit, fingertips 0.6-0.8 cm off, under 1 px. Steady, not a pop.
- **r wrist joint (the twist at the wrist skin; limit 30), held clips.** bolts f35-110 (71), contract f9-68,74-182 (97),
  foreclose f4-56,59-114 (94), hands f3-141 (89), hit f2-40 (71), hold f0-144 (74), roar f25-121 (87), run f0-27 (42),
  swipe f2-30,32-65 (90).
  - Her right hand holds the scroll, and the whole forearm roll sits at the wrist instead of along the forearm skin (the
    shipped skin; ub1-ub3's tw pass moved it).
  - What it can show is a twist or pinch of the wrist skin a few cm long, on a wrist 2-3 px wide: close-up only.
  - The hand and the scroll are where the clip puts them either way.
- **r wrist total (the hand's roll vs the lower arm; limit 85), held clips.** contract f18-63,82-85,135-155 (97), foreclose
  f61-67,77-94 (94), hands f52-58 (89), roar f54-56,92-102 (87), swipe f27-28 (90). This is 2-12 deg past the limit: the
  scroll's turn in the clip, not a bent joint. It reads as the scroll held turned, not as a broken wrist.
- **bolts l inverted(a) az, f26-34 (az 91-94, limit 90, at flex 111-113).** The left elbow is bent 1-4 deg past straight-out
  to the side, not backward. Not visible.
- **contract l az jump, f77 (179) and f134-135 (45, 39).** Flex is 0-2 deg (straight arm): hand swing 3.5 cm at f77 (~2 px,
  one frame, at the slam) and 0.7 cm at f134-135.
- **hands l az jump, f47-48 (35, 58).** Flex 1 deg: hand swing 0.4-0.7 cm.
- **swipe l az jump, f32 (32, flex 11): hand swing 3.7 cm; swipe r az jump, f33-35 (38/34/32, flex 7-8): 3.1 / 2.5 / 2.4 cm.**
  These are the largest, about 1.5-2 px in a frame. They sit inside the swipe's strike (the flick at f32, which also has the
  shipped flipscan SNAP), where her hands already move 17-19 cm a frame (hand.l 17.3 at f30, hand.r 19.2 at f32), so the one-frame swing
  is lost in the strike's own motion.
  - If anything of hers shows at the game camera it would be here. It is the shipped clip, unchanged in uf1.
  - ub3's rtime/hinge passes had fixed it, but those passes are out of scope now.
- Outside the 2268 (flipscan, not a frame rule): swipe r SNAP at f32, the scroll hand turning 48.7 deg in one frame
  (the scroll 46.0 deg). It is the strike's flick, at the same frame as the fastest hand. At ~2 cm/px it may read as the
  scroll flicking (direction not checked here). It is the shipped clip, and it stays so in uf1.

## Music
music_circle_4 and music_olivier_1-3 (the files the release already has) are on the branch, so Circle 4 and Olivier no longer
fall back to music_floors. No audio generated.

## Still owed (after AMSA's render clearance)
- In-game BEFORE | AFTER takes at 1080p on Forward+ D3D12 (game and g22 views), half-speed mp4s.
- Stills of every changed clip's extreme frames (~450 px on the upper body), with block f20-26 / f44-52, combo f43 / f48 /
  f66 / f97 / f128, hit f0-12 every frame, Usury's swipe f30-65.
- The B | C | A joint sheets, every frame.

## Usury (a) scroll wrist total twist and (b) 29 deg rest deviation: decision 2027-01-01

Both were our own 12-23 arm-audit items. They were not part of AMSA's rejection, which named only the Knight's idle arm and Usury's contract armpit.
- ub1-ub3 fixed them in part.
- uf1 leaves them as shipped.
- At the game camera (zoom 22, about 2 cm/px at 1080p):
  - (b) moves the fingertips 0.6-1.3 cm, under 1 px, and steady.
  - (a) is the scroll's held roll on a wrist 2-3 px wide.
  - The swipe f29-34 scroll flick differs from ub3's retime by about 2 px on one frame, inside the strike.
- Decision: uf1 stands, by AMSA's bar ("really good, not perfect"). The coordinator will confirm it on the full-size crops.
