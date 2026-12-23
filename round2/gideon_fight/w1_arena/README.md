# Gideon fight: W1 arena, the Field of Two Weeks

Game branch: `gideon-fight-arena`, merged with gideon-fight 64899270. Commits:
- cc7e791f skeleton
- f0f38174 group
- 4c40474d props + audio
- 5369410d fixes
- cec38498 merge
- f26ce37a look round 1
- **6bacd025 review round** (everything shown here)

Spec: handoff/gideon_arena_spec_7f87bbff.md §1. Every number marked (proposed) in the script is a starting value for AMSA to tune.

## What is in the game

**Scene and script:** `scripts/world/field_of_two_weeks.gd` (class `FieldOfTwoWeeks`) and `scenes/arenas/field_of_two_weeks.tscn`. The field takes the level's place, the way `WkFight.enter` does.

**Ground:** grey grass and churned earth. No tiles and no walls.
- The grass is a painted seamless map at two scales; the second is turned and set at an odd ratio, so the first's 2 m repeat never lines up.
- The earth sits in blobs, and ruts run two ways patch by patch.
- In fight 2 it goes wet: darker, with standing water in the low ruts that takes the fog's colour.
- The wet look comes from that darkening, not from gloss, so a patch looks the same wherever the camera is.

**Litter:** 30 small helms, shields, spent arrows, broken spears, banner scraps and swords round the outskirts. The clear middle has 11 flat ones only: at most 0.10 m high, with no shadows. None of it has collision.

**Fog, rain and shafts:**
- Fog: noisy flat sheets, clear over the middle. The GL Compatibility renderer has no volumetric fog. The collision ring at r 19 m sits inside the fog.
- Rain: wind-slanted streaks of uneven length and strength, with splashes. It follows the camera.
- Fight 2's gold shafts: soft additive bands, square to the game camera.

**Props:** 14 glTFs in `assets/props/field/`, modelled in Blender from AMSA's G-P sheet (`tools/field_arena/field_props.py`).
- The broken war banner, its torn cloth swaying.
- The snapped banner.
- The heap of the fallen: empty armour and a shield with the sun. No bodies and no blood.
- The grave swords: three swords point-down, with curved quillons.
- The palisade and the broken palisade: short, tight runs of uneven, partly snapped stakes, bound with heavy rope.
- The wayside prayer stone: a carved gold sun and a kneeling step.
- The free-standing stone door frame, with the gold sun sigil and six shard sockets.
- Six litter pieces.

**Ambience:** the cloud thread's `amb_field_wind` (fight 1) and `amb_field_rain` (fight 2) on the Small bus.
- Wind crossfades to rain over about 1.4 s as the storm starts.
- In fight 2, `amb_field_thunder_1/_2` play every 15–40 s.
- His music is unchanged.

**main.gd:**
- `guardian_fight --arena=field [--phase=2]` stages the fight in the field.
- New `field_arena` stills scenario.
- With `--quiet_ui=1`, the hero's level-up on a kill shows no ring or flash in a filmed take. He still levels.

**dungeon_builder.gd:** a `"field"` layout gets no tiles, walls, exit or gate.

**Test:** `tests/field_arena_tests.gd` (`gideon_field_arena`; `--only=gideon` runs it too).

## API (for W2/W4)

- `FieldOfTwoWeeks.enter(main)`, `FieldOfTwoWeeks.active`, group `"gideon_arena"`.
- Markers: `hero_spawn`, `gideon_spawn`, `door_frame`, `prayer_spot`, each with its `*_facing()`.
- `far_points` (8 points, with `far_point_positions()`).
- Radii: `radius` 19, `play_radius` 17, `clear_radius` 12, and `in_play(p)`.
- `set_phase(1|2, fade := -1)`, `phase_changed(p)`.
- `watch(gideon)`: phase 2 at his prayer, phase 1 again on an in-place restart.

## Look

**Fight 1: dim and still, under a low red sky.**
- The sky shows through the light: a dull red-grey key raking low from the camera's right, a red-grey ambient, and a red glow on the fog at the field's edge.
- The grass is grey, tinted cool against the red light. The earth is grey-brown mud.
- Wind on the tufts.

**The prayer:** over his 6.9 s transition the rain comes in first, then the fog, light and wet ground turn, and the gold shafts come last.

