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
