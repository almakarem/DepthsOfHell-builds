# Gideon k21 final (merged) -- NOT READY (WIP, stopped at budget)
Game: tripo-rigs-gideon-motion (merge bda5193e of tripo-rigs-gideon 17a86031 fix8 + motion 896e5d06; then WIP k21 commit). Mesh fix9 md5 07ae7969, clips k21b md5 b86476c2.

## Done
- Merge: glb 063063ca + clips 29555da7 verified; import 0 errors.
- Motion: (a) Dawn Arc rise restored (n7 IK corrections on keys 2-5): test passes 4.11 -> 5.00 m. (b) shield thigh clearance (leftarm.py measured outer loop): shield>skirt_legs Last Rites 1635 -> 0, Oath 1109 -> 0, Consecrate 273 -> 54. (e) cape hem off the floor (cape_floor.py swings spring_cape_*_2): body floor frames 34 -> 0 (only the Kneel shield -0.5 cm, accepted). (f) stagger shield top over the helm 18 frames -> 0 (lwg top 0). (c) Last Rites sword arm at a carry guard during the bash.
- Mesh: fix9 = fix8 recipe + longer knuckle lames (gauntlet_v4 KNTA -0.8 KNTB 0.6) + 45 stretched raw shard islands dropped near both elbows (shards9.py); verify3/verify5 PASS (rests, skins, IBMs, attributes byte-identical).
- Gates: wg20 wbad/snap/lock/over/elbc/rule 0 (floor 76 = planted sword, hum90 2, as before); lwg wrist 0, top 0, clr 0, snap 1 (Oath 17 deg/frame); elb3 0; elbow_gate PASS; Dawn ribbon 3.1 deg; hclear fist 21.7 / sword 15.4 cm; skin21 84.4 %; caps 274 (f4 265); pops max 0.131 (same); limb 3245 (f4 3352); strut 0 fails; probe 24/24 rests equal, blade max 2.7 deg, slot max 7.3 cm (Oath 2.15, fast frame).
- Tests --only=gideon: ALL TESTS PASSED, 0 SCRIPT ERROR.
- Package: takes k21a + showcase k21s (floor 12, seed 52, refectory, z8), phone cut, z8 clips, showcase contact, stills/ (facing/FL/FR/elbow), elbow/ (in-game before|after inner elbow), gideon_k19_vs_k21_before_after.mp4 (before = k19f10 clips takes reused from n7). Peaks <= -1.6 dBTP.

## OPEN (why NOT READY)
1. HIGH (deciding check + fresh reviewer): the inner hole AMSA saw is closed, but the bent elbow still shows raw Tripo shard plates and the pale fluted wing around the couter (outer/back and inner side), and black shards round the forearm (stills/oath_0.58_elbow.png). Dropping/rigidifying raw islands does not help: the raw prim is an island soup, so deleting more opens holes. Needs a modelled elbow/vambrace shell replacing the raw prim-0/2 faces in the elbow zone (elbow2.py machinery).
2. HIGH (reviewer): the Last Rites bash at 0.768 still reads low (shield top at the belt). The bf/bu lift (0.26/0.16 m) was absorbed by the thigh push/IK reach (lastrites elbow 9 deg, ik err 0.07).
3. MED: the gauntlet fist still shows a dark gap at the middle/ring knuckle and rolled lame ends in the grip; the hand sits high on the grip.
4. New prop crossings vs f4: sword>hand_l Riposte 462 -> 1006, Oath 331 -> 643, Kneel 1622 -> 2966; Oath sword>arm_l 311 (shield hand moved into the sword path by the thigh push).
5. Idle front-left blade reads short (unchanged).
