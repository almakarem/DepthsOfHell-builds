# The Sullen Hand: game-side read pass (12-29)

- **Branch:** `c5-hand-read` = origin/c5-light `b342a672` + origin/c5-rig-sullen-hand `c4b9968f`, then the read pass. Tip `202af43b`, pushed.
- **No glb change:** body `4deb5b24d2273d4b384554a5edba27c5`, clips `75ae96a94aa97ef0a0754b493becf5a8`, as passed (`r2/md5.txt`).
- **Changed:** data and C5 code only:
  - `data/mob_models.json` "sullen_hand"
  - `scripts/world/sullen_hand_body.gd`
  - `scripts/world/hands.gd` (passes the hold)
  - `tests/c5_hand_tests.gd`
  - `tools/c5hand_take.gd`
  - MERGE_NOTES
- **Shared files:** none changed.
- **Diff from origin/c5-light:** it also carries what c5-rig-sullen-hand brought from circle-five (that is the brief's merge). crossing.gd and fifth_rules.gd are not in it. Their fill-energy conflict (0.35 vs 0.56) came up only on the local take tree, which took c5-light's 0.56.

## What changed

- **Scale 1.7** (it was 1.3). The Hold is keyed round a leg of r 0.085 x scale (0.1445 m). grab_leg puts the leg's axis 4 mm nearer the palm than that (grip `leg_r` 0.1405). It lifts the whole hand by `lift` -0.01 (rig), so the palm lies on his boot just under the cuff's flare.
- **Contact,** checked in c5_sullen_hand against his own boot surface. The surface is CPU-skinned from his skeleton, and it matches the drawn pose there: the foot is 0.0000 m from its follower. At 4 frames of the hold:
  - palm 0.45-0.52 cm off the boot (limit 1.2)
  - thumb 1.8 mm clear (limit 4 mm in)
  - the rest 4.5 mm clear (limit 1.5 mm in)
  - palm toward the camera 0.94
- **The lift band is narrow:** about -0.015 to -0.01 rig.
  - Lower, his ankle bulges (r 0.16 at 9-12 cm) and catches the thumb.
  - Higher, the palm comes off the cuff.
  - The palm gap also varies a few mm from run to run (the hold's settle). Hence the 4 mm shift: it gives margin on both sides.
  - 1.8 was not tried.
- **Forearm:** 19.5-21.3 cm above the churn's surface. The cut end is at -0.089 (rig) on every checked frame.
- **The churn** at the held foot, for the whole hold. Ground VFX only, no light. It fades as the hand sinks.
  - GressilFx.filth_sheet with the FOUL look, boiling harder, at y 0.055: the olive patch with a pale tide line.
  - GressilFx.bubbles: small, round the patch's edge. In r1 they were 0.18 m black balls over the hand (`r1/`).
  - A FifthMobs.ripple ring every 0.5 s.
- **Status cue:** the existing HUD Rooted cue (Hands.at → Player.root, and its sting). The hand now holds as long as he is rooted.
  - `r2/hand_6_leg_yaw45_hud.png`, `r2/hud_status_x4.png`: Rooted "2s" beside Stain.
- **Look:** hand body albedo x2.0 (it was x1.5), with the wet rough map. No emission.
- **Glow guard** at the game stills. The hand's pixels: p95 48-59, max 53-83. His head and horns: p95 62-71, max 76-86. The hand is never brighter than his head and horns.

## How it reads (take r2)

- The take ran on a local tree only: `c5hand-light-take` = next-build's Lighting keys (fe70b8c8) + this branch. It was never pushed.
- It ran Forward+ D3D12 at 1280x720, with its own APPDATA, nothing saved.
- r2 was shot at leg_r 0.1445. The final 4 mm shift is ~0.1 px at the game camera.
- **What you see at the game camera:**
  - The olive churn marks the held foot at all three yaws.
  - At yaw 45 and 90 the pale clasp on the boot reads at x3.
  - At **yaw 0 it is smaller, beside his sword's hilt.**
  - The forearm hardly shows at the game camera.
- **Close up** it is clearly a pale hand on his boot.
- **Files in `r2/`:**
  - `leg_x3_yaw0_45_90_t11_vs_r2.png`: x3 round his feet, before (t11, 1.3) beside r2.
  - `hand_6_leg_yaw{0,45,90}_game.png`: the game stills.
  - `*_close.png` and `close_yaw*_mid.jpg`: zoom 3.5.
  - `events.txt`: C5HAND_LEG / C5HAND_PX / C5HAND_FEET.

## Tests

- Before the push: import 0 errors.
- c5_sullen_hand, guardian_tripo, own_clips_only, fifth_circle_rules, fifth_circle_mire, c5_mobs_solo: ok 365, FAIL 0, SCRIPT ERROR 0.
- The leg test also checks:
  - 15-22 cm of forearm above the mud/churn
  - the cut end
  - the churn while it holds
  - Rooted in his status list
  - that it lets go
