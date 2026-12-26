# The Cantor of the Sullen (G5-4) - gate B: clips (c5cantor4, 2026-12-25)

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

## Status (WIP, 2026-12-26 00:06Z)

- Steps 1 (F2) and the blink check are done (above).
- Clips: bake c1's gate numbers were clean on caps, elbows, wrists, jaw and trunk lean. They showed four faults, all
  fixed in the builder:
  - his right foot stood 24 degrees in, so the left floated 2.5 cm (a gmoves.foot mirror slip on his splayed rest feet);
  - in the death the rigid robe panels and the hands held him up off the floor;
  - Mud Wave's wind-up was as fast as its blow;
  - the hit peaked at 19 %.
- Bake c2 waits in the Blender queue (no rendering while AMSA is at the PC). Its numbers, the clip table and the clips
  glb follow in the next push.
- The Godot gate B shots (898 images at the game camera with the game springs on, render queue row A4) wait for the
  render window.
