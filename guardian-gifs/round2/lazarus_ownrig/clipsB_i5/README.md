# Lazarus clips, gate B round i5 (rig A9 build i4, tripo-rigs-lazarus 6f97612)

The clipsB_i4 review fixes, baked on the same rig (i4), installed at
`assets/characters/guardians/lazarus/lazarus_clips.glb`. Not merged into tripo-rigs.
Lilith and Malakar clips were not touched.

## Contents
- `pages/gB_<clip>_pNN.jpg`: gate B pages. Death and rise have every 60 fps frame; the
  other clips have every 8th frame. Columns: game camera at zoom 12 and zoom 8 (the game's
  pixels x2.5), then medium close-ups of the upper body (up_) and lower body (lo_) from the
  front, the game camera, his right side and the back.
- `proof/before_after_*.jpg`: the same frames before (i4, 5a9ddd8) and after (i5), at the
  game camera, zoom 12 and zoom 8, plus a low side view at floor level so the floor line shows.
- `lazarus_clips_review.mp4`: every clip at 30 fps, game camera and front side by side.
- `ingame/`: an in-game take with sound (guardian_fight, zoom 8, full volume, his moves,
  a hit, then the death and his resurrection; stills of the fall and the dropped axe).
- `proof/`: the numbers (below).

## Items

**A. Rise f16-56, shield, axe and shins above the floor on every frame: FIXED.**
- Before (i4): the body went down to -0.686 m in the rise. The axe reached -0.333 m and
  the shield -0.706 m.
- After: 0 frames under the floor in the rise (`proof/floor_check_lazarus_after.txt`).
- The rise was re-keyed. He pushes up from both knees on the floor, with the left forearm
  and the board flat on the floor. His right fist is on the floor and the haft lies out to
  his right. The knees then come up and he stands.
- At rise f0 the axe lies on the floor where the death left it. The death's last frame
  equals rise f0, axe included. The axe stays on the floor until 8% of the rise. It then
  comes up into his hand by 26% (env `LAZ_RGRAB0`/`LAZ_RGRAB1`).
- Proof: `proof/before_after_rise.jpg`.
- Accepted minor: as he goes from the knees to standing (f58-68), the floor pass lifts
  the body up to 14 cm so the feet clear the floor. At the game camera it reads as a
  slightly quick knee-up.

**B. Death, the dropped axe does not sink: FIXED.**
- Before (i4): the axe went down to -0.14 m (f19-26, f108-114).
- After: 0 frames under the floor. The axe leaves the hand at about 2% of the clip. It
  falls (eased) to one place on the floor beside his right forearm, lands once and lies
  still. It lies flat, rolled to its flattest side, with its lowest point on the floor.
  The floor pass clamps the dropped slot above the floor on every frame (134 clamps,
  `proof/bake_log_excerpt.txt`).
- In game, DroppedProps still lifts the let-go props by Ground.TOP. The
  guardian_death_props test passes.
- His body lands beside the axe, not on the handle: the haft lies by his right arm.
  Proof: `proof/before_after_death.jpg`, `pages/gB_death_p11.jpg`.

**C. Death root travel 1.6 m -> 0.42 m: FIXED.**
- The hips travel 0.42 m (y 0.03 -> -0.39), and the head lands at -1.08 m (was -2.28).
- From the frame the knees go down (f66), the carry eases out to the landing. The knees
  bend as the legs go back, so the planted feet do not slide. Worst foot slide is 0.0 cm
  a frame (`proof/death_feet_per_frame.txt`).
- The in-game take was re-recorded with sound (`ingame/lazarus_ingame_take_zoom8_sound.mp4`,
  death at 34.78 s; `ingame/death_stills.jpg`). He falls almost in place: no slide through
  the hero or the wall. The axe leaves his hand and lies on the floor by the wall.
- The landed pose shows for about 1.5 s, not 6 s. The game starts his own resurrection
  (red glow, the rise and his summons) at about 37-38 s, and the `--after` hold does not
  stop it.
- Game-side, not changed: DroppedProps also lets go of the shield. It lies flat at
  36.4 s, but stands upright next to him while he rises (40.6 s). The clip keeps the
  board on his arm. That is a question for the game's DroppedProps and resurrection
  code, not for the clip.

**D. Floor check in prop_gate.py: DONE.**
- Every frame of every clip at 60 fps is checked: no body vertex and no held or dropped
  prop vertex may be below the floor (z=0), within a tolerance of 0.5 cm (`FLOOR_TOL`).
