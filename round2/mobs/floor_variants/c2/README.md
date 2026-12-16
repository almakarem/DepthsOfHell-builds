# Second Circle (C2) floor variants

DepthsOfHell branch `tripo-mobs-fv-c2`, rebased on tripo-mobs fad2574a. The variants are wired in `data/mob_models.json` as tripo "floors" blocks.

All changes are albedo only (no emissive anywhere). The paints are new albedo files made by script from the shipped Color maps (`tools/mob_tripo/fv_c2/fv_paint.py`). The pieces are built in Blender (`tools/mob_tripo/fv_c2/fv_pieces.py`).

**Start here:** `c2_lineup_z8.jpg`. It shows, in game on the real C2 floors under the floor's own light (no key light), z8 game camera, CURRENT vs VARIANT for every line. The last two columns are an extra view: from behind at z8, or z12. The full frames are in `ingame/` (`cur_*` and `var_*` at z8, z12 and z8 back; attack poses at z8). `look_blender.jpg` holds the earlier Blender look renders.

## Lines

| # | mob | floor key | what changes | new files |
|---|---|---|---|---|
| 1 | skel_warrior | c2 | storm-wet slate bone; helm and pauldron tinted blued gaol iron (#8b95a3); iron prisoner's collar with a blank verdict plate on the chest | mb1_c2_bone.jpg 658 KB, mb1_c2_collar.glb 39 KB (700 tris) |
| 2 | skel_rogue | c2 | the same C2 bone; hood and scarf tinted ink blue-black (#4a5266) | (shares mb1_c2_bone.jpg) |
| 3 | knight | c2 | storm-blued plate (skin, leather and rust edges kept); torn ink-black tabard with a pale struck-through bar (alpha-cut tears) | mb4_c2_plate.jpg 608 KB, mb4_c2_tabard_knight.png 146 KB, mb4_tabard_tripo.glb 943 KB (body + tabard, 708 verts / 1248 tris added) |
| 4 | cultist | c2 | robe re-dyed ink blue-black, hem near black; sealed oath scroll with red wax at his left hip (rigid, on hips) | mb2_c2_cultist.jpg 479 KB, mb2_c2_scroll.glb 38 KB (328 tris) |
| 5 | lost_soul | c2 | drowned: cold blue-green skin, wet dark hair, shroud soaking to teal at the hem | mb7_c2_lost.jpg 531 KB |
| 6 | soldier | c2 | blue-grey court tabard (the knight's tabard mesh, its own paint) | (shares mb4_tabard_tripo.glb) |
| 7 | soldier | 2-5 | the tabard in bone-white with a black bar | mb4_25_tabard_verdict.jpg 42 KB |

**Other repo changes:**
- `mb4_tripo.glb` is texture-shared (3.86 MB to 717 KB; the files are `mb4_body_Color.jpg`, `mb4_body_Normal.png` and `mb4_body_malakar_hands.png`).
- MB1's `mb1_iron_rust` is now one file, `mb1_body_mb1_iron_rust.png`. With it, mb1_helm.glb went from 233 to 152 KB and mb1_pauldron.glb from 86 to 9 KB, and its entry is gone from MOB_TEX_SHARED_KNOWN.

## Gates

### Godot

One glock hold, with `--only=floor_variants,mob_tex_shared,guardian_tripo,mob_models,own_clips_only,second_circle_mobs,variety,warmup`:
- ALL TESTS PASSED;
- 0 SCRIPT ERROR or Parse Error;
- 0 "couldn't resolve track";
- no blend-shape-count drop in the import log.

### No emissive

No emissive factor or emissive-strength extension appears in any new or modified glb. MobModels.paint also turns emission off.

### Tabard (skinned, knight and soldier)

**vgate, every frame** (`gates/vg_tabard_knight.txt`, `gates/vg_tabard_soldier.txt`):
- 0 crossings with trunk, hips or legs in every clip.
- Stretch stays between 0.40 and 1.39.
- The arm crossings left are inherited. The shipped knight's arms already cut his own chest armour:
  - left arm in every clip: 266 to 389 faces;
  - right arm in Bash: 201.

**Gate A:** `gates/gateA_tabard_*.jpg`, covering hips, spine, chest, and both upper and lower legs.

**Gate B close-ups:** `gates/gateB_tabard_knight.jpg` and `gates/gateB_tabard_soldier.jpg`.

### Collar, rigid (`gates/rg_collar.txt`, `gates/collar_closeups.jpg`)

- 0 crossings in 8 of 10 clips.
- The exceptions are Cut f34 (38) and JumpChop f34 (11). In both, his right upper arm and shoulder sweep over the collar, and that arm already crosses the shipped trunk in the same frames (26 to 27 faces).

### Scroll, rigid (`gates/rg_scroll.txt`)

- 0 crossings in 10 of 11 clips.
- Death f104 shows 12 crossings with the robe while he lies on the ground.

### Face check (face_occlusion)

| case | result |
|---|---|
| collar alone (`occ_collar.txt`) | max 8.7%, PASS |
| scroll alone (`occ_scroll.txt`) | 0%, PASS |
| cultist with all props, c2 | PASS, the same as base |
| skel_warrior with all props, base and c2 (`occ_skel_warrior_allprops_*.txt`) | FAIL by the same count (1748 frame-views) in both. The helm covers the head box by design; the collar adds nothing. |

## Flags

- **Collar:** the Cut and JumpChop f34 crossings come from the arm and are inherited (see above).
- **Scroll:** the Death f104 crossings happen only while he lies on the ground.
- **Soldier tabard (lines 6 and 7):** from the front the tower shield hides it. It reads from the side and behind (see the back columns). In the soldier's Death the tabard dips about 5 cm under the floor at f143, while he lies flat.
- **skel_warrior / skel_rogue bone:** under the cold C2 floor light it reads as dark slate with a blue cast (lineup rows 1 and 2). The Blender render under neutral light shows a grey slate. Please judge whether it is too blue in game.
- **2-5 verdict tabard:** from behind under the 2-5 candle light, the black bar reads as dark stripes on bright bone-white.
- **lost_soul:** the first in-game pass missed it, because fv_wire put its block on the wrong mob (lost_soul's tripo entry is a single line). This is fixed, and the stills here are from after the fix.
