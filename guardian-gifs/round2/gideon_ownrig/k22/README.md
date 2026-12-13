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
