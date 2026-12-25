# Ajvar greatsword idle: "resting low" (DepthsOfHell combat-fairness 4a07f980)

AMSA (2026-12-25 playtest): the 2H/greatsword idle "looks weird af". The old idle held the
blade straight out at the belly. The new idle rests it low: both hands at the belt by his
right hip, the elbows bent and in, the blade across his body and steeply down, the tip a
hand above the floor past his left foot.

Commit: combat-fairness 4a07f980 (parent 6d302b3b). Two files: assets/characters/ajvar/ajvar.glb
(re-baked) and tools/character_fit/clips_ajvar.py.

## Tip heights (lowest sword point minus lowest body point, over all keyframes, metres)

| clip | b5f0357d glb (shipped) | first bake of b5f0357d's code (0.45,-0.55,-0.62) | bake 1 (Idle aim on walks too) | this bake (4a07f980) |
|---|---|---|---|---|
| AJ_Idle@greatsword     | +0.148 (straight-out guard) | -0.363 | +0.080 | **+0.080** |
| AJ_Walk@greatsword     | +0.024 | -0.485 | -0.042 | **+0.113** |
| AJ_WalkBack@greatsword | +0.039 | -0.484 | -0.041 | **+0.116** |

Guard to thigh, closest crossguard vertex to a skinned thigh vertex, over all keyframes (m):

| clip | b5f0357d glb | first bake of b5f0357d's code | this bake |
|---|---|---|---|
| Idle     | 0.630 | 0.188 | 0.172 |
| Walk     | 0.306 | 0.060 | 0.140 |
| WalkBack | 0.383 | 0.189 | 0.228 |

Bake 1 and this bake's numbers come from Blender (run_final.py "TIP" lines, the evaluated
meshes). The b5f0357d and first-bake numbers, and the guard to thigh distances, come from
numpy only (no render). The body is skinned from the glb (linear blend) and KayKit
sword_2handed hangs at handslot.r. That numpy measure gives exactly the Blender TIPs on this
bake's glb (0.080 / 0.113 / 0.116), so it is checked against Blender.

Note: b5f0357d's clips_ajvar.py already had the resting-low aim (0.45,-0.55,-0.62), but its
ajvar.glb was never re-baked: it still held the old straight-out guard. Baked, that aim puts
the tip 0.36 m (Idle) and 0.49 m (walks) under the floor.

## The change

- Idle: blade direction (0.65, -0.5, -0.40). It turns further across him and flatter than
  (0.45, -0.55, -0.62).
- Walk/WalkBack: greatsword() is the shared hold for Idle, Walk and WalkBack (Run returns
  early with its own carry), so the new aim reached the walks. In bake 1 the walks' tips went
  4 cm under the floor at the low point of the hip bob. So the walks only get the hands 3 cm
  higher and a flatter blade (d.z -0.32). That gives tips +0.113 / +0.116, with the guard 14 cm
  or more from the thighs.
- Run@greatsword: unchanged (blade over the left shoulder).

## Track check vs b5f0357d's ajvar.glb

- 128 clips in both. Only AJ_Idle, AJ_Walk and AJ_WalkBack@greatsword change, and only arm
  bones:
  - Idle: hand.l 73.5 deg, hand.r 59.8, lowerarm.l 53.7, upperarm.l 47.1, upperarm.r 25.8, lowerarm.r 1.8
  - Walk: hand.l 96.7, lowerarm.l 66.8, hand.r 66.2, upperarm.l 48.0, upperarm.r 29.2, lowerarm.r 2.9
  - WalkBack: hand.l 69.9, hand.r 61.6, lowerarm.l 52.8, upperarm.l 44.2, upperarm.r 26.9, lowerarm.r 2.6
- No translation key changes (0.00 cm). Largest world joint move 24.2 / 23.1 / 23.3 cm
  (finger_2.r); spine, legs and root untouched.
- The other 125 clips (Run@greatsword included) have the same channels and the same key
  times. Values match within 2.8e-5 (under 0.01 deg); 24250 of 27642 channels are bit-exact.
- Mesh 1, primitive 1, skin 1 (74 joints), material 1, images 2, nodes 76: all the same.

## Files

- sheet_<clip>_<view>.png: top row old, bottom row this bake, 5 frames each.
  Idle: old = b5f0357d's straight-out guard. Walk/WalkBack: old = bake 1 (the Idle aim on
  the walks, tip 0.04 under).
- frames/: the single strips (…_final = this bake, …_b5f0357d, …_bake1), plus Run (unchanged).

Renderer: Blender (Steam build, 5.x series), Eevee (BLENDER_EEVEE_NEXT), via tools/character_fit/fit_ajvar.py
render(); front/side/back views, 640 px tiles. No new renders were made for this page.

## clips_ajvar.py diff (b5f0357d -> 4a07f980)

```diff
diff --git a/tools/character_fit/clips_ajvar.py b/tools/character_fit/clips_ajvar.py
index 54e1cb5d..6d5f7e18 100644
--- a/tools/character_fit/clips_ajvar.py
+++ b/tools/character_fit/clips_ajvar.py
@@ -191,9 +191,16 @@ def greatsword(P, F, role, s):
     # straight out, "weird"): both hands at the belt by his right hip, the
     # elbows bent and in, the blade across his body and steeply down, its
     # tip a hand above the floor past his left foot. The flat keeps the old
-    # pose's turn (the slot's x level, square to the blade).
-    d = F.w((0.45, -0.55, -0.62))
-    two_hand(P, F, F.p((-0.1, -0.34, -0.36 + 0.01 * s)), d, -0.14, pole_r=(-0.6, 0.6, -1), pole_l=(0.7, 0.5, -1),
+    # pose's turn (the slot's x level, square to the blade). Measured on the
+    # built rig: (0.45, -0.55, -0.62) sank the tip 0.36 under the floor, so
+    # the blade turns further across him and a little flatter (tip ~0.07 up).
+    # Walking, the hips' bob and the forward knee need more room: the same
+    # pose with the hands 3 cm up and the blade flatter (at -0.40 the walks'
+    # tip went 0.04 under the soles and the guard sat on the leading thigh).
+    walk = role != "Idle"
+    d = F.w((0.65, -0.5, -0.32 if walk else -0.40))
+    gz = -0.33 if walk else -0.36
+    two_hand(P, F, F.p((-0.1, -0.34, gz + 0.01 * s)), d, -0.14, pole_r=(-0.6, 0.6, -1), pole_l=(0.7, 0.5, -1),
              ax2="x", d2=F.w((0.55, 0.45, 0)))
 
 
```
