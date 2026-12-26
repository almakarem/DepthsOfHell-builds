# Circle 5 story moments in the game, round 1

Circle 5's story moments as they play in the game: the Merchant's back room after Gressil, Talitha's drawing,
A Fallen Feather on 5-4, the holy shards' hiding places, the four sealed rooms and the Unwept.
Game work: branch `c5g-story` (from next-build c6e0c0fc, with circle-five 3fd79d89 merged in).
Commit: c5g-story 0b283bd6 (pushed).

## Renderer (every shot)

- **Renderer:** Forward+ on D3D12. Each shot's log says `D3D12 12_0 - Forward+ - Using Device #0: AMD - AMD Radeon RX 9070 XT`.
- **Settings:** 1920x1080, `--no-warmup`, seed 52. The shot scenario is `--scenario=fifth_story --id=<moment>`
  (`scripts/story/fifth_story_shots.gd`). `--lines=2.5` lets each dialog line go on by itself, as a reader would.
- **Memory:** run under the 5 GB memory cap; peak 3.1-3.5 GB per shot.
- **Sandbox:** APPDATA/LOCALAPPDATA in `E:/doh_work/c5/appdata/c5story/` (never AMSA's saves).

Round 1 was shot just before the no-render order (19:21Z); the shots that need a retake wait for the render
window (handoff/c5_status.md, "Waiting for the render window", c5story).

## What is in the game

1. **The back room after Gressil.** Once Gressil's fall is answered and his journal is read, Talitha's drawing comes up,
   then the Merchant's back room plays (BackRoom, an Interlude on its own set). She says "You took so long. Grandpa said
   you would come." Seen once per descent. If the journal is never picked up, it plays before Circle 5's end card,
   then Ruth's banns follow.
2. **The shut door.** If Glimpses 1-3 were missed, the hero only hears humming behind the shut door (voiced line
   `voice_c5_back_room_door`, the hum `story_c5_hum`). The door is remembered for the next descent.
3. **Talitha's drawing.** Papa at the table, two horns curling out of his hair. A sheet held up over the dark room,
   with a Close prompt (round 1's picture shows no prompt: it was hidden on keyboard; fixed, shows on retake).
4. **A Fallen Feather (Merchant quest 5).** A giant wing lies half sunk in the mud in 5-4's biggest quiet room,
   with one clean feather in it. The wing is solid; the hero and mobs walk round it.
   - While Ajvar pulls the feather out, the hymn stops (the choir loop, the singers and the Cantor's beat), then comes back.
   - The Merchant's voice slips right after the feather is handed in.
   - The wing stays on later visits, bare.
5. **Holy shards.** The seed picks 3 of 4 hiding places:
   - a shaft of light at the Signal Tower on 5-3;
   - the mouth of a drowned bell on 5-4;
   - a glowing Wrath Knight that drops it when killed;
   - under a boulder on 5-5's high ground, found when the boulder is pushed aside.
6. **The sealed rooms.**
   - braziers: Phlegyas' signal fires; they go out if not all lit in time, and can be lit again;
   - bells: three choir bells in a frame; near the door it hums the drowned hymn, which gives the order;
   - offering: an urn of clean water; it spills if Ajvar gets Stained while carrying it, and fills again where it stood;
   - escort: a soul sunk in the mud. One touch pulls it out, then it follows.
7. **The Unwept** sit sunk to the shoulders in the mud (Circle 5 only).
8. **Memory room:** Talitha's birth, with its torn page ("Little girl, get up."). Already in the game; checked here.

## Pictures

| file | what |
|---|---|
| 01_meeting.jpg | the back room meeting, 8 of 26 frames (1.25 s apart): the set, Talitha by the shelf, her line, the end |
| 02_door.jpg | the shut door instead (glimpses missed): the narration line |
| 03_drawing.jpg | Talitha's drawing over the dark room |
| 04_wing_game_camera.jpg | 5-4: the wing in the mud, its feather's prompt, game camera |
| 05_feather_pull.jpg | the pull, 6 frames 0.6 s apart (a mob walked in during the take; the shot tool clears again on retake) |
| 06_shards_tower_bell.jpg | the shard in the tower's shaft of light (5-3) and in the drowned bell's mouth (5-4) |
| 07_memory_birth.jpg | the memory room: Talitha's birth |

## Retake in the render window (round 2)

- the four sealed rooms: round 1 framed the middle of all the pieces, which lie all over the floor, so the camera
  looked at the void and came out black. The tool now frames the first piece beside the hero;
- the Wrath Knight and boulder shards: the framing did not show them;
- the Unwept: it sat behind the hero; it now sits to his side;
- the pull, with the room cleared again first; the drawing, to show its prompt.

## Tests

Headless, the c5 APPDATA sandbox: groups `fifth_circle_story`, `fifth_circle_story_floors`, `fifth_story_coop`
(`tests/fifth_story_tests.gd`). Run r5 on c5g-story 0b283bd6: headless import parse-clean, 76 checks ok, 0 FAIL,
ALL TESTS PASSED (peak 2.2 GB of 5). Among them: the back room after a later descent's Gressil fall, the co-op wing
sent through CoopStory (one wing per PC, solid, no prompt), and a teammate's copy of a drowned-bell shard.
Two independent Opus reviews; every high and medium finding is fixed.

## Open

- The Wrath Knight shard uses the director's stand-in (a tinted knight with a light) until c5mobs' WrathKnight
  `give_shard` is merged; the code calls it when it is there.
- On a teammate's PC the wing is solid and in the mud, but the clean feather itself is drawn only on the host.
