## Fix round 4 (k40-k46, 2026-12-13) - READY

Clip, rig and hand rounds after the r2/r3 reviews. Final clips **k45d** (game `tripo-rigs-olivier`, see the status line for the SHA), rig **v5** (hand shells deleted, warm pale skin hands). Final cut: take **f23** + showcase **s20** (floor 12, seed 52, the refectory, zoom 8). Gate history and tools: `gateB/part7/k40` ... `k46` (each has NOTES.txt).

### What changed (k40-k45)
- **k40c - wings and props (coordinator ruling).** Upper wings fold over the crown at rest and through every clip (the "third arm" edge-on read is gone at yaw +-45); Compound Interest has no slam wind-up any more (hold lowered/out); the open tithe ledger lies on his left forearm; the tithe's seized "vase" is now a small ruby gem that flies into his LIVE pan (it follows the pan through its flight; test: he moves 0.6 m mid-flight, the gem ends 0.001 m from the pan); the ledger fist sits 10 cm lower on the pole; the flick's tucked book lingers 0.24 s through the blend-out (no float at his hip).
- **k41-k44 - wrists, grip and hands.** Wrist gate (flex <= 40, radial/ulnar <= 25, roll <= 30, snaps < 15/frame) on every clip: PASS 0 frames (was up to 178 frames per clip at k40c). The two-handed holds (Compound Interest, Weighing Slam) now use a **reversed (underhand) right grip** (coordinator ruling): the right fist turns over between the windows and back, the Balance unchanged. Regrip-window pops fixed (window ends taken after the floor pass). Ledger end: the Balance sits in his left fist before the meet (no longer 26 cm under the floor).
- **k45 - the pole in the palm, fingers round the prop.** See the root causes below. Post-passes on the baked clips: `seat45.py` (the pole moved 3-4.5 cm onto the gripping palm, every clip), `head45.py` (the Balance turned about the palm so it stays >= ~8.8 cm off the skull: ledger f122-143, slam f0-25), `wrap45.py` (per frame per finger, the curls solved against the real prop mesh: fingertips on the far side of the pole; book hands curled round the book).
- **k46 - warm hands.** r4 saw the new flat skin-tone hands as lavender/blue gloves under the game's violet light (his face is warmed by his own robe shader's skin branch, `skin_mid` linear 0.82/0.52/0.20; the separate hand material was a neutral grey-beige (178, 162, 154) and went lavender like his face did before fix round 2). A first try (206, 160, 124) still read lavender in the take; the final hand texture is sRGB **(226, 182, 116)** (rig v5, same `delface.py`, geometry byte-identical). Matched in the RENDERED take, not the texture: face vs hand in the same z8 frame (take f23 7.0 s) mean RGB 153/93/70 vs 148/86/68, hue 16 vs 13 deg, saturation 0.54 vs 0.54, value 0.60 vs 0.58: the same pale skin, neither lavender nor orange (`gateB/part7/k46/crops/face_hand_k46_v5.jpg`).

### Root causes found this round
- **Probe gap (k42-k43):** the in-game vs numpy "11.5 deg hand / 25 deg wing" gap was a units bug in `k42/probe/cmp.py` (it applied `np.degrees` to `forearm_twist.qang`, which already returns degrees) plus a one-seek-stale BoneAttachment for the props. Real gap: max 0.44 deg / 0.38 cm on every clip incl. idle; with every SkeletonModifier3D off the numbers are identical (no game-side layer). The one outlier (death `wing_hand.l` f132, 1.53 deg / 1.05 cm) is sampling time on the fall's fastest frame (the bone moves 8 cm and 4.2 deg per frame there: ~0.13 frame of seek timing), not a pose error.
- **Open / white hands (k43-k44):** the body mesh still carried the Tripo's OLD hands (white, open, skinned 100% to the lower arm) inside the new hands; every "open splayed hand" flag was that shell. k43 collapsed it, k44 deleted its 3887 triangles (+83 leftover shell islands) with every vertex attribute, skin and IBM byte-identical. **Skin decision:** the concept (`concept-art/tripo-input/olivier/front.png`) shows bare pale skin with gold rings, so the hands are skin tone, not a glove.
- **Draped grip (k45):** the fingers DID curl in game (finger bones match numpy), but the grip was one fixed curl not fitted to the prop, and the Balance's mount left the pole **2.4 cm off the palm**, past the finger roots: the fist closed on itself beside the pole and its first phalanges read as straight fingers lying on it. Fixed by the seat / head / wrap post-passes above.

### Gates (k45d clips, all clips every frame)
| gate | result |
|---|---|
| olgate past-cap (joint caps) | 0 frames, all clips |
| olgate Balance-skull | ledger 0.116 m (was 0.013 at k44h), interest 0.222, slam 0.072 @ f40 (1 frame under 8 cm: the swinging pans at the wind-up; 0.086 m by the static mesh) |
| floor | 0 frames (body and every prop) |
| prop_gate | FLOOR 0; types vs k40c see below |
| strut4 (wing/robe/hair planks) | planks 0; wing tips 1519 (k40c 1520, accepted) - see the strut note |
| limb | 4076 (accepted ceiling ~4110: wing contacts from the ruled fold) |
| pops | max 0.138 m/frame (death handslot.r; slam 0.134) < 0.15 |
| keys IoU > 0.9 | none |
| elbow gate | PASS |
| wrist gate | PASS, 0 frame-hands |
| probe (in-game vs numpy) | max 1.53 deg / 1.05 cm (death f132, fastest fall frame); else <= 0.44 deg |
| tests (11 groups + vfx_olivier incl. held_stow, guardian_death_props, gem) | ALL PASSED, 473 ok, import 0 errors |

