# Avarice Twins, round 3 (take v5)

Branch tripo-rigs-twins, commit 79f17f64. Tests: 823 ok, 0 FAIL, 0 script errors (all 12 groups). Same flags and moves as v4, no --light. Timeline (mp4 s): hoard 11.78, tug 27.03, down:w 34.25, death 47.58 (timeline.txt).
twins_showcase_v5.mp4: 60 fps 1280x720, re-encoded at CRF 24 (26 MB).

1. Hoard shield (about 11.8-17.3 s). In game: while the Miser hoards, the Waster goes to a spot 1.5 m behind him, away from the hero, and stops there in his idle; he no longer chases into the Miser's back and runs in place.
   - In this take: he runs until 13.33 s, then stands in idle until the hoard ends at 16.8 s.
   - No cower clip exists, so he uses idle.
   - Code: scripts/enemies/avarice_twin.gd (_think override, shelter_spot, _shelter).
   - New test (fourth_circle_guardians): "hoarded, the Waster shelters 1.81 m behind his brother (behind 1.00), standing still in avarice_waster_idle".
   - Showcase: before the hoard, the hero (hidden) is placed straight on the camera side, so the Miser and the box face the camera (scripts/main.gd regroup, nxt == "hoard_shield"). See v5_13.8s.jpg and v5_16.6s.jpg.
2. Box bands and hook. Lifted through their embedded textures only, with no emission (twins_box.glb, twins_hook.glb).
   - Box: base colour x1.3 + 0.045 (mean 0.20 -> 0.31); metallic x0.55; roughness floor 0.42.
   - Hook: base colour x1.35 + 0.05 (mean 0.14 -> 0.24); metallic x0.5; roughness floor 0.45 (it was mirror-smooth).
   - In game, at the same camera: box mean luminance 12.8 -> 29.5 /255 (median 7 -> 29). See box_hook_before_after.jpg.
3. Enrage tint. This uses the Calf branch's opt-in hook, copied byte for byte from tripo-rigs-calf 77e8925f:
   - scripts/enemies/miniboss.gd: MiniBoss.enrage_blush() returns ENRAGE_BLUSH; _enrage() calls model.blush(enrage_blush(), ...).
   - scripts/enemies/avarice_twin.gd: AvariceTwin.enrage_blush() returns TWIN_BLUSH = Color(0.95, 0.62, 0.55) (the stock is 0.62, 0.20, 0.17). It applies to both brothers.
   - Other guardians are unchanged.
   - New test: "the Miser's berserk flush is his lighter own (x0.95 red, x0.62 green ...)". See v5_34.4s.jpg and v5_34.9s.jpg.
4. Enraged solos. The regroup spot with his brother down moves 1 m toward the camera when that spot is walkable and still 2.4 m clear of the body (--enr_toward, default 1.0, in scripts/main.gd). See v5_40.2s.jpg and v5_44.6s.jpg: he stands clear of the downed Waster, not over him.
