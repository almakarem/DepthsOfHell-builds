# Gideon k20m/k20n: sword-arm MOTION on the fixed mesh (worker gideon_mot)

Game branch `tripo-rigs-gideon-motion` (clips k20n7, md5 f8048716). Model untouched (fixed mesh at ba6ad2fa; the gauntlet worker owns the glb).

## What changed (AMSA's 2nd note + the sword-arm audit, 826362e)
- **Guard / idle / walk / block / judgement hold** from upper-arm FLEXION: upper arm forward ~30 deg and out ~12, elbow ~80 deg bent in front of the hip,
  fist in front of the right hip, blade ~60 deg up and forward/out (the GAMMA-45 grip, wrist within 15/15/15). No more elbow pinned to the ribs with the forearm flung out.
- **Oath**: guard -> cocked over the right shoulder with a ~22 deg chest twist + hips lead -> contact with ~15-20 deg elbow bend -> follow-through
  across to the left hip -> brought round OUTSIDE (never across the helm, sword-to-helm min 16.9 cm) -> re-cock ... -> guard.
- **Dawn Arc**: wind-up cocked HIGH behind the right shoulder, dropped to his right, rising cut to an extended high finish. Ribbon worst turn 3.1 deg (limit 12; k20c5 was 13-17).
- **Last Rites** raise: fist at head height in front of the shoulder, elbow forward. **Charge / shield hit**: sword cocked and ready. **Lance** recovery: back to guard.
- **Great shield** (1.30 x 0.78 m): mount 8 cm lower, left-arm IK layer 6 cm lower / 4 cm forward, tilt soft-clamped to 14 deg; in sword moves the shield follows the chest (35 %).
- **Socket (root cause #3)**: the grip tilt lives in the handslot.r TRACK (GAMMA 45 deg toward the forearm, every frame of every clip; rest unchanged so RigClips.retarget keeps it). The in-game probe matches numpy (max 2.9 deg / 1.9 cm at a fast-cut frame; rests equal). Fist under the crossguard, pommel below the little finger (zoomed in game).

## Gates (k20n7)
wrist 0 / snaps 0 / lock 0 / over-head 0 / elbow-above-crown 0 / elb3 rule 0 (both arms) / elbow_gate PASS / hum>90 2 / floor 76 (Consecrate's planted sword, by design)
hclear: fist-helm min 21.5 cm, sword-helm min 16.9 cm, blade hidden max 0 %. Forearm volume (skin21, body+shell+sleeve): twist and wrist bands >= 98 %, elbow crease 84.4 %.

## Files
- `gideon_k20n_holds_*`, `gideon_k20n_moves_*`: game camera, facing / front-left / front-right / close (turn +80).
- `gideon_k20n_vs_amsa_ours_k19_and_reference.jpg`: AMSA's k19 panels, the new holds, AMSA's reference.
- `gideon_k20n_inner_elbow_closeup_*`: in-game close-ups of the sword arm (the elbow mesh itself is the gauntlet worker's).
- `stills/`: every still at full size. `gideon_k20n_before_after.mp4`: BEFORE (k19f10 clips + old shield) | AFTER, floor 12 seed 52, z8 then a close camera.

## k20 MOTION FINISHER (fin/)
Relaxed-guard idle, Last Rites shield braced (no arc), left-wrist gate 790 -> 0, shield-top cap; gates, probe and before/after stills in `fin/README.md`.
