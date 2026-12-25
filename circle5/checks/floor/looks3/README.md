# Circle 5 floor look, round 4 (looks3): the Sinking Isles lifted, the Fouled Spring's steam, the skiff

These are mock-up stills, made the same way as looks2 and round 3:
- Circle 4 floor 19 (seed 7) is loaded the way the game loads it.
- The same room is repainted as each Fifth Circle floor (FifthDressing), then rebuilt and lit with Main.ENV_FIFTH.
- Each floor is shot at the game camera (zoom 22) and at a close-up (zoom 10), 1920x1080.

The game code is on branch `c5-floor` (the round 4 commit on top of WIP 071fb2cd).

## Renderer per take
| take | used for | renderer |
|---|---|---|
| L7 (looks2) | before: 5-1, 5-3, 5-5, 5-6 | Forward+ on Direct3D 12 (AMD RX 9070 XT) |
| r27 (round 3) | before: 5-2, 5-4 | Forward+ on Direct3D 12 |
| a7 (this round, 18:11Z) | after: all six floors + Circle 4 floor 19 | Forward+ on Direct3D 12 (confirmed in the log) |

All takes ran with --no-warmup and Godot under memcap 5 GB on the hidden desktop. a7 peaked at 3.4 GB for the shots and 1.1 GB for the import. The pack itself peaked at 0.6 GB of 4.

## What changed
- **Black water** (styx and styx_river: the 5-3 lane, 5-4, 5-5 and 5-6's patches):
  - Away from the lamps, the water now carries the dim vault mirrored on it. It shows as broad soft cool swathes, metres
    across, drifting slowly. This is emission off the noise's most blurred mips, the same from every side (`vault` 0.30,
    x0.45 on Forward+).
  - Open water now reads as a dark surface, not a hole.
  - A broken tide line of pale dried scum on the banks, past the wet band, outlines the shores and island edges.
  - Tries that read as something else and were dropped: moss (a1), a green sparkle (a2), thin strands like grass (a3),
    pale vertical curtains (a4). The camera's view direction is not one direction across the screen, so swathes
    stretched along it bent into bands.
- **Reeds**:
  - The tips are bleached pale from 0.45 m to 1.4 m (world height). `shaders/reed_tip.gdshader` replaces the reed,
    reed_dark and reed_pale materials, with the same texture and roughness. The bulrush heads stay dark.
  - The bleached part also gets a faint catch of light, about as bright as the water's sheen. Without it, a tip lit only
    by the lamps vanished out of the lamps, and a reed bed read as a dark scribble.
- **5-1 Fouled Spring steam**:
  - Low soft vapour hangs over the source and fades toward the water and above 1.3 m, with a slow drift.
  - It is drawn after the water's skin (render priority 8). A water chunk drawn after it used to cut it into a
    straight-edged patch.
  - The wisps come from the noise's blurred mips at alpha 0.4. Finer wisps summed into a mottled froth on the water
    (a4-a6).
  - The spring head and the clean pool both show through.
- **5-3 Signal Tower**:
  - Phlegyas' skiff (READY, see below) is moored alongside the jetty on the black water lane. Its prow points toward the
    room's middle, it floats on the water's skin, and no mooring post goes through it.
  - It is placed only when its model is in: never as a stand-in floating at the jetty.
  - The unlit signal fire on the bank is now dark embers (deep red, breathing a sixth of the stock cold glow). The stock
    fire bowl's coals glowed like a bowl of lava at the game camera. The lit fire on the tower is unchanged.
- **5-5 Sinking Isles**: unlit lower half L went from 0.058 to 0.079 (Circle 4 floor 19 = 0.080). The water still reads
  black: no grey wash, and no glare beyond the two lamp reflections.

## Unlit lower half L
This is the mean Rec.709 luminance of the window x650-1250, y650-900 of the game camera, which is the room's unlit lower
half. Circle 4 floor 19 = **0.0804**.

| floor | before | after (a7) |
|---|---|---|
| 5-1 The Fouled Spring | 0.0695 (L7) | **0.0796** |
| 5-2 The Brawling Flats | 0.0816 (r27) | **0.0821** |
| 5-3 The Signal Tower | 0.0824 (L7) | **0.0876** |
| 5-4 The Sullen Choir | 0.0583 (r27) | **0.0813** |
| 5-5 The Sinking Isles | 0.0581 (L7) | **0.0788** |
| 5-6 The Mire | 0.1044 (L7) | **0.1099** |

