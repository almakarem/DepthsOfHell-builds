# Waster (avarice_waster) gate B - bake k10

Clips (60 fps): idle 3.4 s (loop), walk 1.5 (loop), run 0.95 (loop), tug 1.2 (loop), hit 0.5, roar 2.4,
hurl 1.9, spill 2.4, slam 2.1, hook 1.8, rake 1.45, death 2.4. The sack is held in the left fist, slung at the left shoulder.

Checks on k10 (numbers):
- caps: 0 past-cap frames in every clip (shoulder back <= 30, hip forward <= 45, arm across 0)
- sack vs skull: >= 24.5 cm in every clip (death included), 0 frames under 8 cm
- face cover by the sack at yaw -45..45: 0 in every clip
- prop/body under the floor: 0 frames; dropped sack in death rests at 0.004 m from f60 to the end
- foot slide: 0 in all planted clips; walk 2.5 cm, run 1.8 cm (stepping)
- death: feet <= 4.8 cm/frame, hips 5.3 cm at the landing (f101)
- loop seams: idle 0.2 deg, walk 2.2 deg (foot.r), run 4.7 deg (foot.r), tug 1.0 deg
- curve read-back: worst one-frame turn 25.7 deg (hook wrist.l f88), spill 22.6, death handslot 19.9

Reviewer (independent, sheets + visual QA checklist only) flags and what was done:
1. hook and rake strike poses alike -> hook now casts the sack forward at hip height standing, rake sweeps low and wide crouched (no longer in the most-alike list)
2. slam hides the face at impact -> less bow (22 deg), head lifted
3. hurl hides the face -> head up, throwing arm kept up through the follow-through
4. tug barely moves -> bigger heaves (lean, drop, turn, haul arm)
5-10 (hurl spin, death f21-24 side view, death f102 landing, close-up-only cuff and thigh contact): checked against the curves/pops, not changed

Known faults: arm_l>trunk limb gate ~4.7 cm on 6-7 vertices in the carry (the rest pose of this fat body already overlaps; not visible from the game camera); tug windup reads close to hit held (IoU 0.84).
