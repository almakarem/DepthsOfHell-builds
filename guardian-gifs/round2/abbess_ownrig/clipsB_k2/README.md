# The Abbess: own clips, gate B round k2 (bake k2p) — NOT READY, open flags below

Rig: gate A rig b12. Clips: `assets/characters/guardians/abbess/abbess_clips.glb`, made by `tools/character_fit/gmoves_c1.py` (`abbess_own`). 60 fps, `abbess_` prefix, own clips only. Events: `data/guardian_events/abbess.json` (regenerated from k2p; flood hits at 0.42 and 0.68).

## The brief, item by item
| item | status | how | evidence |
|---|---|---|---|
| 1 look-alikes (sink/rise/vespers/flood) | PARTLY | The four now have their own shapes. Sink: crozier horizontal overhead in both hands, arms up and out. Rise: crozier planted at her right, bell held high, body tilted. Vespers: crozier planted before her, head bowed, bell hanging. Flood: the sky call, arms up and wide, crozier and bell high, head back. Key IoU check: 0 pairs above 0.9 (closest roar windup ~ idle 0.886). Reviewer: rise ~ bellall too alike, and sink barely bent at the hit (see open flags) | `silhouettes/sil_hit.jpg`, `sil_held.jpg`, `ingame/ingame_hit_family.jpg`, `ingame_hold_family.jpg` |
| 2 hook | DONE, reviewer asks more | Wide draw behind her (body wound round, crozier cocked back), the reach out at the hit with the crook leading (forearm roll + hand turn toward her front-right), the bell before her as a ward, then the haul back. Bell clip: wider backswing behind her hip. One-frame step smoothed (hook handslot 0.33 to 0.25 m) | `ingame/ingame_hit_other.jpg`, `extremes/hook.jpg`, `sheets/sheet_hook_*` |
| 3 death crozier flat | DONE (it already was) | No change needed: the "15 degrees" was perspective at the pitched camera. From f30 the dropped crozier's ends lie at z 0.068 and 0.063 m (0.1 degrees over 2.35 m) | `proof/death_crozier_flat.jpg` (lo_side), `proof/death_crozier_z.txt`, `ingame/ingame_death_075.jpg` |
| 4 face in idle/walk/run | DONE | The ready carry is wider and further forward (rr_o 0.75, rr_fo 0.3; run 0.75/0.3), the forearm rolled and the hand turned up to 30 degrees so the shaft leans out at its top. The crook stands above and beside her head. Face clear at 0 and +-20 in all 9 stills | `ingame/ingame_hit_loco.jpg` |
| 5 long holds | DONE | Baptism: breathing, re-grips, bell tremble, face lifted (head pitch -26). Roar: tremble, heave and head shake keys at 0.44/0.5/0.555. Bellall: each toll dips and jolts her. | `sheets/sheet_baptism_s03`, `sheet_roar_s03`, `sheet_bellall_s03` |
| 6 free bell arm at sink/rise/flood hits | DONE | sink: left hand up on the shaft with the bell. rise: bell high. flood: bell high | `ingame/ingame_hit_family.jpg` |
| 7 strut/slide/limb on the final bake | DONE | see numbers | `tables/` |

Also fixed this round:
- **Bell recovery: shaft across her face.** Found in the hold still. An in-between key (`tween_a`) left the forearm's roll on the wrist from the blend, and the helpers' drive added the re-posed forearm's roll on top. The ready carry now re-runs its roll and turn in tweens, and the wrist helpers are cleared first.
- **One-frame flick at bell f1.** `helpers_drive._restore` gave a held wrist's roll back. It is disabled inside `abbess_own` only (AB_RESTORE=on brings it back); `helpers_drive.py` is untouched. Bell pop 0.274 to 0.091 m.
- **Vespers shaft grazing the skirt.** Planted 0.07 m further forward (vp_t -0.55): skirt clearance 0.005 to 0.061 m.

## Numbers (bake k2p, every frame)
- Head clearance: 0 frames under 8 cm. Worst crozier: sink 0.090 m (f19), vespers 0.091 m, flood 0.211 m, hook 0.252 m, rise 0.274 m. Worst bell: 0.292 m (bell).
- Past cap: 0 frames in all 15 clips. Hip forward 35 max, shin_back 39 max (run), elbow.r 54 (hook), shoulder_raise 140 (sink).
- Props through the body (prop_gate): THROUGH none in all 15 clips. Floor: 0 frames under (sink and rise under it on purpose).
- Strut: STRUT_FAILS 0 (habit max 0.175 m at run f0, yaw -90).
- Slide: one-shots 0. Death 4-6 cm. Run 3.3/5.6 cm. Walk 0.7/3.3 cm.
- Limb: total 1015. These are shallow sleeve-against-trunk contacts that are already there at rest (REST arm_l>trunk 2); k2n was 995 and k1 1087.
- Pops (largest one-frame step): hands at strikes up to 0.25 m (hook f32). The death crozier let-go is 0.31 m (f5). Feet/hips at most 0.10 m (rise ascent).

