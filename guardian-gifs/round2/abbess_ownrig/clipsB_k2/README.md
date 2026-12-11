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
