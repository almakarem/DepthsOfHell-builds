# Gideon k23 -- NOT READY (sword arm fixed; Last Rites read + blade-vs-shield open)
Game: DoH_rigs_gm tripo-rigs-gideon-motion (see handoff k23): mesh fix10d md5 e18a1c20 (unchanged), clips k23d md5 28017fa2.

## Verdict
The sword arm AMSA rejected is fixed (fresh reviewer: elbow off the body, closed inner elbow, straight wrist, blade on the forearm line, fist on the grip, full gauntlet volume, great shield size kept). NOT READY on two HIGHs below.

## Done in k23
1. Last Rites, coordinator ruling (a): for the bash the shield top rises to the chin line (top -1.4 cm under the helm's lowest point at 0.768 s, within 5 cm for 0.72-0.82 s, eased in from 0.52 s and out by 1.12 s), centre +9 cm, 3D helm clearance 55 cm (rule >= 8), lwg snap 0; elbow pole biased out/down in the window so elb3 stays 0.
2. Blade clearance from the shield hand: Riposte sword>hand_l 714 -> 0 (per-clip clearance 22 cm), Kneel 1266 -> 0 (15 cm).
3. Oath sword>hand_l 582 / arm_l 568 (f129-137, blade tip 15-19 m/s): NOT visible at z8 -- the shield hand is behind the great shield from the game camera (oath_z8_f127_137.jpg).

## Gates (k23d + fix10d)
wg20 0 wrist/snap/lock/over (floor 76 planted sword, hum90 2 as before); lwg wrist 0 snap 0 top 0 clr 0; elb3 0; elbow_gate PASS; Dawn ribbon 3.0 deg; hclear fist 21.3 / sword 13.4 cm; forearm volume min 84.4 %; caps = k22k; pops = k22k; floor 0; limb 3326 (rest-pose arm>trunk baseline, k22k 3300); strut 0 fails.
prop_gate sword>hand_l before (k22k, fix10b) | after (k23d, fix10d): Riposte 714 | 0; Kneel 1266 | 0; Oath 564 (+arm_l 558) | 582 (+arm_l 568), not visible at z8.
In-game probe (bonedir, 25 samples): rests equal everywhere; blade/slot parity <= 2.1 deg / 1.4 cm (Oath 2.15 7.5 cm = sub-frame at 10 m/s); 5 cm slotseat matches Blender. Godot tests --only=gideon: ALL PASSED, 0 SCRIPT ERROR.

## OPEN (why NOT READY)
1. HIGH Last Rites bash still reads at the belt from the game camera (lastrites_z8_k22_vs_k23.jpg: belt -> just above the belt). Geometry, measured: the game camera's pitch is 38 deg, so screen height = .79 y - .62 forward. The shield is 0.75 m forward of him (in front of the raised knee of the lunge; the thigh-clearance push keeps it there), so even with its top at the chin its screen top is 0.78 (hips 0.80, spine 0.98, chest 1.13). Tilting the top back only reaches 0.84. Reading at chest height needs the shield within ~0.3 m of his chest, i.e. ruling (b) plus a re-posed bash (standing/step-in, knee down), not more lift.
2. HIGH Blade passes through the great shield (pre-existing, same in k22k: prop_gate sword>shield Riposte 479, Oath 617, Consecrate 387): riposte 0.55 FR/FL, oath 2.15/2.28 (blade tip out of the shield face, hilt behind it), lastrites 1.1/0.38 close-up. Needs a sword-vs-shield clearance pass (like the hand push) or re-keyed wind-ups.
3. MED Shield-arm (left) inner elbow still shows the dark notch AMSA called "cut off" (lastrites 0.38 / judgement 0.68 facing): the k22 vambrace fix was only built for the sword arm.
4. MED Wind-up/follow-through elbows: riposte 0.55 FR flared, lastrites 1.1 chicken-wing, oath 2.15/2.28 forearm across the belly. Consecrate 1.12 FR elbow skyward.
5. LOW (close-up only): lastrites 0.768 crossguard through the fingers; kneel 1.33 gauntlet gaps; dawnarc 0.96 loose fingers.

## Files
pkg/: gideon_phone.mp4, gideon_showcase.mp4 (+contact), clips/*_z8.mp4 per move, sheets/, gideon_k19_vs_k23_before_after.mp4. Take/showcase: floor 12, seed 52, refectory, zoom 8. Peaks: phone -1.6, showcase -1.8, clips -1.8..-2.6 dBTP.
stills/: in-game k23d (facing, front-left, front-right, elbow close-up) for the review set. lastrites_z8_k22_vs_k23.jpg; oath_z8_f127_137.jpg; elbow/ (k19|k21|k22 mesh fix, unchanged); colour match.

---
(k22 README follows)

# Gideon k22 -- NOT READY (WIP, stopped at budget)
Game: DoH_rigs_gm tripo-rigs-gideon-motion 3ae6e0d3 (mesh fix10d md5 e18a1c20, clips k22k md5 c17146d3).

## Fixed
1. ELBOW SHARDS (HIGH): raw Tripo prim 0/2 faces deleted in the arm zone (elbow sphere 10 cm, forearm to 3 cm past the wrist, upper arm to 18 cm, ~2,400 tris/arm) and replaced by a MODELLED vambrace tube (taper fitted to the raw shell, ends over the gauntlet cuff, rolled edges, back ridge) + a top lame that arches down at the crease, on his gideon_elbow steel; rerebrace lame beads share one weight per ring (the Oath spikes were torn beads); round un-fluted wing. verify5 PASS (nodes/skins/IBMs/anims byte-identical, raw prims only lose triangles). elbow/: k19|k21|k22 at AMSA's framing (a40/a55, AH -4.3, zoom 1.6) and k21|k22 from FR and BACK. Wing vs armour, same in-game frame (parry back): wing H238 S.47 V.30 / new vambrace H240 S.45 V.36 / raw plate H240 S.42 V.45 -- not pale (colour_match_*.png).
2. Sword fist ON the grip: handslot.r translation +5 cm along the blade in every clip (slotseat.py; rests untouched): index under the guard, pommel below the little finger.
3. Gauntlet: knuckle lame runs further down the fingers (KNTB 1.0), tighter segment/joint arcs (SEGPHI 96 / ARTPHI 92), tuck 3 mm.
4. Oath shield-hand snap smoothed: lwg all 0.

## Gates (k22k + fix10d)
wg20 all 0 (floor 76 planted sword, hum90 2 as before); lwg wrist 0 snap 0 top 0; elb3 0; elbow_gate PASS; Dawn ribbon 3.0 deg; hclear fist 21.3 / sword 13.4 cm; forearm volume (sleeve + new vambrace) min 85.2 % (k21 84.4).

## OPEN
1. HIGH Last Rites 0.768: shield lifted 10 cm (centre 1.13 -> 1.23 m), shield elbow bent 59 deg, top 10.5 cm under the helm, but from the game camera it still reads at the belt (see lastrites jpg). Geometry: the 1.2 m great shield's grip is 0.39 m under its top, so with top >= 9 cm under the helm the grip can't pass ~1.26 m; a bash 0.7 m forward also projects lower in the iso view. Needs a ruling: allow the shield top up to the chin for the bash instant, or a bash pressed close to the chest (less reach).
2. MED prop crossings (prop_gate on k22f, before the blade-clearance push): Kneel sword>hand_l 2703, Oath 608 (+arm_l 564), Riposte 964; the k22k push (SWC 12 cm) is not yet re-measured.
3. Package (take/showcase/phone/per-move/before-after/stills), tests and the fresh reviewer: running/not done (see handoff k22).
