# Circle 5 light pass (c5-light): before | after | alt at the game camera

These stills sit beside looks3 (../looks3/), the approved floor look.

## Tree and renderer
- **Tree:** the LOCAL take branch c5-light-take 9f17a75d, never pushed. It is:
  - c5g-boss cad1400c + next-build 4d444db1 (merged, so ENV's `cine_*` keys are live);
  - plus c5-light 080c4281, 5a166beb and 1185e36e.
- **c5-light itself:** cut from the pushed c5g-boss cad1400c; tip f2e1b7fb. Not pushed.
  - The fill energy commit, f2e1b7fb, sets the fills to the alt value shown here (0.35 x 1.6 = 0.56). Nothing else changed after these stills.
- **Renderer and run:** Forward+ on Direct3D 12, 1920x1080, hidden desktop, memcap 5, own APPDATA, --no-warmup, seed 3.
- **Tool:** tools/c5_light_shots, run k13. Each still has no HUD, and the hero is not levelled (so no toasts).
- **Framing:**
  - The hero stands 4 m from the floor's Guardian. Where no Guardian is spawned on this tree (5-3 to 5-5), the hero stands at the Guardian's place, the room its key waits in.
  - The tower still is at the jetty.
  - The Crossing still is from the ride: spared, Phlegyas at his oar.
- **Three stills per floor, shot in the same moment:**
  - **before:** the old env (no moon_haze, so the default violet), no fills;
  - **after:** the new env + fills at 0.35;
  - **alt:** the new env + fills x1.6 = 0.56, which is the value chosen.

## What changed
- **ENV_FIFTH** (scripts/main.gd: only that line, a shared file, with the coordinator's OK):
  - moon_haze MOON_HAZE_WARM (0.25);
  - cine_lift 2.0, cine_haze 0.45, cine_falloff 0.4. These are Circle 4's keys, but foggier for the Styx.
- **Crossing.ENV:** the same.
- **Room fills** (FifthRules.FILL):
  - one wide soft warm fill per real room (a room with doors), over its middle, on no one;
  - Forward+ only; no shadow, no specular, no haze.
  - Not in the Mire (MireFight has its own) and not on the Crossing.
- **The Crossing's DeckFill:** one fill like those, over the deck.
- **No back light, and no light on any one character.**
- **The fouled spring:** scum, crust and tide line are now in its own shader (scum 0.8, muck 0.25 + skin 0.35, tide 0.6), with no separate meshes. See spring_x4_k9_vs_c5light.png and mire_z25_k9_vs_c5light.png.
  - It is a little greener with a faint crust.
  - At the game camera it reads as a dark foul disc beside the turquoise clean springs.

## Numbers
Luma is mean Rec.709, 0-255:
- **hero:** the hero's box;
- **Guardian:** the Guardian's box;
- **floor:** looks3's window x650-1250 y650-900;
- **b/r:** that window's mean blue over mean red (1 = neutral, > 1 = violet/cold).

| floor | fills | hero before / after / **alt** | Guardian before / after / **alt** | floor before / after / **alt** | b/r before / after / **alt** |
|---|---|---|---|---|---|
| 5-1 Fouled Spring | 17 | 19.0 / 26.3 / **28.2** | Washer 21.0 / 39.7 / **46.4** | 32.1 / 49.8 / **50.3** | 1.05 / 0.59 / **0.58** |
| 5-2 Brawling Flats | 18 | 19.1 / 27.1 / **29.2** | Ragnar 14.5 / 22.0 / **26.1** | 24.6 / 37.6 / **41.1** | 1.47 / 0.83 / **0.76** |
| 5-3 the Guardian's room | 19 | 18.9 / 30.2 / **34.4** | (none spawned) | 23.7 / 37.7 / **41.9** | 1.45 / 0.74 / **0.67** |
| 5-3 the Signal Tower (jetty) | 19 | 47.2 / 77.4 / **81.4** (by the fire) | - | 43.7 / 58.9 / **60.6** | 0.79 / 0.52 / **0.51** |
| the Crossing | 1 (deck) | 35.4 / 42.2 / **45.2** | Phlegyas 24.0 / 27.4 / **32.1** | 22.1 / 26.0 / **25.9** (the Styx) | 1.69 / 1.37 / **1.36** |
| 5-4 Sullen Choir | 20 | 20.2 / 33.9 / **38.8** | (none spawned) | 25.5 / 41.3 / **45.9** | 1.44 / 0.77 / **0.70** |
| 5-5 Sinking Isles | 21 | 19.2 / 30.9 / **35.3** | (none spawned) | 24.7 / 39.1 / **43.1** | 1.39 / 0.73 / **0.66** |
| 5-6 the Mire (reference, ENV_MIRE, unchanged) | MireFight's | approved: Ajvar 38.4, Gressil 36.8 (light stills, k9 and again on this tree) | | | |

**The comparison with looks3, stated explicitly:**
- looks3's after table reports only the "unlit lower half L" of its mock-up rooms. Those rooms were Circle 4 floor 19 repainted, seed 7, with the camera on the room and no hero.
  - Its values are 0.079-0.088, which is 20.1-22.4 on this scale.
  - Circle 4 floor 19 = 0.080 (20.5).
- These stills put the same window on the fight room's middle with the hero in it. So their "before" (old env, no fills) is already 24-32. That is the same window but a different room, so the numbers do not compare directly.
- At the game camera the rooms keep their dark edges and warm pools round the torches, and the open ground between them stays darker. Judge at full size.

**Fill count:** 17-21 per floor, under 24, so no small rooms were dropped. The rule held: corridors get none (rooms with doors only).

**Energy:** x1.6 (0.56) was chosen. It brings the hero to 28-39 and the Guardians to 26-46.
- The lowest values are on 5-1 and 5-2: hero 28.2 / 29.2, Ragnar 26.1. Their dark armour and gear account for some of that.
- The Crossing is the Styx: dark and foggy. Its b/r stays 1.36 (cold black water), but Phlegyas and the skiff now read (32.1).

## Tests
- **Take tree k13 (9f17a75d):**
  - import 0, PARSE_ALL 510/0;
  - c5_light + fifth_circle_rules + fifth_circle_crossing: ok 76, FAIL 0.
  - c5_light says: "the Fifth's floors and the Crossing: warm moon haze (0.25, 0.25) and the Cinematic keys" and "Circles 1-4's light is next-build's, unchanged (differ: [])".
- **k12 (5fd6623f):** ok 95, FAIL 0, including gressil_floor (the spring's shader-only checks: scum 0.80, no separate meshes).
- **c5-light 1185e36e itself:** import 0, PARSE_ALL 494/0.
  - The c5_light check of Circles 1-4 is meant for the merged tree. On c5-light alone ENV_FOURTH has no `cine_*` keys, so it says so.
