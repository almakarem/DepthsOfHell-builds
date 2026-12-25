# The Warden of the Pit: the fight (review pack)

Branch `warden-fight` (DepthsOfHell), from story-systems 62fac421. Worker: warden_fight.

## What you are looking at
- **Renderer:** DirectX 12, Forward+, Graphics set to Cinematic, Lighting set to High. This is the renderer the game is played on. Every take's `run.log` has a `WARDENTAKE renderer` line.
- **Camera:** the game camera at zoom 8. The take frames both fighters in the space the HUD leaves free.
- **His body:** the Hall Warden stand-in, until warden_body's model lands.
- **Telegraphs and effects:** stand-ins, until warden_fx's effects merge.
- **Not ours:** the large cream discs round the fighters on the floor are the shared Pit shader's calm/ash glow (`pit_ground.gdshader`). wk_pit_fwdplus is fixing them on its own branch.
- **Re-shoot:** this D3D12 set is shot again once at integration, with the Pit fix and the real body in.

## Videos (`video/`, 1280x720, 30 fps, with sound)
- `d3_p1.mp4`, 9.6 s. Bar 1, Phase 1, the Jailer: Broken Oath, Dusk Quake, Pit Charge.
- `d3_p2.mp4`, 24.5 s. Bar 1, Phase 2, Lockdown:
  - Chain Hook, Shackles, Iron Rain, Flail Orbit, Ember Rise;
  - Trophy Throw: a beaten Prince's weapon planted with an ember glow at its foot, then the hero steps aside;
  - the WK pair's trophy throw.
- `d3_p3.mp4`, 13.1 s. Bar 1, Phase 3, Gravity: Crater, Sinking Step, The Pit Swallows.
- `d3_b2.mp4`, 23.4 s. Bar 2, the Warden Unbound:
  - Dark of the Pit;
  - Snuff the Torches: torches out at 3.0, 4.5 and 6.0 s, and one relit by the hero;
  - Blood Tithe;
  - Fallen Oath.

## Stills
- `stills_d3d12/`: the same moves as stills, 1600x900, zoom 8:
  - p1, p2 and p3 (the three Bar 1 phases);
  - tr: trophies in flight, planted, all three planted from the pair;
  - b2: the Unbound;
  - sn: Snuff at 1.2, 3.5 and 6.5 s, then the torch relit.
  - tro: Olivier's balance forced (--princes=olivier). Its two pans are brass dishes with a faint gilt rim.
  - All re-shot at warden-fight ab7bc586:
    - The stand-in's glows (lit patches, trophy foot glows, torch circles, chained islands, the white tell, motes) are scaled by 1/exposure on Forward+, so they read as on OpenGL.
    - Hollow Hunger and Olivier's coins fly as motes, not drawn lines.
    - The stand-in's dust puffs start clear of the floor.
  - A straight horizontal edge can still show beside the hero just after a landing or a dash. It comes from the shared Effects.dust puffs (shaders/particle_mix.gdshader has no depth fade), raised as game-wide work.
  - The d3_* videos predate these changes. Earlier frames are in git history.
- `stills_opengl/`: one OpenGL (Compatibility) frame per phase, kept only as a fallback check.

## Lava uplight (`uplight/`, plus `uplight_review.png` alongside this README)
- **Why:** the Pit floor's cracks glow but cast no light, so in the dark middle he read as a black shape.
- **What it is:** six ember lights just under the floor, at the hottest crack patches.
  - Energy 0.35, no shadows, no haze.
  - The floor's top faces point away from the lights, so the floor stays as dark.
- **Dimming:** Dark of the Pit, a snuffed torch and the Swallows fade it to a faint rim (35%).
- **Scope:** the Warden fight only. The Whole Knight's Pit and the WK Split are untouched.
- **Removing it:** one node (`WardenUplight`), switched off by one const (`WardenFight.UPLIGHT_ON`).
- **Files:**
  - `uplight_review.png`: before and after pairs of the same frame. They were shot at energy 0.30, before it went up to the 0.35 cap.
  - `uplight/him_fallen_oath_crop.jpg`: a crop of him in Fallen Oath, before and after.
  - `uplight/where_the_light_changed.jpg`: where the light changed, ×6. The only change on the floor is the cracks' own shimmer.

## Trophies (`trophies/`, zoom 3.5, OpenGL)
The real props are planted about 1.7 m tall with an ember foot glow:
- Behemoth's blade;
- Verrier's sceptre;
- Luvart's scythe (handle buried, blade up);
- Olivier's balance.

## Close-ups (`closeups/`, zoom 4.5, OpenGL, the Hall Warden stand-in)
Shoulders, armpits, elbows, hands and knees, on the extreme frames of the moves. They are to be checked again on warden_body's real model.