## Pages
- `silhouettes/`: hit (0.42, splash 0.7), held, windup. Rows: game camera, flat dark yaw 0, flat dark yaw 45, textured yaw 0/45/side.
- `ingame/`: Godot, lit, at the game camera zoom 8, yaw 0/+20/-20. `ingame_hit_*` are at the hit and `ingame_hold_*` at the longest hold. The vespers stills and death are from k2p. The other clips were shot on k2o, which differs from k2p only in vespers: the abgate lines of the other 14 clips are identical.
- `extremes/`: each changed attack at its held and hit frames, from z8, up_front, up_side and lo_side.
- `sheets/`: every 60 fps frame of idle, walk, run, hook, bell, roar, bellall, baptism, sink, rise, vespers, flood and death.
- `proof/`: the death crozier.

## Self-review (one fresh reviewer, given the pages and the section 13 checklist only)
Verified, real, and OPEN:
1. **Rise reads like bellall** at the game camera: crozier upright at her right and the bell arm up. The brief wants the crozier far out at her front-right at arm's length, which only shows in the windup. Fix: push `rs_t` out (about (-0.75, -0.9)) with `rs_o` about 0.9, then re-check the -20 face line and the prop gate.
2. **Vespers crook over her bowed face at +20** (hit and hold). Fix: plant slightly to her right (vp_t x about -0.27) and keep the head clearance at 8 cm or more.
3. **Sink barely bent at the hit (0.42).** The drop starts after the hit. Fix: raise `s_drop` and bend the knees from the windup (knee cap 60).
4. **Hook hit points to her right and down at yaw 0**, not at the target in front. Fix: hk_dx 1.0 to about 0.5, so the reach goes more forward.
Checked and not real: the bell "at the veil" in rise and bell is projection (bell is at least 0.29 m from the head in every frame). The sheet idle vs in-game idle difference is f0 vs 0.3 of the loop. The props over the face in the roar/flood up_side views are projection (prop gate: none).
Accepted minor: pale torn sleeve edges in close-ups; small white specks in the flat silhouettes at the collar and hem; stiff fall in the death (unchanged from k1).

## Godot tests
See the report: 14 groups, --retries 0.

## k2 finish (bake k3d)
Scope: the four open flags above, plus the coordinator's death rework. Nothing else was changed. The other clips' abgate and prop lines are identical to k2p's.

| item | what changed (gmoves_c1.py abbess_own) | in-game result (Godot, zoom 8, yaw 0/+20/-20) | reviewer (fresh, section 13) |
|---|---|---|---|
| 1 rise | `r_set`: the arm reaches out to her front-right at shoulder height. The fist rides high on the shaft under the crook, and the ferrule is planted far out (`floor_fix`: the shaft is turned at the fist and slid to the floor). She leans 20 deg and tilts 20 deg toward it. The bell arm is kept at shoulder_raise 140 or less. In 3D the ferrule is about 1.0 m ahead and 0.6 m to her right. | The crook is clear of the face at all three yaws, the bell is high, and the arm is straight out to the staff. | FLAG, still open: at the game camera the staff still reads as upright at her side, a cousin of bellall. The lean only shows from the side. |
| 2 vespers | `vp_t` (-0.27,-0.55), plus the shaft leaned out 0.3 at its top (`vp_lo`). The ferrule swings in under her middle. | The crook is beside the face at 0 and -20. Head clearance went from 0.091 to 0.275 m. | Minor FLAG, still open: at +20 the crook touches the left edge of the veil. |
| 3 sink | Knees at their cap (55 of 60) from the windup, a wider stance, and she goes under from 0.3 (UNDER sink 0.3; down 0.12/0.40/0.46 m at 0.37/0.42/0.44). Hips are 1.08 m at the windup and 0.69 m at the hit. | At 0.42 her shins are already under the floor. The crozier is horizontal overhead. | PASS in game. Its Blender-sheet flag was not real: those views are centred on the body and have no floor. |
| 4 hook | Arm vectors hk_u/hk_l, reach direction hk_dx 0.05 / hk_dz 0.1, hand turn 20 (turn 30 crossed the forearm at f52). In 3D at the hit the crook is 2.2 m ahead, 0.2 m right of her midline, at 1.5-1.7 m (chest height). | Seen from the 38 deg camera, a reach toward the viewer projects downward on screen. | FLAG, still open: it reads as pointing at the floor. Making it read as forward at this camera needs a different reach, for example angled across the screen or raised above chest height. |
| 5 death (coordinator) | New keys: recoil, then the props dropped (the crozier lies flat, the bell farther out at x 0.74), the knees buckle to their cap with the trunk slumped and head hung, then she crumples forward and toward her right side, then lies. death_plant gives the legs to the keyed buckle from 0.5 (AB_DKNEE 0.22 / AB_DKLAND 0.5). `AB_DEATH=k2` restores the old death. | `ingame/ingame_death_k3.jpg` (0.06 / 0.2 / 0.38 / 0.55 / 0.66 / 1.0) and `proof/death_k3d_sequence.jpg`. | Reads as a collapse, with props first and no pops. Open: the recoil is slight, and from the side it is a hip fold with the knees hidden by the habit. Its "hand under the floor f96-103" flag is not real: the floor pass leaves her body lowest point at 0.003 m. |

