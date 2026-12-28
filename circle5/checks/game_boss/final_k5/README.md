# Gressil, k5: the coordinator's 20:04Z holds (c5boss2, 12-28/29)

Take tree 68ac250d (LOCAL c5g-boss-take). Forward+ D3D12, --fixed-fps 60, game camera, seed 7, 110 s.
The mp4 is local only (E:/doh_work/c5/c5boss2/takes/k5/game_limit.mp4).

## Gate k5 (same tree)
- import: rc 0, 0 crash lines, 0 errors.
- PARSE_ALL: 509 scripts, 0 failed.
- Tests G1-G3 (the 16 gressil groups + fifth_circle_mire, C4 non-co-op, death/light): ok 740, FAIL 1, SCRIPT ERROR 0.
  The one FAIL is death_talk (the story worker's).
- New tests pass:
  - no stew cauldron in the Mire;
  - a boss room WITHOUT no_cauldron keeps its cauldron and its gate, and one with it has only the gate (the
    dungeon_builder.gd guard is inert unless flagged);
  - a snap to face is drawn as a turn (9.0 deg the first frame, there in 10 frames);
  - a filth puddle is the liquid shader with a soft radial shore;
  - Defile still lays a puddle.

## 1. Filth puddles: soft wet filth ON the mud
`cmp/puddle_k4_vs_k5.jpg` (3x crop of light_02_after: k4 | k5 with a puddle laid at (2, 0, -3.5), r 1.5).
- The puddle is the Mire's own "bog" mud shader, darker and wetter, with a soft ragged shore. It seeps in over
  0.3 s and dries away over 0.7 s.
- The DamageZone is untouched: radius, timing, damage, slow and Stain are the same.
- **Correction:** the k4 README called the big hard dark ellipses in `look/g_08_zoom.png` his puddles. They are
  not. They are phase 3's **islands** (MireFight._island_mesh: a CylinderMesh, r 2.6, a flat dark material). They
  are still there in k5 (`cmp/springs_stride_k4_vs_k5.jpg`, frames 9/11/12, three ringless dark ellipses).
  - Fix 598d1a74: the island top is now the arena's own floor (Ground.material of the layout's theme, laid in world
    space), so dry ground shows through the mud. Gameplay is unchanged.
  - Test: an island's top is the floor's material.
  - The k6 gate and a k6 game-camera take are queued.

## 2. The facing snap behind the foot spikes (proof)
`spikes_free_vs_limit.txt` (from `spikes.py`). A SPIKE line is written for any planted toe over 3 m/s. It holds his
body's yaw change that frame, the root move, the toe's own move in his body's space, and the clip playhead.

| run | turn | spikes | of them > 10 m/s | > 10 m/s with yaw > 15 deg/frame | worst | max yaw at a spike |
|---|---|---|---|---|---|---|
| free | none (snap) | 564 | 34 | 25 | 48.4 m/s (swing, yaw 159 deg/frame) | 159 deg/frame |
| limit | 540 deg/s | 683 | 21 | 0 | 13.2 m/s (swing) | 9.0 deg/frame |

- **Proof:**
  - In the free run, 25 of the 34 spikes over 10 m/s come on a frame where his body turned more than 15 deg.
  - Every one of those has toe_in_body 0: the toe does not move in his own space, the body swings round it.
  - The worst spike was 48 m/s with a 159 deg snap on one frame.
- With the turn rate (Gressil.TURN_RATE 540 deg/s = 9 deg a frame), the snaps are gone:
  - no spike over 15 deg/frame;
  - the per-clip FOOTCLIP maxes drop (swing 48.4 -> 13.2, tide 14.2 -> 5.7, baptism 22.3 -> 4.4,
    fouling 15.6 -> 8.7, sprinkle 15.2 -> 11.7).
- What remains is the body moving while a toe is down (550 of 683 spikes in the limit run: root_d 0.08-0.2 m/frame
  with toe_in_body 0). Examples are the fouling walk, a rush step and the run.
  - That is his movement speed against a planted clip, not a turn.
  - At the game camera the robe hides the feet.
  - The two runs fight differently (41 vs 51 blows), so the spike counts are not like for like.

## 3. Blows: drawn yaw against aim at every hit frame (windup -> active)
- free: 41 blows, 0 over 20 deg. limit (540 deg/s): 51 blows, 0 over 20 deg.
- Worst 5 (limit), all 0.0 deg:
  - sprinkle f5371;
  - swing f5456;
  - touch f5500;
  - baptism f2811;
  - spray f5172.
- The wind-up (>= 0.3 s) is always long enough to finish the turn at 540 deg/s, so the rate needs no raise and the
  telegraph needs no snap.

## 4. Fouled springs: a tar/filth surface, never a void
- `cmp/spring_k4_vs_k5.jpg`: 3x, lit.
  - k4 was a black hole, RGB 45/9/5 with std 12 of dither.
  - k5 is a brown filth surface, RGB 66/30/18. It has a scum line and tar blobs on the stone ring.
- `cmp/springs_stride_k4_vs_k5.jpg`, `cmp/limit_f1649_spring_x4.png`: the game camera during the fight.
  - In shade it is dark brown with faint surface movement, about half the shaded mud's luma.
  - It reads as a filled basin, not a hole.
  - The green tint and sheen are subtle at this camera. Say if it should be lifted further.

## 5. The big vat
- It was Behemoth's stew cauldron (P18), from DungeonBuilder's kitchen boss room, which the Mire inherited
  through boss_arena.
- It is removed in the Mire by layout.no_cauldron:
  - the guard is in dungeon_builder.gd (a shared file, inert unless flagged; OK'd 20:11Z);
  - only mire_arena sets the flag.
- `stills/light_04_vat_spot.jpg` is the camera on where it stood. `cmp/vat_stride_k4_vs_k5.jpg` shows the same
  fight times (k4 | k5): the vat is gone.
- The dark square patches by the walls in light_04 are arena dressing (floor r5), not mine.

## Light (unchanged since the 18:27Z pass)
- light_01_before / light_02_after: after Ajvar 38.4, Gressil 36.5, clean 166.1, fouled 36.7, mud 34.1.
- light_03_contact (+ feet): the fighter's brazier holds Lighting's shadow slot #1. The contact shadow falls away
  from the fire.

## Co-op
- k4c (tree 68ac250d, 6 groups as one job): ok 94, FAIL 3, SCRIPT ERROR 1, 0 crash lines.
  - gressil_coop: "held under, Bob is rooted on his PC" failed, then a SCRIPT ERROR because Gressil had been freed.
    The cause is in the test (added 12-28 for the guest root after Drown):
    - the blow before it was 200 damage in a 2.5 m circle that takes the host's hero too;
    - that put the party down, and the floor and Gressil went with it.
    - Fix 4d8feda3: the blow is 12. The root check prints both heroes' hp and whether he is still there.
  - c5_gua_coop: "guest pid gone" at its closing check, right after gressil_coop ended early without its net
    cleanup. To be confirmed in k6c.
- k6c (tree 4d8feda3) is queued after k6.
