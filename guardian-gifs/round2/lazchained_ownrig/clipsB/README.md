# Lazarus, Second Circle Form (lazarus_chained): gate B, his own clips

Code is on tripo-rigs-lazchained (not merged), commit 24a73d4. The rig is b7 (gate A, passed), plus one weight fix (item 1). The clips were made on Lazarus's pattern: `gmoves_c1.lazarus_own(prefix="lazarus_chained", chained=True)`, 60 fps, with smooth_clips, the stance lock and the floor pass.

## Contents
- `pages/gB_<clip>_pNN.jpg`: per frame, at the game camera's zoom 12 and zoom 8 (the game's pixels x2.5), plus medium close-ups of the upper and lower body from the front, the game camera, his right side and the back. Death and rise are shown at every 60 fps frame. idle, roar, sweep, cross, brand, tripwire, strangle, under, emerge and sealbreak are shown every 8th frame; walk, run, block and cyclone every 6th; hit every 4th.
- `lazarus_chained_clipsB_review.mp4`: every clip in turn at 30 fps, with the game camera and the front view side by side.
- `ingame/lazarus_chained_ingame_take_zoom8_sound.mp4`: guardian_fight in the open floor of the room (`--open=4`), zoom 8, full volume, 60 fps. The take runs sweep, cross and brand, then tripwire, strangle and under (he burrows and emerges), then the enraged sealbreak and cyclone, a hit, the death at 36.67 s, the 2.5 s lie, and the rise. `ingame/moves.txt` lists the move times.
- `ingame/death_lie_rise_stills.jpg`: 24 stills from 36.5 s to 44.1 s. `ingame/abilities_stills.jpg`: each ability 0.6 s and 1.1 s after its start.
- `proof/`: the prop gate at 60 fps (`prop_gate_k7.json` and `.txt`), plus the bake log lines (floor pass, smoothing, death plant).

