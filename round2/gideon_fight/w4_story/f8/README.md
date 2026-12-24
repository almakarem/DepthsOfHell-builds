# Gideon's story end on his real kneel (W4, gf_story, round f8)

Branch `gideon-fight-story` at `b668d907` (DepthsOfHell). It merges W2's real kneel
(gideon-fight-wipes 464fe656) and the k8 cape (d52d209c, with the laid-hammer fix e33a3ba6).

Filmed in the game with `--scenario=gideon_story --branch=finish|spare --insets`:
- finish at 60 fps, spare at 30 fps, 1280x720, with a frozen-frame guard;
- the game camera (38 degrees, zoom 8) is the big view;
- two inset views sit in the bottom corners, front-left and front-right of him, at his height.

The take only walks the hero and picks the menu options. The rest runs through the fight's own code.

## What is shown

**The real kneel.**
- Beaten at the stone, he lays his arms down first (GideonHoh.lay_arms): the shield is planted upright at his left, the hammer flat at his right, both off his hands.
- Then he kneels on his own clips: kneel enter, then the held loop (gideon_hoh_kneel_hold).
- The stills: `halo_00`, `still_halo_rest_f1520`.

**The halo rule.**
- At the same beat of the enter as before, his halo falls off his bowed head and settles flat on the stone in front of him.
- It never lands under him:
  - 0.4 m or more clear of his kneeling body;
  - 0.4 m or more clear of where his body will lie if he is finished (his death clip's last pose, read from its keys, with his body's and head's thickness);
  - off his laid arms, and off his hands on screen.
- Here it rests front-left of him, past the shield: 1.45 m ahead, 1.07 m clear of his body, 0.61 m off the arms, 0.63 m off his hands.
- Finished, he lies 0.44 m clear of it, seen from above.
- It is hidden behind the shield's top for about 6 frames mid-fall, and whole once it lands.
- The stills: `halo_01`-`halo_04`, `still_fallen_f1920`.

**The join (Finish).**
- From the held kneel into his death clip at 1.5 s of it (knees on the grass), with a 0.35 s blend of the drawn pose.
- No snap: the hands unclasp and he leans into the fall.
- The test checks every frame for a spike; none.
- The stills: `join_00`-`join_05` (f1720-1760).

**Spared.**
- He rises with his own rise clip. His laid arms fly home and land in his hands as it ends.
- He walks off armed, and the halo stays on the grass.
- The stills: `rise_00`-`rise_04`, `still_arms_home_f1064`, `still_walkoff_f1200`.

**Note for AMSA: the halo left on the grass is on purpose.** It is a story beat, not a leftover. Heaven has let go of his hand: spared, he takes up his own arms and walks into the dark without it. Finished, it lies by him.

**The hero.**
- He stands aside at a spot 0.8 m or more off the laid hammer, shield and halo, on screen and on the ground.
- Here: 0.87 m (the hammer).

## Tests (headless)

- story_gideon: 113 ok, 0 FAIL, 0 script errors, 0 "was freed".
- The 13 gideon suites: 590 ok, 2 FAIL. Both FAILs are vfx_gideon's charge test, which picks its charge lane blind. That test is being fixed separately; vfx_gideon alone is 51 ok, 0 FAIL.

## Routed, not in this round

- The returning arms' wake during the rise (`rise_02`, `rise_03`: thick orange streaks) is W2's to fix (the recall wake cut).
- The loot beam's wide pale slab over him in the finish (`join_*`, `still_fallen`) is being fixed by W3 on gideon-fight-drops: the drops move 1.5 m or more clear of his body and the halo, with no beam over him at the game camera.

The final finish and spare takes will be shot on gideon-fight-int once both changes and W3's sun stone (G11) are merged there. On the story branch the Sun Sigil still shows as the old pale grey pyramid.

**The Dawnbreaker's Lv 40.** The take's hero is level 40 (gideon_fight_take.gd sets it). GideonDrops.item_level takes the higher of the floor's drop level and the hero's level, capped at 5 over the hero. The door floor is at most floor 17, so its drop level is at most 18 plus any Threat bonus, and the hero's 40 wins. The item is Lv 40: the hero's own level, 0 over.

The sheets are full-size crops, nothing scaled down. Each row is the game view, then front-left, then front-right.
