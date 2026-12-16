# Talitha's floor (3-3, the Refectory, as her floor) — review

Game branch: `ruth-talitha` (DoH). Reach it from the dev console: `story floor`.

## tour_z2.mp4 (1:40, zoom 7)
A review tour: she is set down by each part of the floor in turn (fade between parts) and it plays out:
1. start: the banner, her own body, the fear meter (heart bar, top left) and the hint line;
2. sneak past an idle one (hold heavy attack: slower, quieter);
3. caught: the repel pulse (attack) throws them back, never kills;
4. a lit niche: she hides, what hunted her loses her, her heart slows (she will wake here if she faints);
5. Hell twists the floor: a stone wall rises across the corridor ahead (held a while when it is the only way on; never seals the way to the shop);
6. hands from the walls grab her ankle (slowed, fear jumps);
7. fear full: she faints and wakes in the last niche / calm room she reached;
8. Ser Gideon waits midway: the meeting (portraits), he walks with her; his holy aura calms her heart but burns (HP drain, never below 1);
9. her marks: the bloody handprint and the ribbon on a nail (for Ajvar to find later);
10. the shop man: Gideon will not go near him; she talks to him and unmasks him (wings; "Yes. I am his father."), and the floor ends with Ajvar back.

## autoplay_k12_sheet.jpg
One frame every 30 s of a 10-minute scripted autoplay (a bot walking her route; not a player) used for tuning faints/soft-locks.

## Systems
fear/heartbeat meter + vignette + procedural heartbeat; noise radius (fear, sneak, still, hidden); spotting with line of sight; chasers lose her when hidden/out of range; repel pulse (strength grows with fear); faint -> wake at checkpoint (lit niches, marks, Gideon, calm rooms further on), damned pushed away, 8 s calm; twist walls (plain corridor only, nav-checked); wall hands; Gideon (aura heal-of-fear + burn); marks saved to Story.state.talitha.marks; unmasking -> key, floor done; co-op partners are shades. No elites, no room events, ~55% of the damned, nothing near her start, niches or Gideon.
Tests: tests/story_tests.gd `story_talitha` (all passing).

## Round 2: tour_z5.mp4 (game b7fc8beb), after the first final check (FAIL)
Fixed:
- The Merchant's wings: a flash, and dark bat wings open from his back between his greeting and her "Why does the shop man have wings?".
- Nothing of the damned in or near the shop when she unmasks him, or when Ajvar comes back.
- A child's HUD: no hotbar, mana, potions or Curse. A big FEAR meter with a pulsing heart, a small HURT bar, and one line of words that replaces itself (no pile-ups).
- She has her own soft warm light.
- The shifting wall is the floor's own brick wall.
- Hands are pale with fingers, out of a glowing crack.
- Marks are bigger, on walls the camera sees, and make a glint. The ribbon is a red bow on a nail.
- Niches are warm candlelight (no purple disc).
- The camera frames Gideon when he speaks, and he has a portrait, cut from AMSA's concept art.
- Her pulse is pale (not the damned's red).
- Blows hit her at 30% and mostly frighten her.

(autoplay_k12_sheet: one frame every 30 s of the first ~5 minutes; it shows tuning, not a finished route.)

## Round 3: tour_z8.mp4 (game 1341a4e4), after round 2 (FAIL)
- The tour now sets her beside each beat, so Gideon's meeting and the unmasking are on camera. In round 2 the random layout kept both out of shot.
- Gideon turns to her, and the view widens to hold them both while they talk.
- The unmasking: she stands beside him, there is a flash, and his wings open, then the dialogue.
- No Curse badge until the floor ends.
- Hands come out of walls the camera sees.
- Niches throw off whatever chased her.
- Nothing is near Ajvar when he comes back.
- "seen!" shows instead of "sneaking".
- The start line waits for the banner.
- The first wake has its own line.
- The handprint is bigger, with a faint red light.

## Round 4: tour_z12.mp4 (game 5cc4eaf1), after round 3 (FAIL)
- The marks sat on the cell edge, inside the wall's stone, so they were invisible. They now go on the wall's real face (found by a ray), on bare stretches only (no shelves or buttresses). A test checks each one is within 0.15 m of the face.
- The wings fold away before Ajvar comes back.
- Gideon walks over to her before they talk.
- No mimics on her floor. Nothing is left standing on her when she wakes.
- The push is stronger.
- The tour turns the camera to the twist wall as it rises.

## Round 5: tour_z14.mp4 (game 79d4c190), after round 4 (narrow FAIL: the twist wall)
- The shifting wall now rumbles first (0.9 s), and a red seam glows across the corridor with a red glare. It grinds up over 1.8 s with dust and small shakes, then the glow fades.
- The tour holds the camera on it, at about 0:30–0:34. tour_z14_twist_strip.jpg shows 2 frames per second of 0:28–0:40.

## Final: PASSED (Fable round 5). Showcase: showcase/talitha_floor_showcase.mp4 (game 603dcd8d)
A 2-minute tour of every part of her floor, in order:
1. the start;
2. sneaking and her push;
3. the lit niche;
4. Hell grinding a wall shut;
5. hands from the walls;
6. fainting and waking;
7. Ser Gideon;
8. the handprint and ribbon;
9. the Merchant's wings;
10. the hand-back to Ajvar.

Fixed after the check: she now shows in full through the dialogues (an i-frame blink had left only her outline).