The Mire's lower half is mostly lit mud, as it was in looks2. Its higher L is the lamps on the mud, not the water.

## Sheets
- 01 / 02 / 03 / 04: 5-5 Sinking Isles.
  - 01: game camera, before | after.
  - 02: the after at full size.
  - 03: the measured window at 2x, before over after.
  - 04: close-up, before | after.
- 05 / 06 / 07 / 08: 5-1 Fouled Spring.
  - 05: game camera, before | after.
  - 06: the after at full size.
  - 07: the source at the game camera at 2x (the steam), before over after.
  - 08: close-up, before | after.
- 09 / 10 / 11: 5-3 Signal Tower (the skiff, the smouldering bank fire).
  - 09: game camera, before | after.
  - 10: the after at full size.
  - 11: close-up, before | after.
- 12: 5-6 Mire, game camera, before | after.
- 13: 5-2 Brawling Flats, game camera, before (r27) | after.
- 14 / 15: 5-4 Sullen Choir, game camera and close-up, before (r27) | after.
- 16: **all six floors side by side at the game camera**, each labelled with its unlit lower-half L, with Circle 4
  floor 19 as the reference and an L bar list.

## Are 5-2 and 5-4 weaker than the newer four?
**Yes, both are plainer than the newer four**, though neither is broken at the game camera.
- **5-2 The Brawling Flats** is the weakest.
  - It is one even field of churned mud with one clean pool, a little black water in the far corner and a few reeds.
  - It has no set piece, no structure and no water to break the floor up.
  - In sheet 16 it is the only floor whose middle reads as a single texture.
  - Next step: give it the newer floors' treatment. Ideas: a broken boardwalk or a sunk wall line, more black water
    channels between the mud ridges where the wrathful brawl, and a few struck-down posts.
- **5-4 The Sullen Choir** reads well as black water with its boardwalk, jetty and lantern. It now has the vault sheen
  and the tide line. But it lacks its set piece: the drowned bells (see the next section). Until the bells are in, it is
  a quieter version of 5-5.

## Real models and stand-ins
Checked against handoff/c5_props_20261225.md (READY list) at 18:1xZ, before the final take:
- **phlegyas_skiff** is READY and swapped in on 5-3 (E:\doh_work\c5\props\phlegyas_skiff.glb, branch c5-props:
  assets/props/fifth/phlegyas_skiff.glb).
  - The game code looks for it at that path. The glb itself is not on c5-floor: it comes with c5-props.
  - Until c5-props is in, 5-3 simply has no skiff.
- **fallen_feather** is READY but not used by these floors. It belongs to the fallen wing, which is not READY.
- Still **stand-ins** (not READY yet: the props worker's s2 look marked them FIX, and the s4 fix pass was queued
  17:05Z):
  - **5-3 Signal Tower**: the ruined stump is built from stock blocks in FifthLook, not signal_tower.glb.
  - **5-3 signal fires**: the stock fire bowl, not signal_brazier.glb. One is lit on the tower; one is unlit on the bank
    as smouldering embers.
  - **5-4 bells**: none placed. choir_bell_large / _medium / _small, choir_bell_frame and drowned_bell are not READY,
    and nothing stands in for them.
  - **5-1 spring head**: no model of its own yet. The steam rises from an empty stand-in at the source.

## Open
- **Swap in the tower, braziers and bells** once the props worker lists them READY:
  - signal_tower / signal_brazier replace FifthLook's built tower and signal fires. Their file names differ from the
    stand-in keys (tower, signal_fire), so FifthLook needs a name mapping.
  - Place the bells on 5-4 where the design extract puts them: drowned bells in the black water, the shard inside one.
- **5-2 needs a richer layout** (see above). 5-4 needs its bells.
- **5-6 Mire**: its black-water patches read a shade lighter and smoother than in L7 (the vault sheen), though still
  clearly dark water. Lower `vault` for styx_river only if AMSA wants them blacker.
- **Close-up only**: the unlit water carries a faint cool teal at zoom 10 (sheets 04, 11, 15). It does not show as a
  tint at the game camera.
- **Not judged in stills**: the steam's drift speed, and the reeds and water in motion. Both need a short clip at the
  game camera.
- **Mipmap question**: as before, no .import files are committed. It stays open.
