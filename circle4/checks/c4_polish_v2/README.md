# c4_polish v2 (branch c4-polish of DepthsOfHell)

**Status (2026-12-26 03:30Z).**

- **Done, on c4-polish (pushed, NOT merged):** the tools (2c99ed9f, e100ce64, d3c61159, 46f3e24e, 43a86ec6) and the Circle 4 /
  Olivier music hook-up.
- **In progress:** Usury's ub3 is baked; its gates are running (aa, ab, flipscan, abgate, slide, limb, prop, pops done;
  facegate, curves, rules and gate_diff / sum_diff / clip_diff to come). The in-game BEFORE takes (s11, game + g22 views,
  D3D12 through hiddesk) started at 02:35Z after the render clearance. Until 06:00Z the merge-critical tests go first and
  no Blender job of mine runs beside a queued or running co-op run, so this round moves slowly until then.
- **Pending, in this order:** u3_post (ub3 + rig r1 into c4-polish: import, the test groups, commit; after the BEFORE takes,
  which read the worktree); the Knight's full bake kfull (hit1 + the five attacks + the C carry) and its full gate set;
  s13 (kfull into c4-polish, import, tests, commit); the AFTER takes, the extreme-frame stills (~450 px, upper body), the
  in-game crops and the B | C | A joint sheets.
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
In progress (numbers so far, every 60 fps frame, vs shipped):

- limb_gate: 0 failing frames on all 12 clips (shipped death: arm_l>trunk on 62 frames, worst 2.9 cm).
- arm audit, death right wrist: 6 frames over the deviation limit, max 26.3 deg (shipped 19 frames, 31.3 deg); total 27.8 (shipped 28.3).
- abgate, slide, prop, pops: run, rc 0; their diffs vs shipped come with gate_diff / sum_diff after the set.
- **How ub3's sum.txt was put together:** the gate set was stopped between its holds (the co-op rule until 06:00Z) and re-run
  from facegate (GATES_FROM=fg), which writes only the facegate / curves / rules lines. The abgate, slide, limb, prop and pops
  lines (everything before `RC po 0`) were written in by hand with gates.sh's own post-set commands (the same greps, and
  pgsum.py for prop) from those scripts' logs of holds 1-2 (04:32-05:32Z+3): agf_ub3.log, sl_ub3.log, lg_ub3.log,
  prop_ub3.log, po_ub3.log, each followed by `RC <script> 0`. The logs are kept unchanged beside it in
  gates/ub3/sum_src_holds1-2/ (with md5.txt, the run_order lines and the exact commands in NOTE.txt), so the gate_diff /
  sum_diff verdict traces back to the real runs.

## Music
music_circle_4 and music_olivier_1-3 (the files the release already has) are on the branch, so Circle 4 and Olivier no longer
fall back to music_floors. No audio generated.

## Still owed (after AMSA's render clearance)
- In-game BEFORE | AFTER takes at 1080p on Forward+ D3D12 (game and g22 views), half-speed mp4s.
- Stills of every changed clip's extreme frames (~450 px on the upper body), with block f20-26 / f44-52, combo f43 / f48 /
  f66 / f97 / f128, hit f0-12 every frame, Usury's swipe f30-65.
- The B | C | A joint sheets, every frame.
