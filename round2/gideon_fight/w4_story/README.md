# Gideon's real fight: the story side (W4, gf_story)

Branch `gideon-fight-story` at `6b7521dc` (DepthsOfHell). It merges gideon-fight
64899270 and W1's gideon-fight-arena cec38498, so this is W1's real
FieldOfTwoWeeks, not the stand-in.

Filmed in the game itself with `--scenario=gideon_story --branch=spare|finish|death`
(scripts/story/gideon_fight_take.gd). Settings:
- `--write-movie`, 20 fps, 1280x720.
- The game camera (38 degrees, zoom 8; the Hall keeps its own view).
- A frozen-frame guard on every take.

The take drives only what a player would do: it walks the hero, it picks the
menu options, and it lands the zero-HP blows on each form. Everything else
runs through the fight's own code: GideonDoor, GideonFight, Gideon, the
transition, the field, the King's death talk and the Hall. The hero is in god
mode until the death take's fall.

## Clips (mp4 with the game's sound and the voiced lines)

| file | what |
|---|---|
| 1_fight1_zero_walk_to_stone_prayer_hoh.mp4 | Fight 1 at 0 HP. He walks to the prayer stone and kneels; the prayer, the transition, the Hand of Heaven. |
| 2_won_kneel_death_line_talk_choice.mp4 | Fight 2 won. Beaten off his stone, he walks back to it on his death line and faces it along prayer_facing(). He goes down on his knees there: his own death clip, held where the knees land, with the hammer, shield and halo falling. Then talk_open, talk_house, and the choice (Spare him / Finish it). |
| 3_spared_lines_thieves_tired_fire.mp4 | Spare him: spare_thieves, spare_tired, spare_fire. |
| 4_spared_lines_girl_go_rise_walk_into_fog.mp4 | spare_girl (her floor not played: "the girl was never found"), spare_go. He gets up (the prayer's rise) and walks away from the hero into the fog. The hero follows a few steps. |
| 5_spared_back_to_the_door_frame.mp4 | The objective "Go back through the Door of the Sun"; the hero at the frame with its prompt. |
| 6_finish_choice_line_fall_door.mp4 | Finish it: his one line, then he falls forward on it and lies there. Then the door frame. |
| 7_death_door_field_falls_to_him.mp4 | The death rule ("hall", the default). The door on its floor, into the field, fight 1, the hero falls to him, the death screen. |
| 8_death_hall_king_wake_line.mp4 | The Hall wake, with the King's recorded line for Gideon (voice_death_wake_gideon_0). |
| 9_death_door_open_fight1_again.mp4 | Back down: the door is still on its floor and the menu reads "It stands open..."; Open, and fight 1 starts fresh. |

The gifs (480 px) are the same moments, short: g_kneel, g_rise_walk_off, g_finish_fall, g_death_hero_falls.
The jpgs are full-size (1280x720) frames picked by the take's marks. The finish
frames come from the actual fall (guardian_lessons section 16): mid-fall is +0.3 s,
landed is +0.7 s (the body lands 0.57 s after the clip resumes from the knees),
and lies there is +2.0 s.

## What the story side does

- Door: the Door of the Sun loads the Field of Two Weeks (FieldOfTwoWeeks.enter).
  Gideon stands at gideon_spawn and the field watches him. At 0 HP in fight 1 he
  walks to prayer_spot and kneels (Gideon._walk_to_prayer).
- Fight 2 won: he walks back to prayer_spot if he fell more than 0.6 m off it,
  at 1.6 m/s for 4 s at most, faces prayer_facing(), and goes down on his knees
  there. Nearer than that, he goes down where he is, turned to the stone. On an
  arena with no prayer_spot he goes down where he fell. His death line plays
  while he walks; the talk waits until he is down.
- Death rule: data/story_systems.json `gideon_fight.death`, a single flag.
  - "hall" (the default): the normal Hall wake with the King's voiced Gideon
    lines. The door stays open on its floor, and the next entry starts fight 1.
  - "in_place": fight 1 starts again in the field after `death_hold` s.
    Gideon.restart_fight1 is reused, and Gideon's own restart is muted under the
    story fight.
- Talk: lines run 3-10 s (gideon voice_fx chain), with no [tags] in the
  subtitles and no line naming the hero. The order is the Hand of Heaven's
  death line, talk_open, talk_house, then the choice.
  - Spare: thieves, tired, fire, girl (girl_found once Talitha's floor was
    played), go. He walks into the fog. Flags gideon_spared and gideon_beaten,
    Humanity +6.
  - Finish: the finish line, and he dies. Flags gideon_finished and
    gideon_beaten, Blood +6.
  - The old narrator lines are gone.
- Drops: GideonDrops.drop(main, at) is called exactly once, at the pick, guarded.
  This build has no gideon_drops.gd yet, so the captures show no drops. W3's
  branch brings it.

## Tests (`--only=gideon,story[,death_talk]`, Godot 4.7.2 headless, PC under heavy RAM load)

| run | code | suites | ok | FAIL | script / parse errors |
|---|---|---|---|---|---|
| t1 | 596f7378 (pushed) | gideon, story, death_talk | 525 | 11 | 0 |
| t2 | + the kneel fix (5d8e21b5) | gideon, story, death_talk | 535 | 3 | 0 |
| t3 | 6b7521dc (the walk back to the stone) | gideon, story | 508 | 1 | 0 |

Every story check of mine passes in t3. These include:
- "beaten 2.9 m off his stone, he walks back to it (gideon_hoh_walk)"
- "on his knees at his stone (0.00 m off it, 0.00 rad off prayer_facing): his death clip, held where his knees land"
- "his own death line while he goes back; the talk waits until he is down (["death_hoh"])"
- spared and finished, with their flags, Blood and Humanity
- the drops called once
- the death rule, both "hall" and "in_place"

No "back on his knees" fallback fired in any run or take.

The captures give no XP for the Hand of Heaven's kill (the take sets no_rewards on him). The hero's level-up flash is not this fight's, so it stays out of his fall. No game code changed for this.

Steady and pre-existing (not this branch): death_talk "every mob, Guardian, Behemoth and the traps have their own line" fails
on **mob_wk** (the Whole Knight's body def in mobs.json has no wake line).

Flaky under load. They fail in one run and pass in another, on the same code:

| check | t1 | t2 | t3 | its wait |
|---|---|---|---|---|
| death_talk: you wake in the Hall to the King: your first death | FAIL | ok | (not run) | `_until(in_hub and dialog open, 10.0)` after Rise again (the Hall's load) |
| death_talk: Morgrim has nothing new to say | FAIL | ok | (not run) | `_idle(2)`; follows the late wake dialog above |
| death_talk: once each keeper has spoken, the usual greetings | FAIL | ok | (not run) | `_idle(2)`; same |
| death_talk: Lilith remembers killing you | FAIL ("Welcome back, Ajvar!" = wake_first's first line still up) | ok | (not run) | `_until(back down, 10.0)`; same |
| story_talitha: a blow that would kill: she faints instead | FAIL | ok | ok | `_frames(4)` |
| story_talitha: a held wall opens again | FAIL | ok | ok | `_frames(2)` |
| story_talitha: what hunted her loses her | ok | FAIL | ok | none: 25 `_senses(p, 0.1)` ticks after hide_in, on the live mob |
| story_talitha: hidden, her heart slows fast | ok | FAIL (5.6/s) | ok | none: the same ticks |
| vfx_gideon: the oath's sword turn is seen whole in game (k28c) | FAIL | ok | ok | clip-time sampling over real frames |
| vfx_gideon: Dawn Arc's light follows his blade | FAIL | ok | ok | same |
| gideon_transition: back with him, charged whenever it shows in his hand | FAIL | ok | ok | same |
| gideon_hoh_loco: the aura follows his feet | FAIL | ok | ok | same |
| Gideon Sun Brand: 4 broad light blades, the hero on the line is struck | ok | ok | FAIL (140 -> 140: rays there, no hit) | `_frames(int(60 * windup) + 6)`, then one HP read |

Also seen, and not this branch's: `get_meta("ghoh_aura", null)` in
gideon_holy_aura.gd:71 prints an ERROR when the key is missing. In Godot 4 a null
default counts as no default.

## Known limits

- A Gideon outside the story fight (a dev spawn, guardian_fight, an Infinite
  named event) still handles a hero death twice, his restart and the Hall.
  This predates my branch.
- Co-op: a teammate's death in the in_place rule is forwarded to GideonFight.
  The revive on host copies is the same limit as WkFight's.
- The stand-in field (gideon_field_stand_in) stays as a guarded fallback, used
  only if W1's field files are missing.
- Spared, he walks off with his hammer and shield back in hand: the walk clip
  keys the hand slots.
- The blood pool stays where the blow landed, not at the stone.
