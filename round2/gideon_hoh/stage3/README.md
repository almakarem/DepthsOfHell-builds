# Gideon, Hand of Heaven: stage 3, batch 1 (throw, swordcombo, javelin, shieldthrow), WIP for steering

Branch `tripo-rigs-hoh` 20f05935: `tools/character_fit/gideon_hoh_loco/gmoves_s3.patch` holds the new key poses (`t3_*`, `c3_*`, `j3_*`, `s3_*`). **They are not installed yet**: the clips glb is unchanged and there is no in-game hit check yet. Lengths and hit fractions are kept: throw 0.47, swordcombo 0.26/0.48/0.74, javelin 0.50, shieldthrow 0.38.

## Files in `batch1/`
- `silhouette_sheet.png`: the key and strike poses at the game camera. Top row is new, grey row is the old installed version.
- `sequences_throw_sword_javelin.png`: gamef and side views. Its shieldthrow row is an older try; ignore it.
- `sequence_shieldthrow.png`: the current shieldthrow.
- `old_installed_keys.png`: the old clips for comparison.

## Gates (60 fps bake)
- **Props vs head and halo.** Least clearance in all 4 clips is 0.105 m (rule ≥ 0.08).
- **Shield vs legs.** Least clearance is 0.085 m. The old swordcombo was 0.027 m.
- **Hammer head vs helm silhouette** (fl, fr, game, front, gamef). Never crosses; least 0.007 m.
- **Elbow rule (elb3).** 64 bad frames remain, all on the right arm: throw 15, swordcombo 17, javelin 12, shieldthrow 0.
  - Cause: the forearm roll exceeds 60° above 110° flex, and short az spikes appear at the fast cuts.
  - The installed clips got there through the parked k13 arm re-keys; the new clips need their own pass.

## Independent reviewer, main points
- The new poses are clearly more dynamic than the old ones.
- **Javelin draw.** It is right in side view, but at the game camera the level spear points along the view: it foreshortens and lines up across the helm/halo. It needs rotating so it lies across the screen. There is no visible crow-hop.
- **Shieldthrow draw.** It reads high, beside the helm, and the end guard reads as low open arms.
- **Too alike at the game camera:**
  - throw release vs javelin release;
  - sword rising hit vs chop hit (the chop's overhead read happens at 1.72, not at the hit);
  - the throw coil hammer reads "straight up by the halo".
- **Should-fix:**
  - the throw follow-through sends the shield up behind the head;
  - the swordcombo blade crosses the shield low at 1.92-2.08;
  - the javelin recovery leaves the shield behind his back.