- Each frame records the lowest point and the bone it belongs to. Each clip gets a
  `FLOOR` line; the run ends with `FLOOR_TOTAL`, and the JSON gets `floor_frames_under`.
- `FLOOR_ONLY=1` gives a quick count without the crossing BVH.
- Lazarus's burrow and emerge sink into the floor by design. They are reported but not
  counted (`FLOOR_SINK`).

| Guardian | frames under the floor | notes |
|---|---|---|
| Lazarus (i5) | **0** | was 878 on i4 (`proof/floor_check_lazarus_before_i4.txt`) |
| Lilith (tripo-rigs 1bdf71a) | 924 | the body only, about 1 cm in most clips; the death goes to -5.5 cm. Idle, walk and run are 0 |
| Malakar (tripo-rigs 1bdf71a) | 1018 | the body goes 4-8 cm under in most attacks. The axe goes 4.6 cm under in chop, execute and march |

Lilith and Malakar are reported only; their clips were not changed
(`proof/floor_check_lilith_malakar.txt`).

**Minors**
- Shield flat like a tray at the throat:
  - toss f40-56: FIXED. The board faces out in the fling.
  - emerge f72 and graves f104: accepted minor. The raised board now faces out (call_up
    and burst). The tray shape is left on the few frames where it comes down from the
    raised hold to the guard. At the game camera it is a short flash on the way down.
- Roar hold frozen at f48-104: FIXED, if small. A living layer (breath in the chest and
  spine, a head shake and hand trembles) runs across the hold, eased in and out, under
  the caps (`LAZ_ROARLIVE`).

## Gates (all on the installed clips)
- CAPWARN 0 (`proof/bake_capwarn_count.txt`). Caps unchanged. 0 frames over a cap on
  all 18 clips at 60 fps (`proof/caps_scan_every_frame.txt`).
- 60 fps prop gate: 0 crossings on all 18 clips (`proof/prop_gate_60fps_summary.txt`,
  `proof/pg3_*.json`). Floor check: 0 (above).
- Death plant held: feet planted from f34, hips down at f106, worst slide 0.0 cm.
- Events regenerated (`data/guardian_events/lazarus.json`).
- Godot import and the ten tests: ALL TESTS PASSED (`proof/godot_tests.log`).

## My pass at the bar
- Rise and death: I looked at every frame at z12/z8 and at the close-ups. The axe lands
  once and lies still. It is visible on the floor at the game camera, and it comes up into
  his hand. The board lies flat on the floor under his forearm in the push-up. No shin,
  board or blade goes into the floor.
- Toss, graves, emerge and roar pages: checked for the minors, see above.
- Chop: the board's rim brushed the thigh after the floor pass. The chop_down shield
  hold was moved, and the crossings are 0.
- Floor-contact clips (death, rise, roots, toss, block, hit, run): 0 under the floor. The
  floor pass raises the feet at the ankle first. It lifts the body only where a leg
  would pass its cap (toss and roots up to 4 cm, accepted).

## Known, not changed
- `P.clip` keys a location only for the hips, pit.* and handslot.*. Other bones' locations
  (e.g. scapula, up to ~19 cm in the death pose) are not exported. This was already so
  before this round. The floor pass zeroes them, so the bake measures what ships.

## Switches (env, for re-tuning; defaults are what shipped)
`LAZ_DTRAV` (death travel, 0.42; `off` = old), `LAZ_DKNEE` (0.5, where the carry starts
easing out), `LAZ_DKBEND` (45, the knee bend as the legs go back), `LAZ_DPIN` (the
dropped-axe pin), `LAZ_FLOOR` (floor pass), `LAZ_AXE_FLOOR` (JSON: where the axe lies),
`LAZ_RPUSH` (JSON, the rise push-up), `LAZ_RKNEEUP`, `LAZ_RLIFT` / `LAZ_RLIFT_AT`,
`LAZ_RGRAB0`/`LAZ_RGRAB1` (when the axe comes back to the hand), `LAZ_TRAY` (the shield
faces in call_up, burst and fling), `LAZ_ROARLIVE`. In `helpers_drive.py`, `HANG_FLOOR`
(3 cm; the belt tassels lie along the floor). In `prop_gate.py`, `FLOOR_TOL` and
`FLOOR_ONLY`.
