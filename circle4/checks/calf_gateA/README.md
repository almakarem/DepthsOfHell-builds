# Golden Calf: gate A (build b10)

Rig: `assets/characters/guardians/golden_calf/golden_calf_tripo.glb` on branch `tripo-rigs-calf`. It is built by `tools/character_fit/rig_calf.py` from `tripo-models/characters/c4_golden_calf.glb`. The sheets come from `tools/character_fit/gate_calf.py`.

Gate A only: no clips are keyed. Armature `Rig_Calf` has 45 deform bones. The caps, chains and gate switches are stored in the armature extras (`joint_caps`, `chains`, `gate_switches`).

## Frame and scale
- He faces -Y, +X is his left, and the ground is at z = 0.
- He is 2.2 rig units long. At the game scale of 2.2 (mobs.json scale) he is about 4.8 m long, the size of the swill-hound stand-in.
- The mob_models entry still points at the stand-in. Wiring the rig in is gate B.

## Mesh audit (raw: 31907 tris, 42343 verts, one material with 2048 px maps)
- **Welded:** 16691 verts, with UVs kept. Degenerate faces and loose verts were dropped.
- **Islands:** 126, all kept. Nothing was removed: `audit_b10.json` shows 0 cm² of raw surface off the rig.
  - The main hide, about 10.5k welded verts, carries the fused horns, ears, tail and legs. The four legs are separate.
  - 4 horn wraps and 2 eyes, each 100% on the head.
  - 26 chain pieces in 5 chains:
    - la: outer left, with the ring;
    - lb: inner left, with the medallion merged in;
    - lc: the long left chain;
    - ra: outer right, with the bell;
    - rb: the long right chain, 9 pieces.

    Each piece rides one spring bone whole: `spring_chain_<x>_1..3`, parented to the head.
  - 88 coins, 4 small bits and 1 tuft strand. Each takes one weight set (the mean of the 12 nearest hide verts), so they move rigidly with the hide.
- **Holes:** 22 small loops (3-6 edges) on the main hide around the legs were filled with centre fans (UVs averaged). One 1-edge loop and one 2-edge loop are left open. The coins' open rims are not holes and were left alone.
- **Final mesh:** 0 unweighted verts, at most 4 influences, 0 islands under 20 verts. The backface-culled see-through check (`audit_seethrough_b10.jpg`) shows no holes in any of the 14 combined poses.
- The handoff `mesh_audit/audit.py` works on arms and clips, so it does not fit a quadruped with no clips. A quadruped version (coverage, islands, edges, influences, extras) produced `audit_b10.json`.

## Skeleton
- **Spine:** root (non-deform) → hips → back → front, then neck_1 → neck_2 → head. There is no jaw; the mouth stays shut.
- **Tail:** a tail bone plus spring_tail_1..4.
- **Fore legs:** scapula → fleg (shoulder) → fleg_fore (elbow) → fleg_paw (carpus) → fleg_toes (fetlock).
- **Hind legs:** upperleg (hip) → lowerleg (stifle) → foot (hock) → toes (fetlock).

## Caps (degrees, stored in the rig)

| bone | cap |
|---|---|
| hips / back | pitch ±12, yaw ±12, roll ±8 |
| front | pitch ±12, yaw ±15, roll ±8 |
| neck_1 / neck_2 | nod -15..20, turn ±15, tilt ±10 |
| head | nod -20..35, turn ±25, tilt ±15 |
| tail | lift -5..60, yaw ±15 |
| spring_tail | swing ±30, fwd 5, back 40 |
| scapula | flex ±10 |
| fleg (shoulder) | flex -20..25, out -8..12 |
| fleg_fore (elbow) | flex -10..80; + swings the forearm forward and up |
| fleg_paw (carpus) | flex -110..5; - folds back |
| fleg_toes (fetlock) | flex -60..25; - folds back |
| upperleg (hip) | flex -30..40, out -8..15 |
| lowerleg (stifle) | flex -45..25; - takes the hock up and back |
| foot (hock) | flex -15..70; + closes the hock, cannon forward |
| toes (fetlock) | flex -60..25 |
| chain springs | swing ±40, back 20 |

