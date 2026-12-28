# Gideon's field: edge haze / fog at the game camera (W1, gf_arena, 2026-12-29)

Fix: **gideon-fight-arena 7eb16be9** (`scripts/world/field_of_two_weeks.gd` only). Before = bc59eaa4 (same field code as nb 40782dc8).
D3D12 Forward+, game camera (38 deg, zoom 8), 1280x720, Gideon and the hero standing in the field. Left = before, right = after.

- **Found:** the game camera shows both. With the fight near the camera-side edge (`*_near`, about 15-17 m out), fight 1 had a
  pink/red haze over the lower quarter of the screen and fight 2 a heavy green-grey fog over the lower half, up to the hero's feet.
  The far side (`*_far`) and the middle (`*_mid`) were already clear. The cinematic look (environment fog, vignette, SSAO/SSIL,
  grade, bloom, embers) was already all set aside in the field ("all", 2a40dbe9: FIELD_LOOK `in fog false ... vignette false`),
  so the haze is the field's own fog sheets (field_fog.gdshader), not post.
- **Changed:** fog pushed out toward the ring (fight 1 15/27 -> 18/31 m, fight 2 13.2/24 -> 17/29 m), fight 1's red far glow
  halved (glow 0.4 -> 0.22, fog_far less red), fight 2's haze over the middle 0.055 -> 0.025, the top three fog sheets thinner
  (from the game camera a high sheet lies over ground nearer the middle, so they drew the fog in over the fight).
- **After:** fight 1's edge shows no pink haze. Fight 2 keeps a light fog along the bottom edge, with the fight clear.
- `p1_wide`/`p2_wide` in finals_nb are zoom 24 (not the game camera); not re-filmed.
- Tests: gideon_field_arena 43 ok, 0 FAIL, 0 SCRIPT ERROR, 0 "ERROR:" (ALL TESTS PASSED). Stills: 0 script errors; the fight-2
  stills each log one engine `get_meta 'ghoh_aura'` ERROR from the HoH mob script, the same before and after.
