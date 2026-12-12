# Olivier gate B part 7, k38 (WIP, NOT READY)

Game WIP b81e7f86 (tripo-rigs-olivier). k38j clips and Balance installed. Pairs: k37 (left) vs k38 (right), rows yaw 0 / 45 / -45, clip_shots size 5.

## What changed (generator W/gen, k38/*_pre.py = k37 sources)
- Ledger flick: `bal_hi` puts the LEFT fist high on the planted Balance (foot on the floor, crossbar turned about the pole `lh_cb` 20 deg off fore-aft by `spin_pole`, which spins the slot about the pole's own axis, so the hand does not move). New mob_models chest mount: a closed ledger tucked under the left arm, drawn in the ledger only. ledger_open is drawn in tithe only. Quill in a closed fist (`lq_fk` 0.85), quill scale 0.85 -> 1.15. Lean 16 -> 4 (`lo_lean`; leaning forward lifted the back wings over his head on screen).
- Wings: `WFL` per-clip windows (ledger whole clip; tithe 0.12-0.34 and 0.6-0.92; coins 0.5-0.95; sweep 0.38-0.54). The upper wings are spread to out 75, opened to at least 22, and swept forward 25. `ti_take` now keys the wings, which were left at the rest fold.
- Interest: the slam's two-handed hold (`two_hands` + slide 0.65, two_l and piv_ on for interest). The wind-up and set-down go through `sl_up`. The closed ledger goes to the belt (hips mount drawn in interest).
- Judgement: right wings swept back (`jw_rf` -22, `jw_rlf` -25, `jw_ro` 52). Hook haul: right wings back (`hh_wf`/`hh_lwf` -30).
- Fists: `fist_post` in floor_pass closes the hands after every pass. Keys are confirmed closed in Blender (finger sum 1362 vs the open 1207). k37's fist_r keys were lost in the strike windows.
- Tithe start keeps k37's rest (`ti_rest`).

## Diff proof (trackdiff k37 vs k38j)
Byte-identical: idle, walk, glide, turn, hit, stagger, slam, phase, death. Changed: ledger, interest, tithe (14 ch: wings and fingers), judgement (24), hook (49), sweep (43), coins (50).

## Probes (probes/; k38 cprobe: Balance 3D, on-screen head overlap, fist on pole, WING = upper-wing points above the head's top on screen, WINGR = only in the reviewer's ranges)
- Ledger: Balance head 3D 0.318 m, screen head overlap 0 at yaw 0/45 (yaw -45: 2 frames, 18 pts), left fist on pole 0.082. Wings: 0 frames above the head at yaw 0/+-45 over the whole clip.
- Interest 1.0-1.6 s: screen clean at yaw 0 (k38c per-frame). Head 3D 0.153 m. Yaw 45 still overlaps in the wind-up (f12).
- Sweep 0.85-1.0: wings 0 frames above the head. Coins 0.95-1.7: yaw -45 right wing 1-6 cm above the head until the end settle. Tithe ranges: 3 frames, max 1.2 cm.
- Judgement: at yaw 45 the right arm is STILL hidden behind the right upper wing in game (olivier_judgement_1.00, middle row). NOT FIXED.
- The quill does not show in game even at size 3 (ledger_quill_size3_k38.jpg). NOT FIXED.

## Gates (k38j, run 1; olgate and prop_gate failed on the new chest mount, so they were fixed and re-run)
elbow_gate PASS; pops max 0.145 (sweep handslot.r, as k37), all < 0.15; strut run 1 invalid (no olgate dumps).
