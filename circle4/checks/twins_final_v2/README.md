# Avarice Twins showcase, review round 2

Branch `tripo-rigs-twins` (not merged), commits d98b24e3, 4a7f087a, 3b459f0a.
Take: the real 4-2 fight (guardian_fight, floor 12, seed 52), both twins, 60 fps, audio, zoom 8, the hero's
sword hidden (`--hide_hero=all`), `--no_loot`, **no `--light`**. Same contents as round 1: every Miser move
(hook, rake), the Waster's (hurl, spill, slam), the shared hoard and tug, the Waster downed and the Miser
enraged on his moves, then both deaths.

Files: `twins_showcase.mp4`, `twins_showcase_contact.jpg` (each move at +0.1/+0.7/+1.5 s),
`strip_miser_all_clips.jpg`, `strip_waster_all_clips.jpg`, `timeline.txt`,
`before_after_light.jpg`, `before_after_round1_vs_round2.jpg` (round-1 frame vs the same beat now; after the hoard round 2 runs 1.2 s later for the added regroup), `hoard_in_game.jpg`, `miser_hoard_page.jpg` (Blender gate B page of the new hoard at the game yaws),
`box_gate.txt` (box height/tilt on every frame of every Miser clip).

## Answers, point by point

1. **Washed-out Miser (HIGH).** The cause was the showcase light, not his material. `--light=2.0` hung an
   extra OmniLight (energy 2, range 9 m) 1 m over him: under it his coat went pale grey and his head white,
   the Waster's crimson went pink and the tiles near white. A plain take with no light flags at the same seed and
   frame shows him the right dark brown (`before_after_light.jpg`, 4.0 s). His material is in line with the
   other Tripo guardians (albedo mean luminance 0.28, the same as the Waster 0.27 and Tallyman 0.25; roughness 0.80,
   not metallic), so nothing in the game changed. The showcase now runs with no `--light`: the game's own 4-2 lighting.
2. **Staging (HIGH).** Regroups now read the camera: for a solo move the acting twin stands in the middle and the
   other is set aside to the camera's left and back, out of the camera-to-actor line. He is held still there
   until the move ends. The hero is placed on the camera side. The hook and rake (6–10 s) are clear of the Waster.
   A regroup was added before the hoard (round 1 went straight from the rake into it).
3. **Death in the barrels (HIGH).** Both deaths are staged on open floor (`_pair_clear_spot`: the spot that
   is 2.4 m+ from the downed body and farthest from walls, layout solids and every breakable). FIGHTCORPSE
   in the log: both bodies lie with nothing of them in a wall or prop (body 0, feet 0, no turn needed).
   Game code: the corpse wall/prop clearance (Enemy turn-then-slide) already treats every solid on layer 1 as
   a wall, and barrels (Breakable, a StaticBody3D on layer 1) included. New test: the Miser killed facing a
   barrel stack 1.73 m into his fall turns 120 degrees off it, slides 0.00 m, no bone of his in the barrels.
4. **Loot on the shins (MEDIUM-HIGH).** The showcase has `--no_loot` (no drops, no key or altar).
   The game did drop on the corpse: `Enemy._drop_loot` spawned at the mob's position, and the Guardian
   key, loot, crystals and altar at the nearest walkable cell to it. Now both go to `Enemy.loot_spot()`: beside the body as
   it will lie (behind its back, to either side of its middle, or past its far end), walkable, clear of it.
   Test: the Miser's drops lie 1.31 m clear of every bone of his body.
5. **Lilac head (MEDIUM).** It went with the extra light. Under the game lighting his bald head reads a muted
   grey. A slight cool cast stays in shadow: the circle's violet ambient on pale skin, the same as on other pale
   mobs there. It is not a material fault.
6. **Box carries (MEDIUM).** Rebaked the Miser (hurl wind-up, slam recovery, hit, rake cut, hoard gather).
   Box gate (Blender, every frame of every clip, box centre and lowest point and turn from the idle hold;
   knee 0.69 m, "low" = under 0.75 m or tipped past 60 degrees while below the idle height):
   - hurl: was 36 low/tipped frames (wind-up dipped to 0.72 m) -> **0** (lowest 0.77 m).
   - slam: the recovery was tipped 51–70 -> **0** outside the strike itself (box on the floor at f45–72 is the slam).
   - spill 22 -> **0**; hoard 42 -> **0** (lowest 0.86 m); hook, rake, hit, idle, walk, run, roar, tug: 0.
   - Last 15 frames of every one-shot: the box ends within 0.04 m of where it started, at hip height.
     The hoard is the only exception: it ends in the raised shield hold (lowest 1.71 m), not low.
   - Death is exempt (he lets the box fall).
7. **Miser inside the downed Waster (MEDIUM).** Game logic: `AvariceTwin._keep_off_brother` eases a standing
   twin out to 1.6 m from the nearest part of his brother's lying body: every death-pose point, his
   legs as well as his head. The showcase regroup also keeps 2.4 m. Tests: placed on his brother's middle he steps out to
   1.53 m; placed by his legs, the same.
8. **Hoard shield (MEDIUM-LOW).** The box is now held up in front of his chest by its handle, toward the hero,
   off his face (head-to-box nearest 0.18 m at the closest frame, never through it). The 4 s hold breathes and shifts
   on 8 keys (lean, chest, turn and arm reach), within caps (0 past-cap frames in all 13 clips). See `miser_hoard_page.jpg`.
   Game logic: during the hoard he used to turn to face his brother, which put the new box toward the Waster
   and away from the foe. He now faces the hero for the hold, standing guard with the box up while his
   brother is shielded behind him. Test: hoarding, he faces the hero (0 degrees off). The showcase regroups
   before the hoard, so it is filmed from his front.
9. **LOW.**
   - The tug chain now runs between the twins' right-hand slots (`chain_hold()`): the Miser's hook
     hand and the Waster's hand, no longer from the hem or ankle.
   - The floating numbers on the downed Waster are the **real fight HUD**, not debug: his revive countdown
     (`AvariceTwin._go_down` -> `counter_label`, with "DOWN, NOT OUT" / "FINISH HIM"). Kept.

## Gates and tests
- Miser rebake: 0 past-cap frames (13 clips), no CAPWARN. Limb gate is the same as before (55 small,
  1.5–3.5 cm: hook/rake arm on trunk, death hands on legs). Feet slide at most 4 cm, all floors clean.
- Godot: import + all 12 groups (+ vfx_aria for the corpse tests): 821 ok, 0 FAIL, 0 SCRIPT ERROR / Parse Error.
