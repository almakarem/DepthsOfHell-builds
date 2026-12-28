# The Cantor of the Sullen (G5-4) - gate B: clips (c5cantor4 2026-12-25, finished by c5cantor5 2026-12-28 on bake 7)

Worktree `E:\DoH_Projects\DoH_c5_cantor`, branch `c5-rig-cantor` (gate A rig 2e919553, unchanged: the F2 check below
needed no rebuild).
New: `assets/characters/guardians/cantor/cantor_clips.glb` (armature only, one key per 60 fps frame) and the script that
makes it, `tools/character_fit/gmoves_c5_cantor.py`; `data/mob_models.json` cantor entry gains `"ground"`.
STOP: gate B checkpoint. Nothing is merged into a game branch.

## Step 1: F2, the flank blocks, in real Godot

Gate A's open fault 1: hard pale/dark blocks on his flank under a raised arm in Blender's gate sheets.
Shot in real Godot 4.7.2 (Forward+ on D3D12, AMD RX 9070 XT, hidden desktop, Godot slot through glock, memcap 5 GB:
import peak 1.2 GB, shots 0.8 GB). The shipped `cantor_tripo.glb` (byte-identical to gate A b4) posed through its own
Skeleton3D, 5 poses (rest; both arms out 90; left arm up 140 forward; Mud Wave; Choir Call), 7 views each (game camera
at zoom 12 and 8, game-camera close-ups of each flank, each side, front): 33 shots.
**Verdict: the blocks do not show in Godot.** Every flank view is smooth: the only dark area is the soft cast shadow of
the raised arm. F2 is Blender's gate render only (its split-normal handling of the imported mesh along the UV seams), as
gate A suspected. No normals fix, no rebuild. Page: `f2_godot/F2_godot_flank_page.jpg` (side close-ups, game-camera
close-ups, game camera), against gate A's `evidence/F2_b3_*` (the blocks in Blender).

## Blink

He has no eyelids to close: no lid geometry and no lid bones. His eyes are white balls under heavy lids painted half
shut in the head texture (`f2_godot/face_eyes_crop.jpg`, Godot front view). So no blink is keyed; a blink would need
new lid geometry and bones in the rig.

gate B done: bake 7, Godot sheets reviewed (PASS)

## The clips (bake c7)

| clip | length | loop | blow | what he does | caps over | wrist max / jaw max | trunk fwd | bell into belly (vs rest) | hands into trunk | lowest body point | feet |
|---|---|---|---|---|---|---|---|---|---|---|---|
| idle | 4.0 s (241 f) | loop | - | heavy breathing, a slow hum on the jaw, the hands keeping a slow beat, the head rolling | none | 22.1 / 5.0 | 3.6 | -6.6 mm | 0.0 mm | 0.004 m | l 0.0 cm, r 0.0 cm seam 0.0 deg |
| walk | 1.5 s (91 f) | loop | - | the wade (his only gait): short heavy stride, the trunk rolling over each planted foot, arms swung against the legs | none | 24.0 / 1.5 | 5.5 | -6.7 mm | 0.0 mm | 0.003 m | l 2.0 cm, r 2.5 cm seam 0.0 deg |
| hit | 0.7 s (43 f) | once | - | stagger: knocked back from the hips, the head whipped, the arms jerked out; peak at a third, settled by 85 % | none | 20.7 / 9.0 | 2.0 | -6.6 mm | 0.0 mm | 0.002 m | l 0.0 cm, r 0.0 cm |
| death | 3.0 s (181 f) | once | - | struck, reels, the knees give; topples back over his planted heels, arms flung up; lands on his back, arms out on the mud, head rolled, jaw dropped | none | 20.7 / 10.0 | 8.4 | +6.4 mm | 0.0 mm | -0.024 m | l 0.5 cm, r 0.5 cm |
| roar | 2.6 s (157 f) | once | 1.09 s | berserk: a sag, then he swells to full height, arms spread up and out, head back, jaw wide; the bellow held, shaking | none | 21.6 / 11.1 | 8.5 | -3.6 mm | 0.0 mm | 0.002 m | l 0.0 cm, r 0.0 cm |
| surface | 3.0 s (181 f) | once | - | rises out of the mud: slumped, heaved up, slumped again (ends where it starts) | none | 20.6 / 11.0 | 8.4 | -7.7 mm | 0.0 mm | 0.002 m | l 0.0 cm, r 0.0 cm |
| mudwave | 2.4 s (145 f) | once | 1.01 s | scoop low behind the hips, heave the arms overhead, fling forward and down on the blow, held, followed through | none | 27.2 / 6.2 | 8.1 | -2.8 mm | 0.0 mm | 0.002 m | l 0.0 cm, r 0.0 cm |
| choircall | 2.4 s (145 f) | once | 1.01 s | the hands drawn in before the belly (never across), then flung out wide, chest open, head back, jaw wide: the call | none | 21.2 / 11.3 | 7.1 | -5.7 mm | 0.0 mm | 0.002 m | l 0.0 cm, r 0.0 cm |
| dragunder | 2.6 s (157 f) | once | 1.09 s | rises, then bows from the hips and grabs low before him (fists), hauls back | none | 22.8 / 7.4 | 8.5 | +0.4 mm | 0.0 mm | 0.002 m | l 0.0 cm, r 0.0 cm |
| bubbleburst | 2.0 s (121 f) | once | 0.84 s | draws one shoulder back, then thrusts both hands forward on the blow | none | 25.5 / 9.2 | 7.0 | -2.0 mm | 0.0 mm | 0.002 m | l 0.0 cm, r 0.0 cm |
| hymn | 4.0 s (241 f) | once | 1.68 s | conducts: bowed from the hips, the head back, a downbeat on the blow, singing | none | 22.7 / 11.1 | 7.9 | -7.8 mm | 0.0 mm | 0.002 m | l 0.0 cm, r 0.0 cm |

