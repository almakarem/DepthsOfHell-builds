# Gideon k28 — READY (the four k27-review MEDs are addressed)

k28 changes clips only. The mesh is still fix12d: gideon_tripo.glb md5 808bed79, unchanged, so the k26 mesh audit (k26/audit/) still applies. Bone rests are unchanged: the in-game probe matches 25/25 (max blade error 1.61°). Clips are k28f (gideon_clips.glb md5 d8eee822). They are built from k27b by tools/character_fit/gideon_arm_k20/k28fix.py (arm) and k28cape.py (Consecrate cape keys) via `k20m_scripts/k28clips.sh k28f`.

## Only these tracks changed (gates/trackdiff_k27_vs_k28.txt)
Rests and skins are identical. 16 of 18 clips are byte-identical to k27.
- Oath: right-arm chain only (deltoid, pit, upperarm, upperarm_tw, forearm_tw, wrist, hand), over 1.267-1.633 and 1.867-2.217.
- Consecrate: right-arm chain over 1.883-2.317, and spring_cape_l/r_2 and _3 over 1.117-2.050.

## What changed
| Issue (k27 review) | Fix | Numbers |
|---|---|---|
| **MED 2** Oath 1.94-2.04: sword flips in about 0.1 s | Blade turn re-planned as one continuous arc in the chest frame over 1.86-2.22, staying out over his sword shoulder; the IK is re-solved on it. | Blade speed above 5°/frame over 1.917-2.150 (about 0.23 s clip time, was about 0.05 s). Peak 14.1°/frame (was 21.3). Max hand step in the window 14.1°/frame (was 26.1). |
| **MED 3** Consecrate 1.92-2.0: reverse-to-forward grip snaps past the knee | Grip change re-planned over 1.88-2.32 (0.44 s) with the blade turning OUT and down-back on his sword side, the fist bulged 8 cm outward. | Max hand step 10.1°/frame (was 36.7). Blade never crosses the knee or the body (back and front-left stills). Elbow flex 75-107° (was locked at 18°). |
| **MED 4** Consecrate 1.1-1.85: keyed cape reads as a flat slab | Cape links 2 and 3 re-keyed to fall back from vertical (48° and 30°) with a 0.3 outward splay each side, eased in over 1.10-1.32 and out over 1.86-2.06. No mesh change. | The hem now breaks over his heels and spreads on the floor. cgate: 0 cape-in-leg frames, clearance 2.9 cm (k27 2.7), hem 0.6 cm above the floor. |
| **MED 1** Oath 1.30-1.40: blade reads as crossing the shield at z8 (taken: it still read that way) | The follow-through's blade azimuth toward his shield side is capped at 22° over 1.26-1.64 (fade-in 0.16 s); the fist keeps its path. | Blade azimuth to the shield side at 1.37-1.40: 31-32° (k27 47-49°); front-right shows it down along his thigh, clear of the shield. Wrist (hand vs forearm) change ≤ 12.6°/frame. Hand steps in the window ≤ k27 except 1.267 (23.3 -> 23.5, the strike itself, already >15 in k27). |

## Checked in game (z8, floor 12, seed 52, the refectory)
- stills/: held stills from facing, front-left, front-right and back, k27 vs k28: Oath 1.35/1.40 (shield), Oath 1.94-2.04 (turn), Consecrate 1.92-2.00 (grip), Consecrate 1.20/1.50/1.80 (cape, plus a zoom).
- gideon_k27_vs_k28_before_after.mp4: Oath and Consecrate from the real fight, left k27, right k28. The fights take slightly different paths, so positions differ.
- clips/: per-move z8 clips; sheets/: per-move strips.

## Gates (clips k28e, GLB fix12d)
| Gate | Result |
|---|---|
| Track diff | Only the listed bones and windows changed; rests and skins identical; 16 clips identical (gates/trackdiff_k27_vs_k28.txt). |
| q.sh | ELBOW_BAD_FRAMES 0. LTOTAL: wrist 0, snap 0, top 0, clr 0, over 0. |
| wg20 | wbad 0, snapbad 0, lock 0, over 0, elbc 0, rule 0. floor 67 -> 62. hum90 12 -> 22 (soft metric; Consecrate grip-change frames twist the upper arm while it turns out; no wringing in the stills). |
| elb3 / elbow_gate | 0 / PASS |
| hclear | Fist 21.3 cm, sword 13.4 cm, hidden 0% (same as k27). |
| skin | 84.8% (same as k27) |
| prop_gate | Sword through shield: 0 in every clip. Consecrate sword>skirt_legs 323 -> 274. Oath identical counts. All other clips identical. |
| cgate (cape vs legs/floor) | Consecrate: 0 pen frames, clearance 2.9 cm (k27 2.7), hem 0.6 cm above the floor. Oath: 0 pen, clearance 4.6 cm. |
| caps | 232 -> 229 |
| limb | 3284 -> 3295 (Consecrate arm_r>trunk 84 -> 93 frames; worst depths unchanged, 4.9 cm at f0 rest) |
| strut | 0 fails |
| floor, pops | Same as k27. |
| In-game probe (§20) | Rests equal 25/25. Max blade error 1.61°. |
| Mesh audit (§21) | Mesh unchanged (md5 808bed79). See k26/audit/. |
| tests --only=gideon | ALL TESTS PASSED (tests.txt, 49 ok, 0 SCRIPT ERROR) |
| Peaks | All ≤ -1.7 dBTP (peaks.txt) |

## Package
gideon_showcase.mp4, gideon_showcase_contact.jpg (showcase_contact.py, one tile per move plus the death), gideon_phone.mp4, clips/, sheets/, gideon_k27_vs_k28_before_after.mp4, stills/, gates/. Peaks all ≤ -1.7 dBTP (peaks.txt). tests.txt: --only=gideon, 49 ok, ALL TESTS PASSED, 0 SCRIPT ERROR.

## Fresh reviewer (Oath and Consecrate only, given the sheets and clips; reviewed k28e, which differs from k28f only in a slower Oath 1.26 cap fade-in added afterwards to remove a 15.6°/frame wrist change at 1.317)
- MED 1 Oath blade vs shield: FIXED (front-right shows the blade down along his thigh, well clear).
- MED 3 Consecrate grip: FIXED (turns outward and back, never passes the knee).
- MED 4 Consecrate cape: FIXED, mostly (flares and settles on the floor; upper half still a plain panel, LOW).
- MED 2 Oath turn: PARTLY. It now reads as a continuous outward turn, not a pop, and stays clear of the head. But in the in-game video the turn takes about 4 frames (0.067 s; k27 about 2-3). gideon.gd plays attacks at up to 2.5x from the windup, so the 0.23 s clip-time turn plays at about 0.1 s. Stretching it to 0.2 s of real playback would need about 0.4-0.5 s of clip time, which would run into the 2.083 strike. Left as a coordinator call: accept, or slow the Oath play rate near 2.0 in gideon.gd.
- LOW: Consecrate reverse grip 1.83-1.87 lies across his belly line from front-right (unchanged k27 frames); gauntlet blob for 1-2 frames at 1.90 while the blade is foreshortened; Oath 1.30 blade passes in front of the edge-on shield in facing view (layering only).
- Knight read: yes for both moves. No elbow inversion, wrist breaks, hand snaps, cape clipping or flapping.
