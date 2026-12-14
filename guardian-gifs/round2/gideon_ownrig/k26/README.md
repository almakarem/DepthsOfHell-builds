# Gideon k26 — READY

The left (shield-arm) inner elbow crescent is fixed. Mesh only (fix12d): nodes, skins, IBMs and animations are byte-identical to k25 (verify5 PASS), and the in-game rest probe is identical (25/25).

## What changed
- A left-arm steel gusset under the rerebrace and couter lame edges closes the 1.2 cm opening onto the mail sleeve. Material gideon_elbow, skinned from the neighbouring plates.
- Glove triangles that poked out through the vambrace were removed on both arms. They caused the dark slot at kneel 0.70 and the right-arm back view.
- The gusset has radial normals, which removes a pale patch by the couter at idle.
- Right elbow geometry is unchanged (prims 0-7 identical). It gets only the glove cut.

## Left elbow colour match (HSV, median of changed pixels; elbow/hsv_final.txt)

| Frame | Before (opening) | After (gusset) | Vambrace |
|---|---|---|---|
| judgement 0.68 facing | V .027 | H240 S.46 V.32 | H242 S.47 V.34 |
| lastrites 0.38 facing | V .075 | V .33 | V .41 |
| judgement 0.68 turn-25 | V .078 | V .29 | V .30 |
| idle 0.5 facing | — | V .34 | V .33 |
| kneel 0.70 facing | V .059 | V .32 | — |

## Crossguard, Last Rites 0.768
The lower quillon is in front of the fist, not through it. In-game views at turns 30/60/90/120 are in crossguard/. A Blender 3D check over 0.70-0.84 s found 0 quillon faces crossing the hand and 0 hand verts inside.

## Gates (identical to k25final unless noted)
| Gate | Result |
|---|---|
| q.sh | ELBOW_BAD_FRAMES 0 |
| prop_gate | sword>shield 0, sword>hand_l 0, sword>arm_l 0 in every clip |
| wg20 / lwg | wbad 0, snap 0, lock 0, over 0 |
| elb3 / elbow_gate | 0 / PASS |
| hclear | fist 21.3 cm, sword 13.4 cm, hidden 0% |
| skin | 84.4% |
| caps, floor, pops | same as k25 |
| limb | 3295 (k25: 3299) |
| strut | 0 fails |
| tests --only=gideon | ALL TESTS PASSED |
| mesh audit (§21) | no see-through at z8 or in the elbow/armpit clip views (clip_elbow 0, clip_pit 0); arm coverage 100% (see below) |

Mesh audit details:
- Body-side coverage with the arm raised is 100%.
- The fore_in "test" cameras look down the open wrist tube from the hand end. The game never shows that view.
- The z8 magenta flecks are on the cape and tabard edges.
- The raw-face deletions in the elbow zone are approved design cuts, replaced by the modelled vambrace and couter.

## Package
| Item | Contents |
|---|---|
| gideon_showcase.mp4 | floor 12, seed 52, the refectory, z8 |
| gideon_showcase_contact.jpg | one tile per move plus the death, cropped to him |
| gideon_phone.mp4 | phone cut |
| clips/ | per move, z8 |
| gideon_k19_vs_k26_before_after.mp4 | k19 vs k26 |
| sheets/ | per-move frame sheets |
| stills/ | AMSA's angles |
| elbow/ | left-arm before/after and HSV; right-arm back and idle |
| z8_lastrites_blade_flare_k23_vs_k26.jpg | Last Rites, blade and flare at z8, k23 vs k26 |
| crossguard/ | Last Rites 0.768 views |
| audit/ | mesh audit sheet and JSON |

All peaks are ≤ -1.6 dBTP (peaks.txt).

## Fresh reviewer
READY. All earlier HIGHs are fixed: both inner elbows, the Last Rites bash height, the blade through the shield, the elbow flares, the fist on the grip, and the knuckles. No HIGH or MED remains.

LOW items, visible only in close-ups:
- a dark pocket in the sword fist at the end of Oath (2.15-2.28);
- two small slits at the top of the sword-arm cuff in the back close-up;
- the riposte 0.55 blade tip at the shield rim reads as behind the shield.
