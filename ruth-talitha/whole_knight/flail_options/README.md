# Whole Knight: weapon options (owner to choose)

Same rig (b18s) in a ready stance, all three at the game camera (orthographic, 38 deg down, 45 deg yaw from his right `game_r` and his left `game_l`) plus a low front view. The flail is a quick block-out built for these renders only (leather grip, iron haft, 7 links, spiked ball); its chain hangs straight down from the haft tip. The Tripo candidate "spiked mace with a chained handle" is a flanged mace with a short decorative chain, not a flail, so it was not used.

## (a) Sword only, free left fist (current plan) - a_*.jpg
- Pros: no new prop or spring work; the rig is gated with this sword; clean silhouette; the left fist can grab, punch or shove.
- Cons: the pale CC0 left hand is on show (no gauntlet yet); the left arm has no weapon read.

## (b) Sword right + flail left - b_*.jpg
- Pros: distinctive two-weapon silhouette; the swinging ball reads well from above.
- Cons: the most animation work. Every clip must key both arms, and the off-hand flail needs its own swing timing. The chain needs a spring chain (4-7 bones, like the other props) with colliders on legs, cloak and head; that is the highest prop-gate risk (ball through the cloak or thigh while walking). Two weapons crowd his front at the game camera.

## (c) Flail main (right) + Gideon's sun shield left - c_*.jpg (a free left fist is the other variant)
- Pros: the sun shield matches his tabard emblem; one spring chain instead of two weapons; reads as a heavy, defensive knight.
- Cons: the clips change from sword arcs to flail arcs (wind-up over the head, then a wide swing), with the same spring-chain and prop-gate risk as (b). The shield hides his tabard and emblem from the game camera. The shield here is Gideon's, so the two would share a prop unless it gets reskinned.

## (d) Sword right + flanged mace left, "Twilight Oath" (a sword-and-mace pair) - d_*.jpg
Uses the Tripo mace (tripo-models/...spiked_mace_with_a_chained_handle...glb) at 0.7 scale (about 0.70 m), held on its wrapped grip. Its short decorative chain is part of the mesh: solid, no physics.
- Pros: it matches the Story Bible. It needs no spring chain, so the risk is the same as for a sword. It reuses the sword's hold on the left fist. Both weapons are solid props, the cheapest two-weapon option.
- Cons: two weapons still mean both arms are keyed in every clip. The dark mace barely reads against his dark left side at the game camera from his left (d_game_l). It would need a lighter steel pass or some rim light.
- Prop test (gate A run 3, mace on handslot.l; all numbers are in gateA_run3/report.json, prop "shield" = the mace):
  - Grip seated in the closed left gauntlet.
  - Mace to skull: at least 18.9 cm inside the caps. It is closer only past the caps: up 110 bent 2.6 cm (cap 100), elbow 140 5.1 cm (cap 130).
  - At rest it hangs head-down by the left hip, clear of the cloak. In the squat (past the hip cap) its head reaches the knee.

All four renders now show the steel gauntlets (run 3). Not decided here.
