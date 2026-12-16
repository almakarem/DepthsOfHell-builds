# MB10 imp (tripo-mobs-mb10)

Tripo `mobs/MB10_imp.glb` rigged on Rig_Medium names + own wing bones (wing, wing_hand) + a five-link tail spring chain
(spring_tail_c_1..5) + four loincloth springs. Serves **imp** (spit = Throw, claw = Unarmed_Melee_Attack_Punch_A).
Ground mob (mobs.json imp has no float): crouched idle with wing beats, walk, run, spit, claw, hit, death.

Shipped: `assets/characters/mobs/mb10/mb10_tripo.glb` (rig b10, 17.9k triangles) + `mb10_clips.glb` (k12).
Entry: `tools/mob_tripo/entries/mb10.json`, and `"imp": {"tripo": ...}` in data/mob_models.json.
Scale 0.585 (2.352 rig units high x 0.585 x mobs.json 0.8 = 1.10 m).

## Mesh
- Dropped: the 7 loose specks on his scalp; Tripo's duplicate second tail (straight down behind him), cut behind the
  cloth and its root capped (the mesh audit lists it as the "removed" tail-shaped cluster: intended).
- Backs: the one-sided wing membranes copied, turned and set 1.5 mm behind (same weights and texture). The
  loincloth's inside gets no back (not seen from the game camera; manager's budget rule).
- Triangle budget: collapse-decimated at rest to 15.3k + 2.6k wing backs = 17.9k (was 27.4k).
- Belt: the cloth's top row blended to the waist weights (a spine twist tore it), no seam opening at the thighs
  (open_tears off for him).

## Gate A (rig b10) - gateA/
Caps: shoulder_raise 110, shoulder_back 30, elbow 120, forearm_roll 80, wrist 35, hip_forward 70 (his thigh rests
37 deg forward), hip_back 25, hip_out 45, knee 80, arm_across 0, arm_in 30, head_turn 30.
- Wings beat/sweep/tilt: 0 edges over 2.2x. wing_hand fold 40 (past what any clip asks; clips stay under 20 deg): 71.
- Bad-edge counts in the arm/gait/combined pages sit on a 1 mm crease at the armpit point; visually clean at
  the game camera within caps. Shoulder raise past 110 shows an armpit plate: capped there.
- Mesh audit (handoff/tools/mesh_audit): align 8.6 mm, clip arm coverage 100 %, no hand/forearm loss.

## Gate B (clips k12 on b10) - gateB/ (gateb.json has every number)
| clip | caps over | roll bad | wrist max | membrane max / edges>2.2 | foot slide p95/max cm/s |
|---|---|---|---|---|---|
| Idle (2.4 s loop) | 0 | 0 | 21.6 | 1.40 / 0 | 0 / 0 |
| Walk (0.9 s loop) | 0 | 0 | 21.6 | 1.40 / 0 | 0 / 0 (0.439 m/s rig) |
| Run (0.6 s loop) | 0 | 0 | 21.6 | 1.40 / 0 | 0 / 0 (0.649 m/s rig) |
| Spit (1.3 s) | 0 | 0 | 21.6 | 1.96 / 0 | 0 / 0 |
| Claw (1.0 s) | 0 | 0 | 32.5 | 1.82 / 0 | 0 / 0 |
| Hit (0.5 s) | 0 | 0 | 21.6 | 1.57 / 0 | 0 / 0 |
| Death (2.4 s) | 0 | 0 | 23.4 | 2.06 / 0 | before hips land: 26-34 p95 (balls held, hoof pivots onto them; see minors) |
Prop gate: no props (held []). Springs differ from rest in every clip (tail up to 63 deg in death).
Walk/Run: hoofs laid on one constant ground speed through each plant (loop_feet in clips_mb10.py), so the game's
ground-speed rate keeps them still. Death: feet planted from frame 31, knees down 104, hips down 105.

## In-game probe (guardian_lessons 20) and takes
tools/probe/mob_probe.gd builds the imp as enemy.gd does (MobModels.entry with Mob look New, dress, own_prefix),
seeks every own clip every 6th frame and compares 15 bones (hips, head, hands, forearms, feet, toes, wings,
wing_hands, tail tip) with the Blender prediction: max error per clip 0.01-0.53 cm (rig units; tail tip worst),
bare and with the game's layers on. 0 "couldn't resolve track" (the body glb carries no stock animations).
First probe run caught it: with the stock Rig_Medium clips left in the body glb, every own/ track failed to resolve
and the imp stood still in game (manager's MB2 lesson; fixed the same way).
ingame/: guardian_look shots, Mob look New, zoom 12 and 8 (idle; Throw/Claw/Hit/Death held at 0.42; Walk/Run/
Throw/Death held at 0.97; --solo versions). h_*.jpg are the final takes after the game fix below; the earlier ones
show mobs.json's stand-in horn cones (glowing) over his own horns.
Game fix on the branch: enemy.gd skips the mobs.json "horns" cones for a fitted body (custom_look).
Tests (--only=guardian_tripo,mob_models,own_clips_only,first_circle --retries 0): ALL TESTS PASSED, 0 SCRIPT
ERROR, 0 "couldn't resolve track". No emissive in either glb.

## Self-review (13 a-g) and the independent reviewer
Self-review a-g: shoulders/armpits clean to raise 110 (capped there); elbows bend without candy-wrapping
(roll gate 0); wrists under 35; hooves planted in Idle/Spit/Claw/Hit, laid on one ground speed in Walk/Run; the
belt no longer tears on a spine twist; wings never read as poles at the game camera in the loops; death topples
about planted balls, wings slump folded to the sides (not upright sails).
Independent reviewer (one subagent, fixed checklist, sheet paths only). Flags and what was done:
1. Death plank / feet leave the floor before the hips land: checked. The balls stay on the floor (0.0 cm miss)
   until the hips land at frame 105; the hoofs pivot up onto them as he tips (what the reviewer saw as feet
   lifting). Kept; the slide metric before landing (26-34 cm/s p95) is that pivot, listed as a minor.
2. Loincloth front: thighs show through. Checked against the rest pose: the raw Tripo cloth is tattered with
   holes and the thighs under it carry Tripo's low-detail hidden texture; the hem follows the legs (kilt in legs
   mode), no cloth pierced. Accepted minor.
3. Near wing edge-on in strikes: claw strike's downbeat removed (wings flare back instead), spit strike flares
   the wings wide. Fixed.
4. Spit and Claw strikes too alike: Spit strike reworked: arms flung back and down, chest and jaw thrust at the
   target, face up to it; Claw keeps the high wind-up and the raking reach. Fixed.
5. Tail rod-straight in Run / root knob: minor, accepted.
Manager lessons applied after: triangle budget (27.4k -> 17.9k), no loincloth back, Hit a real recoil with the
claws pulled in (it was a wide rock), no frozen hold in Death (last-breath drift), stock animations stripped.

## Accepted minors (close-up only)
- Death: the hoofs pivot up onto their planted balls while he tips (26-34 cm/s at the hoof tip before the hips land).
- Pale, faceted texture on the thighs under the loincloth (raw Tripo hidden-area texture), seen through the cloth's
  tears when a thigh swings forward.
- Small dark pinch at the navel (in the raw model at rest).
- Lumpy ridges at the wing roots between the shoulder blades (back close-ups only).
- Distal tail nearly straight in Run (side view only); tail root reads as a knob from directly behind.
- Shoulder raise past 110 (never keyed) shows an armpit plate.
