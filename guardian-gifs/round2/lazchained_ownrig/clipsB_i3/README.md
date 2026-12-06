# lazarus_chained clips B_i3: the rise fixed

Code: tripo-rigs-lazchained 511a224 (on 3630ed1). Clips baked at 60 fps.

## FIXED: the rise popped
Before (clipsB_i2): on all fours and almost still f42-56, then the torso swung up about 55 degrees, the legs tucked and the shield came up in about 0.2 s (f56-70). The worst frame was f66: the hips jumped 10 cm, the left hand 17.9 cm and the torso 4.9 degrees. The hips also jittered 3-5 cm a frame at f26-38.

After (clipsB_i3):
- He is on all fours by about f30. Then the torso lifts and the knees draw in together, through a halfway key, to the upright kneel at f63. The push-up takes **34 frames (0.57 s)**: the torso is at 57 degrees at f29 and 6 degrees at f63.
- The largest torso change is **1.8 degrees a frame**. The largest move of any tracked point (hips, head, knees, feet, hands) is **6.6 cm a frame** (the right hand reaching for the axe at f8). The hips move at most 3.4 cm a frame, the knees 2.6 cm and the feet 3.7 cm.
- The floor pass's body lifts now follow a smoothed curve, so the hips jitter and the f66 jump are gone. The arms are filtered after the pass. The floor is cleared again in eased bumps. Env switches: LCH_RISE, LCH_RSMOOTH, LCH_RAFILT and LCH_RCLEAR, each `=off` for the old behaviour.
- These are the same as before: the kneel-to-stand (f72-120, same curves), the axe back in his hand (picked up by 0.19 of the clip), the clip length (2.6 s) and the lie in game (mobs.json resurrect_lie 2.5 s; in the take the death starts at 37.87 s and the rise at 42.17 s).
- In game, the most any bone turns in one frame during the rise is now 2.0 degrees for the hips (was 5.2), 1.8 for the chest (was 4.8) and 1.6 for the head (was 4.9).

The curves are in proof/rise_curves.png and proof/rise_curves.txt (grey is before, colour is after). The in-game stills are in proof/ingame_rise_stills.jpg. Every frame of the rise is on pages/gB_rise_p01-14.

## Accepted minor: the left thigh in front of the skirt (under f32-40, cyclone f12-18)
I made one attempt: the under crouch is shallower (drop 0.42 to 0.34, LCH_CROUCH_DROP) and the cyclone bends the knees less (drop 0.16 to 0.12, LCH_CYDROP). The thigh shows a little less, but some of it still shows in the lower front and lower game close-ups. At zoom 8 it is mostly hidden. Before/after crops: proof/under_f32_f40_before_after.jpg and proof/cyclone_f12_f18_before_after.jpg. Pages: pages/gB_under_p01 and pages/gB_cyclone_p01.

## Gates
- CAPWARN 0.
- 60 fps prop gate: 0 crossings, except emerge f13-20 (axe x skirt while fully underground, hidden, accepted as before). FLOOR_TOTAL 0.
- 12 test groups: 862 ok, 1 FAIL: "lazarus: standing (Idle_Combat), his axe and shield are where the clip holds them (0.095 m off)". This is Lazarus's own rise-props test, not lazarus_chained. It fails the same way (0.095 m) with the committed 3630ed1 clips restored, so this change did not cause it. It is the timing race noted in run_tests.gd.
