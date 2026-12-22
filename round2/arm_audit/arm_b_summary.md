# Arm audit phase 1 (read-only), worker arm_b, 2026-12-23

Guardians: isaac, lazarus, lazarus_chained, lilith, lucia, malakar, olivier, ravus (arm_a has the other nine).
Source: origin/tripo-rigs ec8a6c43, the shipped `<id>_clips.glb` + `<id>_tripo.glb`. Every clip, both arms, every 60 fps frame.
Calibration: gideon_hoh reproduces wj2 exactly (joint 28 / total 80; groundstorm 73 exempt frames) and elbow_gate (catch r wrapb 18, PASS).
Per-Guardian detail: `<id>/README.md` (table, renders, fix plan). Tools: handoff/tools/arm_audit/arm_b/.

## Verdicts

| Guardian | failing clip-arms | verdict | worst offenders |
|---|---|---|---|
| ravus | 8/34 | **VISIBLE** (borderline) | cuts R hand turns 88 deg in 1 frame (0.65 s): the sabre flips at the game camera; gallows R elbow hyperextended 64 deg (az 180) for 0.7 s, hidden by the coat at the game camera |
| lucia | 15/32 | MINOR | inverted elbows: starfall R 100 frames (az 178), eclipse R 71, dive R 38 + 58 deg/frame pop; kneel/standup R wrist total 159-162 |
| malakar | 21/32 | MINOR | L hand on the haft snaps 56/48/56 deg/frame (block/chop/sweep); R total 104 (sweep) |
| isaac | 8/28 | MINOR | R total 140 (roar), 131 (sermon); roar R wrap 72 over idle at flex 116 |
| olivier | 23/46 | MINOR | R deviation 46 (audit/garnish/hook/twinpans/wings), L slam total 102 |
| lazarus | 36/36 | MINOR + exemption candidate | L shield grip total 133-165 in every clip (authored); after the idle re-baseline the hand is open off the handle in emerge/graves/rise/roar; chop R inverted az 126 |
| lazarus_chained | 36/36 | MINOR + exemption candidate | same; open hand off the handle in cross/emerge/rise/roar/sealbreak; cross R inverted az 112 |
| lilith | 26/32 | MINOR | forearm_tw unkeyed: staff R total 88-92 (pyre/roar/skycurse/twigs), 34-36 baseline |

## Ranked phase-2 fix list (VISIBLE first, then MINOR, most visible first) with rough time

1. **Ravus** (VISIBLE), ~4 h. cuts R: hand regrip (k19-style), turn spread over 3+ frames (<=30/frame), grip closed. gallows/cuts/mist R: elbow re-key with upper-arm roll. forearm_twist pass for the 86-95 totals. Mesh: real cuff loss is only 14 cm2 L / 34 cm2 R at 25 mm (117/212 at 15 mm was mostly remesh shift); restore only if it shows in close-up.
2. **Lucia**, ~6 h. Elbow re-key with upper-arm roll (starfall, eclipse, dive first; then kneel, standup, feathers, shard, run; both arms). Hand regrip kneel/standup/feathers; deviation lance/constellation. Mesh (queued): armpit/inner-breastplate backing in the breastplate tone; restore the L forearm slivers inside the gauntlet (352 cm2).
3. **Malakar**, ~2.5 h. L hand regrip on the haft in block/chop/sweep (<=30/frame in strike windows); forearm_twist pass R (sweep/roar/march).
4. **Isaac**, ~2 h. forearm_twist pass R (roar/sermon/ray/pages) and L brimstone; small deviation re-key in the attacks.
5. **Olivier**, ~3 h. Hand re-key of the R deviation in ~10 clips; L slam/interest small re-key; ledger R twist pass.
6. **Lazarus**, ~2 h. Exemption note (below); L hand regrip in emerge/graves/rise/roar; optional chop R upper-arm roll.
7. **Lazarus chained**, ~2 h. Exemption note; L hand regrip in cross/emerge/rise/roar/sealbreak; optional cross R upper-arm roll.
8. **Lilith**, ~2 h. forearm_twist pass (key forearm_tw.<s> to ~60% of the hand roll in every clip), then re-key what is left in pyre/roar/skycurse/twigs R.

Total about 23 worker-hours including gates and before/after renders. Phase 1 stays read-only: nothing was re-keyed.

## Proposed exemption text (for guardian_lessons, next to the HoH groundstorm one; coordinator to add)

> Lazarus and Lazarus chained, L shield hand (radius rigs, rigid-bone skeletons): the shield grip is authored rolled (idle total about -136, joint about -56 / -61). Rule 19 for this hand is measured against the idle grip: |total - idle| <= 85; the joint roll may exceed 30 over idle while the hand stays a closed fist on the handle (checked by eye up to 76 over idle: Lazarus toss f49, chained brand f38, both natural, the shield hides the hand at the game camera). Not exempt: frames where the hand opens or rolls off the handle (Lazarus emerge/graves/rise/roar, chained cross/emerge/rise/roar/sealbreak), which are re-key items. arm_b, 2026-12-23.

## Other findings

- gideon_hoh L shield arm fails rule 19 in rapture (71 frames, total up to 112 at 2.00 s, joint 39, dev 31.7) and shieldthrow (1 frame, joint 32); wj2 only checks the right arm. R arm CLEAN.
- Inverted-elbow definition used here: k19 elb3_rule convention, az = atan2 of the lower arm in the upper-arm frame (0 = natural crease, verified as body-forward at rest on every rig); INV = |az|>90 at flex>60, POP = az step >30/frame at flex>60. arm_a's tool uses a different definition (phi vs the rest bend axis, inverted at |phi|>120 at flex>30): compare before merging the two lists.
- Most "inverted" cases are elbow-up/hand-down or wind-up poses keyed without upper-arm roll: they read as plausible at the game camera; the fix is upper-arm roll, not a different pose.
- Self-check (rule 13), numbers verified by eye on the renders: ravus gallows f57 az 180 and lazarus chop f33 az 126 (arm-plane overlay: the forearm folds away from the crease marker); ravus cuts f38-f39 88 deg/frame (the sabre flips in the strip); lucia kneel R f43 total 159 (hand rolled over on the grip); olivier audit R f62 dev 46 (hand bent sideways out of the cuff); malakar block L 2H (hand on the haft, so gated as held); lazarus toss f49 total 165 (rolled fist, natural); gideon_hoh R reproduces wj2 / elbow_gate exactly.