**Strut note.** k44h/k45d first reported 0 wing-tip strut frames (k40c 1520). That was an artefact: the k44 rig's mesh dumps drop the 3958 deleted hand-shell vertices, so `parts4.npz`'s vertex indices no longer matched (the k45 `strut4b.py` face filter only stopped the crash). Re-indexed parts (`k46/parts4n.py`, nearest vertex on an unchanged pose, all matches < 1 mm): k40c 1520 -> k45d **1519** (wing_low tips 1515, wing_up 4, planks 0). Use `parts4_k44.npz` with the k44+ rig.

**prop_gate types new vs k40c (the seat moved the Balance 3-4.5 cm), judged at z8:** sweep Balance vs the held book/robe/torso @ f47-61 (fast swing; the crossbar passes at the book's lower corner), judgement pans vs wing @ f106 (screen-side overlap), tithe Balance vs left hand/skirt @ f74, ledger quill vs stowed Balance @ f140, ledger pole vs robe hem @ f153 (2.55 s, the pole end passes into the hem at the shin; not visible at yaw 0/+-45 at the game camera: `gateB/part7/k46/skirt_*.jpg`), glide Balance/forearm @ f7. None read at the game camera (r4: "sweep book and ledger robe hem: no clipping visible at z8"). Stagger's Balance/book crossing fell 435 -> 6 faces.

### Reviews
- **r3** (take f22, k40c + gem): no HIGH left after the gem fix (r3 HIGH was the gem's silhouette; re-review MED: it flew to a stale pan point -> fixed in k41). MEDs: flick ink ribbon opaque, flick left hand open, hook hand open 0.90-0.95, magenta glow at death start (= the shared Soul Crystal loot light, out of scope).
- **r4** (fresh subagent, take f23 on k45d, `review_fix4/r4/`): **VERDICT FAIL** on k45d (3 HIGH, 3 MED; `review_fix4/r4/review.md`). Passed: arm/wrist volume, the Compound Interest turn-overs, the slam start clear of his head, the tithe gem into the pan, the ledger end (Balance always in a hand, no float or jump), sweep book and ledger robe hem (no clipping visible at z8).
  - HIGH 1 hands lavender in every move -> **FIXED** in k46 (above; re-take f23/s20 on rig v5, checked in the rendered take).
  - HIGH 2 ledger flick 2.22-2.32 s a pan's rim over his chin from the take camera -> **not changed, MED**: screen overlap only; in 3D the Balance (pans included, swinging) stays >= 0.116 m off his skull (olgate), 0.1 s.
  - HIGH 3 judgement 0.5-2.4 s the raised Balance and chains over his face -> **not changed, MED**: in 3D the Balance never comes nearer than 0.439 m to his skull (olgate), the pose is the k38/k40 raised-overhead pose (the seat moved it 4.5 cm); r3's take saw him from the side, this take's camera sees him from the front-right so the raised Balance projects across his face. A re-key would be new motion (out of this round's scope).

### Accepted / MED (game-camera bar: "really good, not perfect")
- limb 4076 (wing pairs from the ruled fold, worst depth <= 5.7 cm, not visible in crops).
- Slam lower (left) fist ~0.5 s reads draped only at extreme close range (accepted at the game camera); slam left-hand pole drift up to 5.7 cm at f45.
- Slam Balance 7.2 cm off the skull at f40 (one frame, swinging pans).
- r4 MEDs: slam return turn-over 1.45-1.62 s hand open, pole beside the palm ~0.15 s (seated again from 1.65); hook blow 0.88-0.97 s right hand reads as an open pointing hand (better than r3); ledger flick 0.3-2.1 s the left hand on the pole sits in front of his hood from the take camera (pole ~10 cm off his face). Plus r4 HIGH 2/3 as above.
- The white sleeve-lining plane inside the cuff (visible at close range as a blue-white patch at the wrist under the violet light) was not changed.
- Hook test flake: once in five runs "the Hook's contact is on the hero only" reported 0 sparks (fin5 on k45d); the gall run and two reruns passed (9 sparks). Pre-existing test (k39), not changed.

### Tests and peaks (final cut f23 / s20)
- Tests on the final code (rig v5): 11 groups + vfx_olivier (held_stow, guardian_death_props, gem) **ALL PASSED, 473 ok**, import 0 errors (fin5 f23).
- Take f23 2192 frames rc 0; showcase s20 (floor 12, seed 52, the refectory, zoom 8) 2192 frames rc 0.
- Peaks: phone -2.0, showcase -1.6, clips -1.6 .. -2.0 dBTP (all <= -1.5).