## Gate B in real Godot (what I looked at)

Godot 4.7.2, Forward+ on D3D12 (AMD RX 9070 XT), the clips PLAYED at --fixed-fps 60 with the game's springs on
(HeroSprings: the bell's chain and the robe panels move as in the game), on the hidden desktop, Godot slot through
glock, own APPDATA, memcap 5 GB. Each clip's extreme frames in 11 views: game camera at the game's zoom 12, the body
enlarged from the game camera, front, his left side, back; close-ups of the upper body (front, game camera, right
side: shoulders, armpits, elbows, the bell against the belly), each hand from the game camera, knees + hem + feet from
the game camera. The death also every 3rd frame in 3 views (game camera, his left side, the chest up close).

- `sheets/<clip>_fNNN.jpg`: one sheet per extreme frame, all 11 views. `sheets/death_steps_*.jpg`: the whole death,
  every 3rd frame. `sheets/attacks_game.jpg`: his attacks side by side at the blow, game camera enlarged and at zoom 12.
- Shot takes: idle, roar, choircall, dragunder, bubbleburst, hymn and surface come from the bake 2 take (g1). The shipped
  bake 7 left those seven clips byte-identical to bake 2 (`py4/clipeq.py`: every channel's key times and values equal,
  byte for byte), so their shots stand. walk, death, hit and mudwave changed after bake 2 and were shot again on bake 7
  (take g7).
- I looked at every sheet myself at full size (each 800 px view, close-ups included), every frame listed in them.
  (c5cantor5, bake 7: every sheet of the changed clips, all 11 death_steps sheets, and the hand/back/low views full
  size where something touched.)
- `before_after/`: `death_lying_ba.jpg` (bake 2 vs bake 7, lying: the heels now rest on the mud and their shadows
  meet them) and `walk_ba.jpg` (bake 2 stride 0.34 U, plants slid 7.5 cm, vs bake 7 stride 0.22 U).
- Independent review (a reviewer given only these sheets and the rubric, not my verdict): **PASS**, no critical
  faults, three minor notes. I checked each one myself:
  1. Lying (death_f100/f106/f179 upF, the low camera from his feet): the robe's back panels hang below the body line
     and dip under the floor plane. This is the robe springs as the game simulates them. The floor hides it from the
     game camera. Accepted.
  2. mudwave f060-f079 and bubbleburst f050 (hand close-ups): the fingertips overlap the bell's rim on screen. In
     mudwave f060 handR at full size, the tips meet the rim; the front and side views show the hands forward of the
     bell. A touch at most, and not readable at the game camera. Accepted.
  3. mudwave f060 back: with the arms thrust forward the wide sleeves read as rounded humps from behind. That is the
     sleeve cloth, foreshortened, with no tear or spike. Accepted.

## Open, known
- Lying, the back of his thighs' cassock is pressed up to 3.4 cm into the mud (on purpose, see the death notes
  above), and the robe's back panels dip under the floor plane between springs. Neither shows from the game camera.
- The death's landing (f90-96): the butt lands first and the legs kick up, as accepted at bake 2 (a heavy man
  sitting down hard).
- No blink (no lid geometry).

