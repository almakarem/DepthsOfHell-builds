# Gideon story model: follow-up fixes (gideon-story-model, local head f9281bdf)

All takes are real-time D3D12 Forward+ runs at 1280x720, 30 fps, on one fresh APPDATA (no player profile). The game camera is 38 degrees down at zoom 8. "close" keeps the camera on Gideon at zoom 4.5.

## 1. Ajvar's walk in the prologue: fixed

There were two causes:
- player.gd looped his idle every physics frame;
- a "revive" one-shot held the walk back.

The prologue's move step now:
- sets the existing `Player.locomotion_hook` for the length of the move (player.gd is untouched);
- calls `stop_once()` before the walk starts.

The visible rig plays AJ_Walk or AJ_Run for the whole move. A new story_prologue test reads the visible AnimationPlayer's `current_animation` and its position in the middle of a move.

- `ajvar_walkin_feet_10fps.jpg`: after_prologue_close, 6.5 to 8.9 s, at 10 fps. His boots alternate.

## 2. Gideon's strike: fixed

There were two problems:
- the sweep read as a jump-spin;
- he snapped back to idle.

The fix:
- **Clip:** he now uses `gideon_thrust`, his kit's straight lunge. It is the one blow whose blade travels toward the target and lands on a known frame (hit_frac 0.484). His flash, shake and sound wait for that frame.
- **Recovery:** he blends back to idle over about 0.5 s (CharacterModel's own blend out), with no snap.
- **Staging:** the pair now stands in profile to the game camera. Before, Ajvar stood 1.4 m straight between Gideon and the camera, so his body hid the blade and their shoulders met at full lunge. Now:
  - Ajvar stops 2.0 m off Gideon's left front;
  - both turn to face each other over 0.18 s;
  - Gideon's thrust is angled 8 degrees toward the camera, so the blade passes in front of Ajvar.

**Gate**, measured at the contact frame (hit_frac). Numbers are printed by the take:

| | close | game |
|---|---|---|
| body gap (skinned meshes at the drawn pose, weapons left out) | 0.265 m | 0.265 m |
| blade tip vs Ajvar's torso, in screen depth | 0.46 m nearer the camera | 0.46 m nearer the camera |
| blade samples drawn over Ajvar that are in front of him | 8/13 | 7/13 |

The samples that are not in front sit at the hilt end, behind Ajvar's own forearm reaching toward Gideon. The tip half crosses in front of his waist.

- `strike_contact_game.png`, `strike_contact_game_zoom.png`, `strike_contact_close.png`: the contact frame at full size.
- `gideon_strike_game_10fps.jpg`, `gideon_strike_close_10fps.jpg`: 44.4 to 46.0 s, including the recovery.

## 3. Duel memory: fixed

- **Purple ellipse:** this was the StoryMarker "rune" echo look. It is now an ember ground glow:
  - additive, with a radial falloff and no edge band;
  - not shaded, and out of the fog;
  - with a few rising ember motes.
  - See `memory_echo_before_after.png`.
- **"STUNNED":** the hidden echo's collision stood 1 m from Gideon's spawn and stopped his first charge, which counts as a wall stun. The echoes now drop their collision during the fight and get it back after.
- **Telegraph during the fade-in:** his AI now holds in "spawning" until the fade-in ends. In after_memory_game the fade dips at 9.2 to 9.6 s and his first telegraph draws at about 9.8 s.
  - See `memory_handover_9.3-10.5s_10fps.jpg`.

## 4. Talitha floor: path and framing fixed; light re-take pending

**Fixed:**
- He follows along the navigation path (`Navigator.path_for`). Each step is clamped to walkable floor, so no walls and no lava.
- The meeting walks the path leg by leg.
- The takes are re-framed so his stop, his line and the full fade are in shot.

**Light pool:** `after_talitha_*.mp4` here were filmed BEFORE the light fix, and they still show the flat yellow pool.
- **Cause:** his OmniLight lit the Cinematic volumetric fog, which is on by default on a fresh profile.
- **Fix (7f5ebdb4, Forward+ only; GL unchanged):**
  - `light_volumetric_fog_energy = 0`;
  - energy scaled by the exposure's gain;
  - the light moved into his chest, with a softer falloff;
  - shadow off;
  - the disc out of the fog and not casting shadows.
- **Re-takes:** queued, not yet filmed.