**Fight 2: green-grey fog, gold light, rain.**
- A pale gold key and a green-grey ambient.
- Grey-green wet grass, dark mud and standing water.
- Rain, gold shafts in the fog, and the sound of rain and distant thunder.

## Self-review and independent review: findings and what was done

Findings from my own frame check and ONE independent reviewer, who got the frames and a checklist:

**Fixed in this round (6bacd025)**
- Faces turned to the camera were black, with shadows crushed to about 5% and the prayer stone's sun unreadable. The key light sat behind the field. The key now rakes from the camera's right and slightly in front of it, and the ambient is lifted: the 5th-percentile luminance went from 25–34 to 39–61.
- The same earth patch looked black-wet in one view and pale-dry in another. The glossy highlight moved with the camera. Wetness now comes from darkening and fog-coloured pools.
- Fight 1's earth read as rust or dried-blood smears all stretched one way. The tonemapper's toe was stretching the red cast in the darker earth. The earth now leans a touch green, and the ruts run two ways.
- Fight 2 read as an olive meadow. The grass is now grey-green, with a faint haze over the middle.
- The middle of the field was an empty carpet, with the props on an even ring like a clock face. The battle's litter is now scattered over the field, and the fence runs sit at uneven radii and gaps.
- The props looked blocked out next to the sheet:
  - the palisade read as a picket fence and is now a tight run of uneven stakes with heavy rope;
  - the banner has deeper tears and a bolder sun with wavy rays;
  - the swords have curved quillons and bound grips;
  - the heap's spears are shorter.
- The grass map repeated every 2.8 m: second scale turned, odd ratio, mipmaps.
- Rain was even vertical hairlines: now wind-slanted and varied.
- The dry tufts read as black scribbles: lighter now.

**Not the arena's; passed on to main**
- A white ring and flash: the hero's level-up on a kill, kept out of these takes with `--quiet_ui`.
- A red pool under the downed Hand of Heaven.
- Thin Holy Rain rings.
- Decals that take shadows.
- The halo's shadow.

W2 has fixed the pool, the rings, the decal shadows and the halo shadow on its branch. Those fixes are not in this branch, so the takes here still show the old pool and rings.

**Open**
- In the takes Gideon prays where he dies, not at the stone. The kneel hook (W4) walks him to `prayer_spot` and `prayer_facing()`.

## Tests

- `gideon_field_arena`: ALL TESTS PASSED (27 ok). It checks:
  - the API types and 8 far points, walkable, reachable, at least 6 m apart, in all four quarters;
  - no prop inside 12 m (nearest 14.8 m);
  - the litter: 41 pieces, 11 in the middle at most 0.10 m high, 0 collision bodies;
  - no tiles and no walls;
  - the ring stops rays every 15°, and the hero at 18.5 m;
  - phase 1 and 2: rain, shafts, green-grey fog, key light;
  - `watch()`: the prayer turns it to phase 2, and a fresh fight 1 turns it back;
  - the next floor frees it and puts the key light back.
- `--only=gideon,story` on cec38498: 444 ok and 1 flaky HoH aura check, which passes alone.

## Takes (1280x720, 60 fps, game camera 38°, zoom 8; Gideon and the Hand of Heaven in the field, `--quiet_ui=1 --seed=52`)

- **f1a** (fight 1):
  ```
  --scenario=guardian_fight --arena=field --mob=gideon --moves=regroup,gideon_oath,regroup,gideon_dawnarc,regroup,gideon_consecrate,regroup,gideon_judgement
  ```
- **f1b** (death, prayer, rain, HoH reveal): `--moves=regroup,gideon_consecrate --after=16`
- **f2a / f2b**:
  ```
  --phase=2 --mob=gideon_hoh --mob_script=res://scripts/enemies/gideon_hoh_fight2.gd
  --moves=...rain,groundstorm,rapture / ...thunderstep,heaven,javelin
  ```

## Folders

- `clips/`: fight 1, the prayer and rain, and fight 2 in two parts, with the warnings and puddles on the grass.
- `frames/`: full-size frames from the takes.
- `stills/`:
  - the empty field at the game zoom 8: centre, prayer stone, far edge, near edge, east edge and door;
  - a wide shot at zoom 24, in each phase;
  - `props_blender_sheet.png`: the 14 props in Blender, front and three-quarter.