Lengths are at 60 fps. "blow" is where the attack's hit lands: 0.42 of the clip (HIT_FRAC). "trunk fwd" is the
spine + chest forward of the hips, in degrees (rule: at most 10; leans come from the hips). The bell column is how much
deeper the bell body goes into his belly than at rest; negative means it hangs further out. At rest its back already
rests on the belly, 12 mm in. "hands into trunk" is the hands' depth into the hips/spine/chest skin. The bell and hand
columns are numpy readings: the shipped mesh skinned from the exported keys the way Godot skins it. The lowest body
point leaves out the robe's low panels (see the robe below).

## For the integrator

- Import `cantor_clips.glb` at **fps 60** with the **animation optimizer off**, as the other own-rig guardians are:
  `animation/fps=60`, `_subresources={"nodes":{"PATH:AnimationPlayer":{"optimizer/enabled": false}}}`. The .import is
  not committed.
- Clip names are `cantor_<suffix>`. GuardianClips' STANDS_IN covers Idle→idle, Walking/Running→walk, Taunt→roar and
  Death→death. idle and walk loop; surface and hymn do not.
- **Speed.** The walk is his only gait: a slow wade at **0.36 rig units/s, 0.43 m/s** at scale 1.1915
  (`"ground": {"walk": 0.357}` is in his mob_models entry). The Cantor has no mobs.json entry yet. Set his speed
  near 10 (0.43 m/s, rate 1). Anything from 6 to 17 (0.26-0.72 m/s) stays inside enemy.gd's 0.6-1.7 walk rates;
  faster than that, the feet slide.
- **Springs.** The bell's chain (`spring_necklace_b_1/_2`) is keyed: it is turned back by the chest's lean on every
  frame, so it hangs plumb as the spring's target. HeroSprings' necklace kind carries it from there. The robe's four
  low panel chains (`spring_robe_*`) are **not keyed**: their tracks are stripped from the file, so they belong to
  HeroSprings' robe kind alone (leg capsules, floor plane).

## How the clips were made and checked

- Made by `tools/character_fit/gmoves_c5_cantor.py` on Malakar's pipeline (`gmoves_c1.own_pipeline`):
  - eased at 60 fps, held inside his gate A caps;
  - the non-loops get the stance plan (plants held);
  - the death's feet stay planted while he stands.
  - Run it with `blender -b --factory-startup -P tools/character_fit/gmoves_c5_cantor.py -- cantor`
    (`GM_OUT` = where to write; `CANTOR_ONLY` = clips).
- Fixed at the source, for this rig only (the shared modules are patched in this run's globals, not edited):
  - `gmoves.foot` turned both feet from the left foot's rest line. His feet splay 24 degrees at rest, so his right foot
    stood 24 degrees in. The right foot now takes the mirrored line.
  - `stance_lock` reads a foot's yaw back from each side's own rest line, so the stance plan keeps the idle's splay.
  - His robe's low panels never hold him up when he is lifted to the floor (`LIFT_FREE`). In the game they swing and
    lie on the floor plane.
- The death on the mud (bakes 3-7, c5cantor5). Lying, his hip joints are 0.55 m up (the round body), so his legs must
  reach down to the mud:
  - bake 3's leg loop lifted the whole body again every round by the thigh it had just turned down, and ran away: he
    lay 0.5 m up on his heels, hips bent back 47 (cap 15), hands in the air. Now the body is laid once and the legs are
    solved without lifting it: each shin turns down until its heel rests on the mud; at the knee's 28 (cap 30) the thigh
    turns down with it (hip back at most 10).
  - The lying heels had hovered 6-20 cm since bake 1 for one more reason: the floor probe measured the arms without
    the collarbones and volume helpers, so the hands laid "6 mm over the mud" were 6 cm under it in the key, and the
    last lift raised him 6 cm. The probe now drives the helpers first and takes each vertex's normalised weights.
  - Bake 7 lying (numpy, skinned as Godot does): heels 7-8 mm over the mud, hands 4 mm, back of the chest 12 cm
    (the round back; his robe panels lie under it in the game), hips back 32 mm. **Accepted on purpose:** the back of
    the thighs' cassock is pressed up to 3.4 cm into the mud (gateb's lowest body point -0.024 m in the death): cloth
    flattened on a mud floor. It never lifts him (it is left out of the lying lifts).
- Gate numbers on every 60 fps frame of the exported file (`py4/gateb_cantor.py` in Blender, `gates/gateb_c*.json`):
  caps, elbow rule, wrist, jaw, trunk forward, bell and hands into the trunk, the body's lowest point, turns per frame,
  speed spikes, foot plants and their drift, loop seams, air frames.
- numpy readings of the same file (`py4/bellcheck.py`, `feetprobe.py`, `handprobe.py`, `curveprobe.py`): the bell body,
  the hands, the feet's yaw and soles, and where each clip peaks.
