# nb2 fix1: the reveal's solid orange tubes, the hammer, the storm count

- Before: `gideon-fight-nb2` 70fa7eb3, take s2. After: `gideon-fight-nb2` 0e8adf58, take s4. Both use the same scenario as the nb2 smoke (D3D12 Forward+, 1280x720, 60 fps, game camera, seed 52, field arena, `--after=27`, Ground the Storm forced).
- s4 result: rc 0, 2,042 frames, end shot, 0 SCRIPT ERROR, 0 "did not unpair", no crash.
- s4 runs about 31 frames behind s2 (fight 1 takes a little longer), so each "after" frame is the same beat as its "before" frame: s2 f800 matches s4 f831.
- Next-build fix: branch `gideon-summon-flash-nb` 9bdb8ffa, one commit off next-build 3f715ac2.

## 1. The solid orange tube (s2 f816-828)
- **What it was.** `GideonHohFx.summon_flash`. His prayer clip keys the hammer's and shield's hand slots away and back. Each change drew one broad strand along the prop: 0.18 m tapering to 0.08 m, with a jag of only 0.05 m. That reads as a smooth, solid tube with flat ends.
- The hammer's flash ran along a hammer that is still hidden at that point; it only appears with its hand bolt.
- **Not a merge mix-up.** Plain next-build faca2b7a shows the same tubes (a dungeon-room take, f722-730). So the fix is on nb2 and on a one-commit next-build branch.
- **Fix.** The flash is now thin jagged crackle that fades over the same 0.2 s: 0.06 m tapering to a 0.01 m point, with a jag of 0.24 m. A prop that is not shown gets no flash at all.

| file | what |
|---|---|
| reveal_f800-840_before_after_30fps.gif | before (s2 f800-840) and after (s4 f831-871), side by side, cropped on him, 30 fps |
| reveal_f800-840_before_after_sheet.png | every other frame of the same strip |

## 2. The hammer after the reveal
- **It is in his hand.** It shows from the hand bolt (s4 about f940) through his first move (the rain), and again for the throw.
- From a diagnostic take on nb2 (prop state every 20 frames): the hammer is in hand, visible and full size from f940 to f1100.
- During the javelin, his right hand holds the spear instead. That is the normal swap.
- From Ground the Storm on, his hammer, sword and spear are planted in the field, and he fights with the shield alone by design. That is why f1150 and f1400 show only the shield.
- No merge bug.

| file | what |
|---|---|
| f1040_hammer_before_after.png | before the storm. Before (s2 f1040): mid-javelin, the spear in his right hand. After (s4 f1071): the hammer raised in his right hand. |
| f1150_before_after.png | Ground the Storm: shield only, by design |
| f1400_before_after.png | a planted weapon. Before: the "13" sits in its flame column. After: the "13" sits beside it (item 3) |

## 3. The storm count (nb2 only)
- A weapon's count now sits 0.95 m to the game camera's right of its column (`count_spot`), at its old height. It is still lowered clear of the boss bar.
- f1400_before_after.png shows it: before, the "13" sits in the flame; after (s4 f1431), it sits beside the flame, clear of it.
- The wipes tests pass 151/0, including the count placement check.

## Tests
- nb2 0e8adf58, groups `gideon,telegraph_patterns`: 0 SCRIPT ERROR, and 2 ERROR: lines already seen in earlier logs ("Lambda capture freed" in the test helper `_until`, and the headless dummy renderer's "material is null").
- Two runs of the full set:
  - First pass, with the first-pass widths: 1 FAIL, the Field (Forward+) shadows check.
  - Final: 4 FAIL, that check plus Pilgrim's Leap and two HoH wipes pulls. Those timing checks ran while the machine was at its memory guard.
- Reruns:
  - `gideon_r2_attacks,gideon_hoh_wipes,gideon_field_arena`: r2 attacks 24/0, wipes 154/0, field arena 40/1.
  - `gideon_field_arena` alone: ALL TESTS PASSED.
- The field shadows check fails only after other groups have run. It failed the same way on 70fa7eb3 before this fix.


## Next-build branch
- `gideon-summon-flash-nb` 9bdb8ffa is one commit (the summon_flash change only) off next-build 3f715ac2. It merges cleanly onto the current tip, da640060 (its two new commits touch only warmup.gd and run_tests.gd).
- nextbuild_dungeon_before_after.png, top row: plain next-build faca2b7a in the dungeon room (no field arena on next-build). The thick orange tubes come off his right hand at f722-730.
- Bottom row: the same take with the fix. The tubes are gone, and only thin crackle shows at the shield's summon (f814-818).
- Take: rc 0, 1,260 frames, end shot, 0 SCRIPT ERROR, 0 unpair, no crash.
- Tests at 3f715ac2 with the fix, groups `gideon,telegraph_patterns` (run with the first-pass widths; the final commit changes only the three SUMMON_ constants): ALL TESTS PASSED, 0 SCRIPT ERROR, 1 ERROR: (the headless dummy renderer's "material is null", also in earlier logs).