Forbidden in clips: stacking every joint of one leg at its caps (the all-caps columns on 32). The fore stack brings the hoof to the muzzle, and the hind stack is a horizontal kick.

## Weighting
1. Bone heat runs on a 2 cm voxel proxy and is carried to the hide by nearest-polygon interpolation.
2. The tail chain is laid out by segment distance, with a rump share near the root.
3. Leg masks keep the elbow, humerus, scapula and thigh off the barrel. The lost weight goes to the trunk.
4. The trunk's bands are smoothed wider (20 passes) above z 0.58.
5. The neck and head are blended along slanted planes at each joint.
   - The throat strap's brisket end stays on the chest.
   - No neck or head weight sits behind the neck_1 plane.
6. A midline fade keeps one leg off the other side. Between the forelegs, the brisket fade runs out to the leg.
7. The spine's share is laid out by position along him: front, back, hips.
8. The horns are 100% head and fade into the poll over 10 cm.
9. A final 10-pass smoothing covers the upper neck and withers.

## Numbers (report.json)
- **Single bones:** horn drift is 0.00 cm everywhere. The chains are rigid per link (x1.00).
- **Hind legs:** worst x3.2 (fetlock fold 60). The hocks bend the right way.
- **Neck and head:** worst x4.3 (neck_1 nod down 20, at the withers plate seam).
- **Fore legs:** worst x6.6 at the brisket inner armpit (±0.1, -0.34, 0.45), on fleg back 20. Under the chest, it cannot be seen from the game camera.
- **Combined moves:** worst x11 on stomp rear and x9 on gallop extend, all at the brisket/armpit. On charge and gore the neck armour gaps open, x6. Textured, they read as plates sliding (`stretchcol_gait_b10.jpg` shows where).

## Self-review
- I opened every sheet, plus stretch-coloured debug pages for the fore leg, neck and head.
- From the game camera, every pose reads clean.

## Independent reviewer: flags and actions
1. **Elbow 80: a fold under the forearm and behind the elbow (x5.2).** Under the body, so the game camera does not see it. Left as is.
2. **The bell/long chain swung 40° forward crosses the cheek and clips it.** Confirmed on ra and lc. Gate B: the Godot spring bones need a head collider sphere, or a forward limit near 20°.
3. **and 4. The all-caps stacks are extreme: the fore hoof reaches the muzzle, and the hind leg kicks out horizontally.** They are now listed as forbidden in clips (above).
5. **Red stretch at the neck armour gaps and the elbow/belly in gallop and charge.** Confirmed. On the textured renders it reads as plates sliding. Minor; left as is.
6. **The left hock closing at 70 shows a small crumple: x2.84, against x1.75 on the right.** The heat weights are not symmetric on an asymmetric mesh. Two edges, close-up only. Left as is.
7. **The combined poses sink 4-9 cm into the ground.** The gate poses do not move the root. This is a gate B item: root height and foot plant in the clips.
8. **Sheet framing: the leg sheets' gameo row often shows the far side.** A sheet issue, not a rig fault. The other rows cover those poses.

## Faults that remain
- **Brisket and armpit (±0.1, -0.34, 0.45):** stretch up to x6 on single fore-leg caps and x9-11 in the stomp rear and gallop extend stacks. Hidden under the chest from the game camera. A wider brisket fade made it worse (tried in b11).
- **Neck armour band gaps open on a full head drop (charge, gore):** reads as plates sliding.
- **The groove under the tail is painted grey/white:** Tripo had no view of it. It shows only from behind when the tail lifts 60. Texture, close-up only.
- **The chain springs need a head collider in Godot (gate B).**
- **No jaw:** the mouth stays shut.
- **No Godot import was run in this gate.** The glb is not wired to mob_models yet.
