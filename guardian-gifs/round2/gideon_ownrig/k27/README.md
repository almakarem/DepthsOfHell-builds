# Gideon k27 — READY (the four k26 review issues are fixed)

k27 changes clips and cape code only. The mesh is still fix12d: gideon_tripo.glb md5 808bed79, unchanged, so the k26 mesh audit (k26/audit/) still applies. Bone rests are unchanged: the in-game probe matches on 25/25. Clips are k27b (gideon_clips.glb md5 b5914d64). It is built from k25final by tools/character_fit/gideon_arm_k20/k27fix.py via `k20m_scripts/k27clips.sh k27b` (reproducible: same md5).

Only these frames changed: Consecrate 0.40-0.80, Judgement 0.08-1.05 and Last Rites 0.93-1.97. Every other clip and frame is identical to k26.

## What changed
| Issue (k26 review) | Fix | Numbers |
|---|---|---|
| **HIGH** Consecrate 0.617-0.683: sword flips across his face | Right-arm IK re-solved on a planned hand path over 0.40-0.80 (0.4 s). The blade turns out over his sword shoulder (tip about 0.9 m out to his right at mid-turn), not across his eyes. | Closest sword-to-head 15.5 -> 28.4 cm. Max hand step ≤ 9.6°/frame. Wrist roll 29°, flex 38°, deviation 17°. |
| **MED** Judgement: blade upright on the centreline (spike out of the head / hairline up the chest) | Over 0.08-1.05 the fist moves 10 cm toward the sword shoulder. The blade keeps an outward tilt and its flat turns to his front. | Closest sword-to-head 38.6 -> 52.2 cm. Max hand step 6.5°/frame. |
| **MED** Last Rites 1.00-1.40: arm flung out at shoulder height, then blade tip-down | Over 0.93-1.97 the fist cocks beside the ribs, blade forward and up, then thrusts at chest height at 1.536 with the blade level (+12°) and the elbow bent about 50°. | Blade elevation now -2..61° (was -9..61°). Max hand step 8.9°/frame. The shoulder-back cap is gone. |
| **MED** Cape corner out level under the sword fist (Oath start, Judgement end, showcase ~16 s) | scripts/enemies/gideon.gd. (1) His cape springs are damped (stiffness 1.8, drag 0.8, gravity 0.9). (2) When a keyed move ends they restart from his current pose and ease back in. (3) They are simulated round a centre that carries 75% of his travel (HeroSprings "carry"), so sideways walking no longer trails them out level. (4) In fast turns (over 90°/s, down to 15% at 300°/s) they give way to the clip's drape. `GIDEON_CAPE_DAMP=0` restores k26. | Two new test checks pass. |

## Checked in game (z8, floor 12, seed 52, the refectory)
- stills/: held in-game stills from facing, front-left, front-right and back, k26 vs k27: Consecrate 0.50-0.70, Judgement 0.40 and 0.60, Last Rites 1.05/1.12/1.30, the 1.536 thrust, and the elbow close-ups.
- cape/: the Oath start and Judgement end at the game camera, k26 vs k27. Also the walk flap still present with damping only (k27c, before the carry fix), the same walks after it, and showcase 15-17.4 s.
- gideon_k26_vs_k27_before_after.mp4: the four moves, left k26, right k27. The fights take slightly different paths, so positions differ.

## Gates (clips k27b, GLB fix12d)
| Gate | Result |
|---|---|
| q.sh | ELBOW_BAD_FRAMES 0. LTOTAL: wrist 0, snap 0, top 0, clr 0, over 0. |
| prop_gate | Sword through shield: 0 in every clip. Consecrate sword through torso: 4 -> 0. Other crossings identical to k26. |
| wg20 / lwg | wbad 0, snap 0, lock 0, over 0, rule 0. hum90 2 -> 12: a soft metric, the outward Consecrate turn twists the upper arm; elbow close-ups show no wringing. |
| elb3 / elbow_gate | 0 / PASS |
| hclear | Fist 21.3 cm, sword 13.4 cm, hidden 0% (same as k26). |
| skin | 84.8% (k26 84.4%) |
| caps | 265 -> 232 |
| limb | 3284 (k26 3295) |
| strut | 0 fails |
| floor, pops | Legs untouched, same as k26. |
| In-game probe (§20) | Rests equal 25/25. Max blade error 1.6°. |
| Mesh audit (§21) | Mesh unchanged (md5 808bed79). See k26/audit/. |
| tests --only=gideon | ALL TESTS PASSED (tests.txt, 49 checks) |
| Peaks | All ≤ -1.7 dBTP (peaks.txt) |

## Package
gideon_showcase.mp4, gideon_showcase_contact.jpg (one tile per move plus the death), gideon_phone.mp4, clips/ (per move, z8), sheets/, gideon_k26_vs_k27_before_after.mp4, stills/, cape/, gates/.

## Fresh reviewer
All four k27 items are confirmed fixed:
- Consecrate: the blade never crosses the face.
- Judgement: clean, held away from the head.
- Last Rites: deliberate thrust and stab, arm fine.
- Cape: no horizontal flag in walks or turns.
- Knight read: yes. See-into: no holes at the elbows, armpits or wrists.

The reviewer also raised MEDs in frames k27 did not touch. They are byte-identical to k26 and were not flagged in the k26 review. Left for a next round:
- Oath 1.30-1.40: at z8 the second cut's blade reads as crossing the shield. prop_gate measures 0 sword-in-shield frames, so it is depth-separated.
- Oath 1.94-2.04: the sword turns from forward-right to back-left in about 0.1 s.
- Consecrate 1.92-2.0: the reverse-to-forward grip change sweeps past the knee.
- Consecrate 1.1-1.85: the keyed cape drape (k18) reads as a flat slab behind the kneel.

LOW:
- Consecrate 1.3-1.7: the reversed blade runs behind the lower shield.
- Judgement walk-off and the walk: the sword is carried tip-down along the thigh.
- Oath 0.9-1.0: the follow-through passes behind the edge-on shield.
- Small cape strips angle out under the fist (Last Rites 0.0-0.1, Judgement 3.6-3.9).