**A true kneel is not possible on this rig:** the habit's hem is weighted to the thighs. At an upright kneel it went 36 cm through the floor, and the floor pass then lifted her 35 cm into the air. The knee cap is 60 and shin_back is 40. So she sags on buckled knees and falls, instead of kneeling.

**Numbers (k3d, every frame):**
- Head: 0 frames under 8 cm. Worst crozier distances: sink 0.091 m, flood 0.213, hook 0.256, vespers 0.275, rise 0.434.
- Caps: past-cap 0 in all 15 clips.
- Props: THROUGH none in all 15 clips. Floor: 0 frames under.
- Strut: STRUT_FAILS 0.
- Slide: death 3.1 / 1.6 cm (k2p was 4-6), sink and rise 0, the other one-shots 0.
- Limb: 885 (k2p 1015). These are the rest sleeve contacts.
- Pops: death hands up to 0.15 m in the fall (the crozier let-go handslot is 0.30 m).
- Keys: 0 pairs above IoU 0.9.

**Tests:** the 14 groups, `--retries 0`, all passed with 0 SCRIPT ERROR (`tables/tests_k3d.txt`).

**Pages:**
- `silhouettes/` and `extremes/` (sink, rise, vespers, hook): replaced with k3d.
- `sheets/`: sink, rise, vespers, hook and death replaced with k3d.
- `ingame/`: the `*_k3` files are new.
- `tables/`: k3d.
- The older `ingame_hit_family.jpg`, `ingame_hold_family.jpg` and `ingame_death_075.jpg` are k2p and superseded.

## k2 finish, round 2 (bake k7): rise and hook redesigned for the 38 deg camera
The other 13 clips are bone-identical to k3d: their every-frame abgate lines match exactly. That includes death.

| item | change (gmoves_c1.py abbess_own) | in game (Godot, zoom 8, yaw 0 / +20 / -20) | fresh reviewer |
|---|---|---|---|
| rise | `r_set` (rs_new=2): the crozier is raised as the gesture, diagonal overhead in her right fist, with the crook high above her head toward her left. The bell is low and out at her side, and she leans back looking up. The late keys come down through the old lean-on-it plant, so the shaft never crosses her forearm. They are respaced (0.69/0.77/0.85/0.93), which takes the hand pop from 0.25 to 0.16 m. | `ingame/ingame_hit_family_k6_rise.jpg` and `ingame_hold_family_k6_rise.jpg` (rise row; rise in k7 is identical to k6). | PASS: clearly different from bellall. The closest silhouette is flood, but it is separable: the bell is low in rise and high in flood. |
| hook | `hk_reach` (hk_new=1): a lateral sweep. The arm is raised out to her right, the forearm up, and the shaft laid out sideways at head height with the crook at the far end curling down and in. In k7, four in-between keys spread the sweep from the draw (0.32 to 0.395). `spin_hand()` was added and is unused (0). | `ingame/ingame_hook_k7.jpg` (top row the 0.42 hit, bottom row the 0.51 hold). | On k6: yaw 0 and -20 read as a hook at shoulder-to-head height. **Open:** at +20 her right side turns toward the camera, so the sweep projects downward and the crook ends around chest height, which reads as a downward slash. Two tries to reach further back or up (hk2_d y 0.5 or z 0.75) flipped the crook in over her head and were dropped. The f31-32 snap the reviewer flagged on k6 is spread over four in-betweens in k7. |
| death (head turn) | A face-in-profile turn was tried (`dh_z` head turn of 45 or 70 plus a chin lift, in `lie_down_pose`). | n/a | **Not done.** Face down, the veil and wimple wrap the head, so a turned head still shows only veil from above. Showing the face would need a new fall (onto her side or back). Death is left exactly as k3d (`dh_z` defaults to 0). |

**Tests on k7:** the 14 groups passed with `--retries 0` and 0 SCRIPT ERROR (`tables/tests_k7.txt`). Godot import had 0 errors.

**Gates (k7, every frame, all 15 clips):**
- Head: 0 frames under 8 cm. Hook crozier is at least 0.193 m from the head, rise at least 0.436 m.
- Caps: past-cap 0. A bake-time CAPWARN (forearm_roll.r 84) is eased by the pipeline's cap smoothing, and the baked frames stay under the cap.
- Props: THROUGH none in all 15 clips. Floor: 0.
- Strut: STRUT_FAILS 0.
- Slide: hook and rise 0.
- Limb: 879.
- Pops: hook handslot 0.21 m (k3d 0.25), rise handslot 0.16 m.
- Keys: 0 pairs above IoU 0.9 (the top pair is roar~idle at 0.886).
