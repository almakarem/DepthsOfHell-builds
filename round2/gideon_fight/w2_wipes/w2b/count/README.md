# Ground the Storm: the strike count keeps clear of the boss bar's BREAK label (gideon-hoh-k11)

Review item: at storm f540 the "12" count over a weapon in the stone sat on the boss bar's BREAK label.

Fix (gideon_hoh_wipes.gd, 7c45e9bb), used by both the storm's counts and the prayer's count:
- `place_count` measures the digits' screen rect against the HUD's boss box (`hud._boss_box`, grown by a small gap).
- When they touch, it lowers the label along the camera's down axis in 0.1 m steps until they are clear.
- It never lowers more than 3 m and never below 0.6 m over the floor.
- A count away from the bar does not move.

- Tree: BEFORE = `gideon-hoh-warn` 9568f0ac (x_storm_all, shot 12-26); AFTER = `gideon-hoh-k11` 928dfdd5 (w2b_storm)
- Renderer: D3D12 Forward+, guardian_fight in the field arena, phase 2, seed 52, game camera zoom 8, HUD on
- Steps: `wait=1.5; storm; wait=2; pull=near; wait=3; quit=0.5`
- Both takes are complete (1215 frames for the after, ending at its own quit step) with 0 script errors.

| file | what |
|---|---|
| count_f0540_before_after.png | f540: BEFORE, "12" sits on BREAK; AFTER, "12" and "Pulling 68%" are clear of the bar |

Note: the AI fight plays out differently in the two takes, so the hero pulls at a different spot in the AFTER take. There the weapon sits lower in the frame, and at f540 the count did not need to move. The test makes the bar-overlap case directly: a count projected onto the bar's BREAK end gets lowered 1.6 m, clear of the box; a count in the field stays where it is (gideon_hoh_wipes, "a count's digits keep clear of the boss bar and its BREAK label").

Seen in the AFTER take, still open: at f460-480 a far weapon's "13" sat under the minimap panel at the top right. The fix covers the boss bar only.
