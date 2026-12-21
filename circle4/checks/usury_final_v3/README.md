# Madame Usury: round E, the sleeve flecks (rig b51, bake k18)

Branch `tripo-rigs-usury`, commit 248f22f7 (on top of b7635161). The clips are k17's keys, unchanged and rebaked on the new rig. The clips glb and guardian events came out byte-identical.

## What the flecks were

They were not a duplicate arm baked under the cloth. Ray tests from each upper arm's axis on the raw Tripo mesh find **one** surface along the whole upper arm. Her slim sleeve is a closed shell standing clear of her side from about z 1.78 down, and the trunk lies 2-10 cm beyond it. So there was nothing to delete there.

The second layer was ours: the rig's `fused_arm` step, which runs after the weights inside `rig_a.py`.

- **Its `arm_fin` deleted the sleeve's whole medial wall.** That is 730 faces: everything on the upper arm facing her middle.
- **Its inner tube stood in for that wall.** The tube is built round the shoulder-to-elbow joint line. That line runs only 1.2-2 cm under the outer side of her sleeve, and the tube's 2 cm minimum radius put it on or just outside the sleeve there.
- **What you saw:** ragged holes along the sleeve, with the tube showing through them as pale plates. Where the tube crossed the sleeve, it stood proud.

Tests behind this:
- b34 (`fused_arm` off): sleeves perfectly smooth, but long strands web the armpit.
- b36 (no tube): the same tears, now black holes.
- b37 (no wall): unchanged.

## The repair (in `rig_a.py`, so every rebuild keeps it)

1. **`geo_arm`.** When the band is split into arm and trunk, every vertex of the sleeve's own shell goes to the arm, whatever the heat solve gave it. That means the first surface out from the arm's line, facing away from it.
2. **`arm_fin` `x_max` 0.205.** It now removes only the medial wall where it actually lies on her side (the fused part under the armpit): 427 faces. The rest of the sleeve stays whole.
3. **`tube_shrink` 0.018.** Each tube ring is drawn 1.8 cm in toward its own middle, so it sits wholly inside the sleeve.
4. **`tube_prune`.** Tube faces covered by the arm's own hull within 3.5 cm, or lying within 2 cm outside it, are deleted: 586 of 1344. What remains sits only in the opened crease.
5. **`bridge_cut`.** As the last step before export, it opens armpit faces (|x| 0.12-0.32, z 1.45-1.86) whose corners pull apart between arm and trunk (arm shares 0.25 or more apart): 33 faces.
   - Faces stretched over 3x at raise 90: 403 in b34, 86 in b40, 4 now. The 4 are at the elbow, as in b20.

## Proof

- `raise_before_b20_untextured.jpg` / `raise_after_b51_untextured.jpg`: static raises 0, 60, 90 and 110.
  - Views: front, own side and game camera, for both arms.
  - Before: plates and ragged flaps along both sleeves, and at rest the tube shows as a bar down the sleeve (side views).
  - After: the sleeves are whole at every angle, the armhole rim is clean in the side views, and there are no strands.
- `raise_before_b20_textured.jpg` / `raise_after_b51_textured.jpg`: the same pages textured.
- `hands_f85_*`, `contract_f40_*`, `swipe_f40_*`: clip frames, before and after, 0.4 m close-ups. The pale plates across the sleeve are gone.
- **Not fully clean, in close-up only:**
  - With the arm forward or hanging, a ragged lip remains where the sleeve meets the bodice at the armpit.
  - There is a dark notch at the back of the hanging arm's armhole (contract f40, `cl_game`). The b20 "before" has the same notch at rest.
  - `caps_gamecam_k18.jpg` shows these from the game camera (x2), where they read as small dark marks at the shoulder tops.
- **Legs through the gown (stocking gate):** unchanged from k17.
  - Bad frames at the game-pitch views: 0 for walk, run, hit and death.
  - The side_l count is the same as k17's. `legs_*_k18.jpg`.
- **Gates (k18):** all match k17.
  - limb: pre-existing death arm-to-trunk overlap, 2.9 cm (was 2.8).
  - face: 0.
  - rules: sh>85 none.
  - keys: 0 flagged.
  - curves, pops and seam: same as k17.
- **Tests:** her groups plus vfx_lilith, vfx_lazarus, vfx_abbess and vfx_bellringer gave 812 ok and 2 FAIL. Both are the known coop flake.
- **Showcase** (`usury_showcase.mp4`, `usury_showcase_contact.jpg`, `timeline.txt`): roar (fight open), signed contract, collection hands, ledger swipe, hit, then death.
  - Same flags as round D: `--hide_hero=all --no_loot --hit_shove=2 --zoom=8`, seed 52, floor 21.
- `gate_strip_*.jpg`: every clip at the game pitch from the k18 gate pages. `strip_*.jpg` are the take's movie strips.
