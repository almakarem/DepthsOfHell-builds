# gideon-story-model, follow-up 3 (2026-12-28): the two new breaks from the 48aa861b review

Branch `gideon-story-model` is now at **728bd85c** (fast-forward from 48aa861b, pushed). All takes: D3D12 Forward+, 1280x720, fixed 30 fps, on a hidden desktop.

## 1. Prologue: Ajvar froze mid-stride through the talk, then popped to his idle

**Cause.** A dialogue line pauses the tree, and every AnimationPlayer with it. The move's end called `loop("Idle")`, which starts a blend. The very next step was a line, so the tree paused on that frame and the blend froze on the walk pose. When the line ended, the blend finished in about 4 frames: that was the pop at 18.3 s. (This started with follow-up 2's `stop_once()`. Before that the walk never really showed, so he idled while gliding.)

**Fix** (`scripts/story/prologue.gd`):
- At the end of every shot move, the locomotion hook is let go.
- The figure is handed back to its idle over `MOVE_BLEND` (0.2 s). For Ajvar this is `Prologue.ajvar_idle()`, the exact clip his own locomotion picks, so nothing blends again after.
- The blend is waited out before the next step can pause the tree.
- Each move's end is recorded in `move_ends`.

**Proof**
- `prologue_close_8-20s_ajvar_crop.jpg`: from 9.5 s he stands feet-together on his idle through the whole talk, and there is no pop at 18.3 s. Checked frame by frame at 30 fps over 17.8-18.8 s: smooth.
- `prologue_close_8-20s_ajvar_crop_BEFORE_48aa861b.jpg`: the same window on 48aa861b, trailing leg and all.
- `prologue_close_8-20s_strip.jpg`: the full frame of the same window.
- `after_prologue_close.mp4` and `after_prologue_game.mp4`: the full takes.

**New checks** (story_prologue):
- At a move's end he idles on his own idle (`AJ_Idle`), playing, the tree not paused, the hook let go, and the clip still advancing 0.1 s later.
- Every move of the whole played prologue ends on its idle and is playing.

## 2. Talitha: Gideon's exit fade was not whole, then the rest vanished in one frame

**Causes.**
1. *The plate pass ignored transparency.* `gideon_plate.gdshader` (his plate steel, a second pass) set `ALPHA = m` outright. In a spatial shader, ALPHA starts at 1 - the instance's transparency, so overwriting it kept the pauldrons, breastplate and leg plates opaque over a faded body (the "hollow dark torso").
2. *The fade started too early.* It ran beside the 2.5 s wait instead of after it: in a parallel Tween the first tweener joins the interval's step. So everything still showing was freed at 2.5 s, in one frame, along with his light.

**Fix**
- `gideon_plate.gdshader`: `ALPHA *= m`. This is identical at transparency 0, so the fight's look is unchanged.
- `Talitha.fade_whole()`, run after the wait (`tw.chain()`):
  - every GeometryInstance3D under him, the sword and shield on their bones included;
  - every pass of their materials (alpha-scissor or hash passes are blended first);
  - his light's energy, over the same 1.2 s.
- A depth-only lining is drawn under each fading surface (CharacterModel's ghost-lining trick), so his inside and the back of his shield never show through. It and his passes draw after the scene's other see-through layers. Otherwise the lining's depth hid the floor's own layers behind him and left a lit silhouette in the game camera (seen on 241766aa and fixed in 728bd85c).
- The exit is now `Talitha.gideon_leaves()`. Its behaviour is unchanged; the take can call it.

**Proof** (`--exit-here`: the floor is random, and Hell's twists kept the walk from reaching the shop's door in 5 of 6 natural takes this round; in the one that did, he stood half behind a wall under the line's text. So the take calls the game's own exit where he stands.)
- `talitha_close_exit_fade_10fps.jpg` (728bd85c): his line, the 2.5 s wait, then cape, head, plate, legs, sword, shield and light all fade together to zero over 1.2 s. He is gone at 24.9 s with nothing left behind.
  - The fire on the floor and the violet orb near the end are that floor's own events, not his.
- `talitha_game_exit_fade_10fps.jpg` (728bd85c, game camera): the same. The round-shield knight that stays is one of the floor's damned, not Gideon.
- `talitha_close_exit_fade_10fps_clearview_241766aa.jpg`: a clearer room, one commit earlier (the lining without the draw order).
- `talitha_close_exit_fade_10fps_BEFORE_lining_1c9acbee.jpg`: whole and uniform already, but at the fade's first frame his inside and the back of his shield showed through. That is why the lining was added.
- `after_talitha_close_lp.mp4`, `after_talitha_game_lp.mp4`, `after_talitha_close_lx.mp4`: the full takes.

**New check** (story_prologue, his story body):
- `fade_whole` waits for what the tween holds first.
- After it, every part of him is at transparency 1 and his light at 0.
- No pass of his materials sets ALPHA outright or cuts out.

## Tests: 4 story groups, headless, `story_prologue,story_talitha,story_memories,story_interludes`

| run | ok/FAIL | SCRIPT ERROR | ERROR: | Talitha | memory | Ruth | prologue |
|---|---|---|---|---|---|---|---|
| base ffa2b28a (x3, earlier) | 94/0 | 0 | 0 | 43 | 19 | 16 | 16 |
| 0d890189 / 79862e32 (x3) | 98/0, 98/0, 96/2* | 0 | 0 | 43 | 19 | 16 | 20 |
| 241766aa (x3) | 98/0 x3 | 0 | 0 | 43 | 19 | 16 | 20 |
| **728bd85c (x3)** | 98/0, 96/2*, 98/0 | 0 | 0 | 43 | 19 | 16 | 20 |

\* "what hunted her loses her" and "hidden, her heart slows fast": Talitha's known flake. These two checks fail the same way on base ffa2b28a (rep_btal_2, rep_btal_4).

Prologue +4 = the two move-end checks and the fade check (above), plus the mid-move walk check from follow-up 2. No test stopped early: every group's count matches in every run.
