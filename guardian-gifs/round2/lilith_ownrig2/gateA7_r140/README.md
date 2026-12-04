Gate A7 on Lilith r140
======================
Rig: r140, build file r144.glb. Its md5 (b1b1fafd...) matches the committed `assets/characters/guardians/lilith/lilith_tripo.glb` on tripo-rigs 64758a4.
Clips: `scratchpad/gB/r140.glb`. Its md5 (2971a459...) matches `lilith_clips.glb` on origin/lilith-clips fdb49c3.
Nothing was rebuilt, committed or pushed for this set.

- `sheets/`: item 1, the full gate A set (27 sheets).
- `item2_stretch/`: item 2, the stretch behind the right armpit (back, side and game views, 3x, worst edges marked).
- `item3_outline/`: item 3, the outline of the old opening (side view, 3x).
- `scripts/`: the scripts that made items 2 and 3.
  - `a7.py`: Blender. Poses, stretch, visibility, renders.
  - `a7mark.py` and `a7open.py`: PIL. Builds the sheets.