## Gates
- **Caps:** CAPWARN 0 over the whole bake.
- **Prop gate at 60 fps** (axe through body, shield through body, axe through shield): 0 crossings in every clip a player can see. The one exception is emerge f13-20, where the axe's head is in the skirt while he is still wholly under the floor. emerge is one of the clips that sinks on purpose, so the frames are hidden.
- **Floor check:** FLOOR_TOTAL 0 (tolerance 5 mm). under and emerge sink on purpose and are not counted.
- **Events:** data/guardian_events/lazarus_chained.json was regenerated from this bake. Each blow lands at the game's hit fraction (0.42 of the clip): sweep 0.83 s, cross 0.75 s, tripwire 0.80 s, strangle 0.88 s, and brand and sealbreak at 1.0 s.
- **Tests:** the Godot import plus the 12 groups. 425 ok, 1 FAIL (Lazarus's own lazarus_chop prop check, 0.022-0.025 m, item 11). All of his checks pass (own_clips_only, miniboss, guardian_death_props, spring_jumps, clip_events and the rest).

## Items
1. **Skirt panels standing up like boards when he lies dead: FIXED** (rig, `rig_a.fill_lost`).
   - Cause: 15 skirt vertices round the belt (34 after the glTF split) were left on no bone. The exporter put them on a root "neutral_bone", so they stayed where they were modelled while the rest of him lay down.
   - Fix: each such vertex now takes its edge neighbours' mean weights, as the last step before export. This applies to lazarus_chained only (`FEAT fill_lost`; `LZC_FILL=off` skips it).
   - The rig was rebuilt as b8, which is b7 plus this pass (same 52545 vertices). 0 vertices are left on neutral_bone.
2. **The rise past his hip-forward cap of 45: FIXED.** The rise was Lazarus's, made for his cap of 70. He now kneels more upright (lean 8, forward foot 0.2 U ahead), and his knee comes up off his hands without the thigh lift.
3. **The forearm roll flipping through 180 between keys: FIXED.** This hit the shield arm in sweep, rise, brand, roar, sealbreak and emerge, and the axe arm in rise. Every key was inside the caps, but the blend between some keys turned the forearm the long way (up to 178). Fixes:
   - sweep: the hit's board placed nearer the follow-through's.
   - rise: the board placed nearer his chest while kneeling, plus a key on the knee that brings the axe up to its rest hold before he stands.
   - brand: a lift key that raises the axe on his right first.
   - roar: the board placed further out to his side.
   - The scratch tool `ev.py EV_MIX=1` now checks caps and crossings at four points inside every pair of keys.
4. **Props through his body between keys: FIXED.**
   - brand: the axe crossed the board as it rose.
   - cross and roar: the board went through his ribs on its way out from rest. A key now moves the board out to his left front first.
   - roar: the board went into the skirt at the end of the shake.
   - sealbreak: the hunch is raised, so the axe and the board stay off his thighs.
   - rise: the axe crossed the board as he stood up.
   - emerge: the board came down through his skull. It now comes down at his left front.
5. **Death.**
   - The weapon drops first: the axe is out of his fist by 0.37 s (frame 22), before his knees go, then he falls in one fall.
   - The feet hold their place until the knees land, slipping at most 0.6 cm a frame. After that they come up behind him as he tips forward off his knees, the same accepted pattern as Lazarus's i5 death.
   - Hips: **FIXED**, a 10 cm rebound after the hips landed. The floor pass lifts him frame by frame, and as his legs eased down behind him it pushed him back up 10 cm over 10 frames. Once down he now never rises (the death "settle"), so the fall eases straight into the lie.
   - **FIXED:** the last links of his right wrist chain lay 8 mm under the floor in the lie. The settle now keeps the whole mesh at least 3 mm over the floor.
6. **Rise:**
   - He rises from the lie with his own rise. DroppedProps brings the dropped axe back into his hand, and the board stays on his arm. In game he stands back up at 41.5-44 s (the red glow is the game's resurrect effect).
   - tests/miniboss checks that he dies in lazarus_chained_death and rises within fake_death_time + 4 s.
7. **The abilities each read at the game camera:**
   - sweep: wound back high on his right, then swept flat round in front of him, edge leading.
   - cross: axe and board up in an X, then a chop down across him.
   - brand: the axe raised, then thrust out to point at the foe and held.
   - tripwire: crouched with the axe back low, then flung underhand.
   - strangle: a hook out at the neck, then a haul back with the board punched out.
   - under: a crouch behind the board, then down into the floor; he comes back in Lazarus's emerge.
   - sealbreak: a hunch, then a burst out wide that shakes. It does not read as a T-pose.
   - cyclone: a spin with the axe head higher than in Lazarus's whirl.
   - The board faces the foe in guard in every blow.
8. **Hanging chains:** spring runs from both upper-arm bands and both wrist shackles. In the take they hang from the bands and shackles and swing with the moves. In every frame of the take that I looked at, none trails flat or passes through bone. **Accepted minor:** a run hangs straight down on its own between blows (that is how springs hang at rest).
9. **The hit from the take is accepted minor.** It shows his hit flash (white) for about 0.2 s, as every Guardian's does.
10. **The prop gate's emerge f13-20 is accepted minor.** The axe is in the skirt while he is wholly underground (hidden).
11. **NOT FIXED (not his, not this round's):** the guardian_clips group reports "lazarus: standing (lazarus_chop), his axe and shield are where the clip holds them (0.022 m off)". That is Lazarus's own check. Neither his files nor the game code were changed here, and his lazarus_clips.glb and lazarus_tripo.glb are untouched.

## Voice and audio gaps (nothing generated)
- `audio_req/lazarus_chained_voice.json` is on builds branch claude/project-thread-mccams (d2394ff), in the format of the Isaac request: 9 shouts x 3 takes (the 8 abilities and enrage) and 14 efforts, 41 takes in all, on guardian_male with voice_fx.
- Gaps: he has no recorded efforts and no shouts. His grunt, roar, cast, breath and hit voices are silent entries in data/guardian_sounds.json until those takes exist.
- His foley uses stand-ins from the heavy kit. Missing: bone footsteps, chain swing and whip, the cast sounds for brand and sealbreak, the chain haul for strangle, the bone fall, and the board's drop.
