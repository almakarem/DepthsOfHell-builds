# Madame Usury (madame_usury) gate B - bake k12 on rig b20

Rig b20 = gate A b18 + the low gown weighted to the four spring_robe chains (rig_a robe_swing: 70% of the low gown's
hips weight and 75% of its leg weight away from the shins, so the hem is carried by the chains). The rest pose is
unchanged. The clips key the chains: they follow her legs (75%) and swing on top as damped pendulums; in the death
the follow fades to 50% and the gown narrows and settles toward the floor once she is over.

Clips (60 fps): idle 3.6 s (loop), walk 1.4 (loop), run 0.56 (loop, the chase: a quick-stepping glide leaning
in the back), hit 0.5, roar 2.4, bolts 1.9, contract 3.1, hands 2.4, foreclose 2.4, swipe 1.45, death 2.6.
The contract scroll is in her right fist; her left hand is free (it casts).

Sheets: 10_ every clip at a regular step (game pitch yaw 0/45/90 + zoom-8 silhouette); 20_ close-ups of the key
frames; 30_ the death every 3rd frame; 40_ silhouettes (held/windup/hit); 50_ the attacks at yaw -45..45 (the
scroll against her face); 60_ the dropped scroll against the floor; 70_ strips; 80_ the stocking gate's worst
frames (red = black stocking showing outside the gown); 85_ the shoulder-raise peaks at the game camera.

Checks on k12 (numbers):
- rule 1 (walk, run): hip forward <= 21.6, hip back 0, knee <= 26.2 (limits 25 / 15 / 30); 0 failing frames
- caps: 0 past-cap frames in every clip
- shoulder forward/overhead raise past 85: 0 frames in every clip. Raises past 85 are sideways only: hands left
  92 (f64), roar left 85.5 (f61), death right 110 (f89, the catching arm); crops in 85_
- scroll vs head: >= 62 cm in every clip, 0 frames under 8 cm; face cover at yaws 0, +-45, +-90, 180: 0 in every clip
- stocking gate, game-pitch views (front, fl45, fr45, side-on l/r): walk 0, run 0, hit 0 frames; death 12 frames of
  <= 28 px specks (of a 400 px render) side-on while she tips (f74-f86). Horizontal side views (not a game view):
  walk 5 px, run 17 px at the boot top; death up to 1067 px looking up under the tipped hem
- loop seams: idle 0.6 deg, walk 2.5 deg (foot.r), run 5.1 deg (foot.r; its largest frame step is 9.9)
- pops: death feet <= 5.1 cm/frame, hips 8.7 cm at the landing (f97); swipe the slap 19 cm/frame (the strike)
- curves: worst one-frame turn swipe wrist.r 46 deg at f31 (the scroll's slap), foreclose wrist.r 35 at f57
- the hem (chain turn, follow + swing): walk 10.5, run 20.6, hit 19.1, death 25.1 deg
- silhouettes at hit time 0.42: most alike roar~hit held 0.790; nothing above 0.9
- the dropped scroll rests on the floor at 0.004 m (12 cm tall roll) from f48 to the end
- foot slide: walk 3.3/3.9 cm, run 3.3/2.7 cm (stepping), death 1.4/1.0 cm until she falls
- limb gate: clean except the death (left hand 3.6 cm into the gown at f37 for 3 frames; the left arm 2.8 cm on 4
  vertices while she lies)

Reviewer (independent, sheets k11 + checklist only) flags and what was done:
1. death: the gown stays a rigid tube lying down (serious) -> rig b20 puts the hem on the robe chains; in the death
   they narrow and drop the bell once she is over. Narrower and lower now; it still reads as a long skirt lying
   sideways at yaw 90 (the cloth has no sim)
2. death fall stiff, no knee buckle -> the knees now give as she tips (up to 22 deg) and lie bent (38 deg)
3. attack silhouettes alike (hit/roar/contract/hands) -> checked against the IoU numbers (max 0.79 at hit time, none
   over 0.9); not changed
4. run barely differs from walk -> run lean in the back raised (spine 11, chest 9) and a bigger free-arm pump
5. roar long sideways arm hold -> sideways, not forward/overhead; shoulders clean in the crops; kept
6. scroll near the face at yaw 90 -> face gate 0 at +-90 in every clip; kept
7. arms past 85 at the strikes -> rules gate: 0 forward/overhead frames past 85; kept
8. free hand pinched (close-up only) and 9. stocking specks (close-up / horizontal only) -> kept

In-game take (floor 21, 4-4, seed 52, zoom 8, 60 fps, 1766 frames; 90_ sheets): roar, chase, interest_bolts,
signed_contract, collection_hands, foreclose, ledger_swipe, death - each plays her own clip, 0 script errors.
The first take showed the game's spring sim streaming her hem out behind her at the chase and at the start of the
death (the gown now hangs on the robe chains): mob_models.json "springs" now tunes her robe chains (stiff, damped,
carried 90%); the second take keeps the gown down. Foreclose holds 6 s (mobs.json): after its 2.4 s clip she
stands on its last frame for ~3 s.
