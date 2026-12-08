# Lilith the Cursed: her own attack effects (branch vfx-lilith)

Green witchfire, her own colour (Isaac is gold, Evelyn violet): pale green-white at the hottest
(236,255,214), poison green (112,236,72), venom (60,172,42), cooling to dark ash (24,30,20) and ash
smoke. 14 Effekseer effects (`VFX_Lilith_*`), all depth-tested 3D, none adds a light, nothing glows on
her body. Fallback: with `LILITH_FX=0`, without the Effekseer runtime, or in the Classic look her old
effects are drawn (tested). Only `"fx"` keys were added to mobs.json; no gameplay value changed.
Her staff and book are 0 % metal, so no per-prop metallic was needed; she never leaps, so no landing
scorch (each impact's own necrotic scorch fades by itself).

## Effects (in-game, judged from the game camera)

Scores: a fresh reviewer on in-game sheets (information only; 27 = 9 criteria x 3). Final judge: by eye.

| move | starts at | look | score |
|---|---|---|---|
| twigs "Thorns for you!" | witchfire gathers and flares on the staff head; thorns leave from the game's bolt muzzle (her casting hand) | five burning thorn twigs in green fire, green burst where they land | 16 |
| pages | flare on her book | torn pages in green flame drift after the hero, burst in witchfire | 14 |
| charms | lobbed from the staff head | bone charm smoulders on each mark with a turning sigil, bursts in tall green fire at its fuse | 17 |
| pyre | lobbed from the staff head | pale flash round a green band, a wall of witchfire tongues over a necrotic scorch, then burns on ~3 s with embers and ash | 21 |
| ashstep | her feet, both places | dark ash and green witchfire ring where she goes and where she comes out | 17 |
| brew | clots flung from her book | green splash crown and droplets, then a glossy green pool with rising bubbles and fumes, ~4 s | 17 |
| skycurse | witchfire on the staff head; clots fall from the sky | burning clots trailing green fire fall onto every circle, green fireball, cracks and ring, fading scorch | 19 |
| book | flare on her book; the grimoire hovers over her | grimoire aura (green fire, glyphs) for its 9 s hold, shoots burning pages | 13 |

Rounds: 1 (all effects), 2 (pyre burns on harder; brew pool brighter with bigger bubbles, splash and
fumes; falling clots and their impact larger), 3 (the falling clot: a soft dark ash core instead of a
hard black shard).

## What is here

- `clips/lilith_<move>_floor1_zoom8.mp4`, `..._floor7_zoom12.mp4`: before (old look, left) | after (right),
  in-game, with sound. All from the full fight takes at the normal gap.
- `lilith_before_after_phone.mp4`: every move before then after, floor 1 zoom 8, with sound.
- `review_scores.json`: the reviewer's scores, worst criterion and suggested fix per effect.
- `showcase/`: the showcase re-recorded with her new look, camera on her, hero hidden.

## Seen in game / accepted minors

- Skycurse (fixed after the coordinator's check): with the hero near her, a circle that fell inside her
  3 m safe ring + its radius was dropped, and the first circle (on the hero) was retried again and
  again, so the move laid 0 of 12 circles at a normal fight distance. Now such a circle is laid again
  round the hero outside the ring (8 tries), else on the nearest spot outside the ring on the line from
  her through the hero. Count (12), damage, timing and the ring are unchanged. Test: with the hero 3 m
  and 4 m from her, 5 casts each, every cast lays all 12 circles and none inside the ring. Clips and the
  showcase are now taken at the normal gap (no --gap).
- Bolt origin: her thorns' look now starts at her staff head and her pages' at her book, and runs onto
  the shot's own path in 0.14 s. The shot itself (spawn, speed, damage, aim, where it hits) is the
  game's: the staff head is about 1.6 m from the game's bolt spawn and some 1.4 m above the flight
  height, so moving the hit sphere there would make the thorns fly over the hero. Test: the look starts
  within 0.15 m of the staff head / book and ends on the shot. The grimoire's (book move) pages already
  leave from the hovering grimoire, where their flare is.
- Reviewer notes left open (round limit reached): pages and book shots read as glowing cards more
  than burning pages; the hovering grimoire is small at zoom 8; charms burst has little residue;
  ashstep's departure puff peaks a little after she is gone.

## Showcase

`showcase/lilith_showcase.mp4` (14.7 MB, 60 fps, with sound; the first 1.9 s with the HUD and the not-yet-hidden hero are trimmed): floor 1, zoom 8, `--hide_hero=1 --clear=1`, camera on her, every move then her death, her new look. `showcase/lilith_showcase_sheet.jpg`:
two frames per move. The earlier round2 showcase (lilith_ownrig2) shows her old look.

## Shared fixes (branch vfx-lilith)

- Wall-stun debris: spawned 0.45 m out from the struck wall face and thrown 45 deg off it (35 deg
  spread), for every charger (Enemy._wall_stunned) and the Behemoth. Test: wall_debris.
- spring_jumps knockback and the harpy wing test: stepped by hand at a fixed 1/60 from a known phase;
  the springs ignore zero-delta re-pose passes (the real cause of the 1.42 m fling). Same thresholds;
  passed 5/5 runs, 2 of them under a CPU-heavy ffmpeg encode (knockback 0.073 m every run).
