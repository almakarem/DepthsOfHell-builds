Lilith r148: the pale patch inside the right armhole (one item), plus the showcase video
=====================================================================================

Versions
- Rig: build r193, tripo-rigs 585a20f. Texture paint only: the bones, vertex positions, weights, faces and UVs are the same as r185 (c483b06). Proof: `proof/rig_identity_r185_vs_r193.txt`.
- Clips: unchanged (lilith-clips c0e66c2, baked on r185). They need no re-bake because the bones and weights are unchanged. lilith-clips 82dd066 merges tripo-rigs 585a20f.
- Lining audit (r193): 0 px outside the cuff (r185: 1 px), 0 shards.
- Tests: the ten tests (guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, first_circle_guardians, guardian_clips, clip_events, guardian_death_props) passed in both worktrees: `proof/lining_audit_and_tests.txt`.
- Not committed: lilith_tripo_lilith_Color.jpg. Godot rewrites it from the glb on import, and the rig build writes the colour only into the glb. Earlier rounds did not commit it either (last commit at r94).

The item: a pale grey-white patch on the robe inside the raised right arm's armhole (ashstep f32-40, front, medium close-up)
- Cause: the robe's side wall, seen through the armhole, kept Tripo's grey-mauve paint (about 0.33/0.26/0.30). The review renderer (Workbench, studio light) draws it pale.
- Fix (rig_a.py, FEAT `armhole_in`, switch `LIL_PIT_IN`, off = the old paint): every robe face round the inside of the right armhole is painted the robe's own purple in shadow (0.20/0.16/0.18). The texture's light and dark are kept but held near even. The paint fades smoothly per vertex over an ellipsoid round the armhole, so there is no hard edge. It is laid on after the inner lining is built, so the lining texture is unchanged.
- Before | after:
  - `pages/ashstep_f24-48_front_game_mcu_before_r185_after_r193.jpg`: f24-48, front and game, medium close-up.
  - `proof/armhole_r_ashstep32_36_40_front_3x_three_renderers.jpg`: f32/36/40 at 3x in three renderers.
- Result:
  - In EEVEE (PBR, close to the game) the inside now reads as a dark purple recess. The hard-edged first try, which painted a box, was rejected for that reason.
  - In the review renderer with the glb's own roughness (0.8), the inside is a smooth, darker purple. That renderer shows no white patch before or after.
  - In the review renderer as used for gate B, the grey patch is now dark purple. A thin pale streak remains where the wall meets the camera edge-on (f36-40). That streak is Workbench's specular: the renderer uses its default roughness 0.4, not the glb's 0.8, and paint cannot remove it.
    - Proof: `pages/review_renderer_glb_roughness_before_after.jpg` and the 3x page.
    - Pale-pixel count in the armhole crop, f24-48 front: 25935 -> 21487 (`proof/pale_pixels_ashstep_front.txt`).
  - Suggestion, not done here: have clip_frames.py use the glb's roughness. It would change every review page, so it needs the coordinator's agreement.

Other clips, right arm raised (before | after, front, game, side)
- `pages/right_arm_raised_pyre_skycurse_before_after.jpg`: pyre 20/29/45, skycurse 30/41/80. The side views show the biggest gain: the grey-white inside is now a dark recess.
- `pages/right_arm_raised_roar_charms_before_after.jpg`: roar 40/49/90, charms 20/37/55. In charms the right arm stays low (raise under 40) and the armhole is hidden, so it is unchanged.
- `pages/right_arm_raised_idle_twigs_ashstepin_before_after.jpg`: idle 0 (rest), twigs 40, ashstep_in 10. At rest the area under the arm reads as a soft shadow, with no edge.
- `pages/eevee_pbr_before_after.jpg`: the same frames in EEVEE.
- Nothing else in the set changed. Gate A and the gate B pages of r147 still stand (same bones, weights and clips).

Showcase
- `lilith_final.mp4` (66 s, 1280x720, 60 fps):
  - Part one is the in-game guardian fight on r193, with sound (Godot --write-movie, guardian_fight, --mob=lilith --full_volume), 32 s.
  - Part two is an EEVEE turntable of all 16 clips at medium close-up at game speed, with back faces culled and the video_l.py lighting, 34 s.
- The same file is at LIVE_lilith/lilith_final.mp4.
