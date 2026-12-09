# Aria Nightshade, the Beguiling: her own look, voice and sound (Guardian package)

Code: tripo-rigs-aria @ 93ab2c4 (round 4 on 191bc6e) (on her clips B3, 6fcc610). Effects: scripts/combat/aria_fx.gd (class AriaFx), hooks in
scripts/enemies/aria.gd, effect sources vfx/src/_aria.py + VFX_Aria_*.py (8), data/mobs.json "fx" on her 8 moves.
ARIA_FX=0 (or the Classic look) draws her old look: every BEFORE take below is that.

## Her colour: nightshade rose

A seductive rose-magenta, hue about 330-335 degrees: a soft rose at its brightest (never white: max channel 219 in
the effects, CORE 0.86/0.58/0.74 in the meshes), magenta-rose in its body (ROSE 0.67/0.24/0.46), a deep wine at
its edge and in its smoke (WINE 0.24/0.035/0.14; RIM 58/9/34 in the effects). Round 4: every effect has a light-rose
core over a deep-wine edge so it stands off the pink-lit floor at zoom 8 (tested: no channel over 0.86, green lowest).

Why: it is the colour of a kiss and of a lure, the rose her kisses always flew in (aria.gd ROSE), deepened. It is apart
from every other Guardian's: Lilith's green, Lazarus's soul-blue and lazarus_chained's chain-teal are on the far side
of the wheel; Evelyn's violet is a cooler, bluer purple (about 275 degrees); Malakar's crimson is a dark blood red
(about 355-0 degrees) and reads as a wound where hers is pinker and lighter; Ravus is colourless ash, Isaac gold,
Evelyn Judged bronze. Her green channel is always her lowest, so it never turns olive or grey on the warm floors.
No light anywhere: every effect is blended or dim, nothing lights her body, no Light3D is added (test).

## Per move

| move | effect (her look) | casting part | sounds (from her clips) |
|---|---|---|---|
| kiss (aria_kiss) | rose Charge on her right hand in the wind-up; 5 rose kiss wisps (VFX_Aria_Kiss) leave her right hand and slide onto their homing paths within 0.15 s; each kiss that lands leaves a real extruded rose heart hanging over the hero (up to 6, for heartbreak's memory) | right hand (lips) | kiss:cast gd_aria_kiss (soft kiss + shimmer), her kiss shout |
| charm (charm) | Charge on both hands; rose torus rings drawn in to her chest; VFX_Aria_Whirl at her feet (soft rose ring, rose wind swirl, motes drawn in) | both hands | charm:cast / charm:hit gd_aria_charm (low sweet chime) |
| mirror (mirror) | rose Veil off both wing hands; VFX_Aria_Bloom where she was, where she steps out and under each illusion; each illusion is her own body and clips washed rose, a rose torus ring at its feet; broken at one blow: rose smoke + bloom | both wings | cloth gd_wing_flap, mirror:hit gd_aria_mirror (glassy shimmer) |
| tail lash (aria_tail) | Charge on the tail's spade; rose trail on the spade; a rose crescent along the lash; VFX_Aria_Hit (rose star, sparks) on the hero's chest | tail spade | tail:whoosh gd_whoosh_tail, tail:hit tail crack, grunt |
| wing gust (aria_gust) | Veil off both wing hands; 7 wind streaks (VFX_Aria_Gust: light-rose core over a deep-wine streak) fanned across the cone from her feet toward the hero, held to about +1.3 s, rose dust blown before them; Hit on the hero | both wings | cloth gd_wing_flap, gust:hit gd_aria_gust (rush of air), grunt |
| claw rakes (aria_claws) | Charge on her right hand; rose trails on both claws; each rake leaves 3 rose claw-rake marks (own shader) and a Hit on the hero | right hand, then left hand | whoosh gd_whoosh_claw before EACH rake (the left rake's is new: set by time, 0.817 s), claws:hit gd_claw_rake x2, grunts |
| masquerade (aria_masquerade) | a large rose Charge and wine-rose smoke on her masking (left) hand through the wind-up, two rose flashes on it, then smoke off both hands; blooms and illusions as mirror | left hand, then both hands | masquerade:cast gd_wing_flap, masquerade:hit gd_aria_mirror |
| heartbreak (aria_heartbreak) | Charge on her right hand; every heart over the hero cracks into two halves that fall; the hearts burst into 6-14 rose shards flung out and falling; VFX_Aria_Impact (wine ring under a rose ring, both growing, star, sparks) at the circle, Hit at the hero's chest if any hearts broke; her own fading wine-rose scorch (~3 s) | right hand | heartbreak:hit gd_aria_heartbreak (heartbeat cut off by a crack) |
| death | dense wine-rose Veil smoke off her hips, chest, head, arms and wings for 1.5 s; dim rose death sparks and a dim wine-rose flash (0.3/0.1/0.21: tints, never washes the floor pale) | hips, chest, wings | voice death / last breath, death:floor/knee_r gd_wing_fold, the light kit's fall |

All telegraphs opt into FloorClip (they stop at walls). No Light3D anywhere (tested); her body is opaque and never self-lit; her stock hit flash stays (she is opaque: no x-ray).

## Sound

Voice: her recorded takes (builds_mccams 640d274, audio_req/aria_voice_out) through voice_fx "aria" (pitch 1.04, chorus, echo): 27 shouts (3 per move and her enrage, data/mobs.json "shouts") and 14 efforts. Picks (rule: length inside its seconds, not clipped, loudest; no candidate clipped): grunt_1 c2, grunt_2 c2, grunt_3 c0, grunt_4 c2 (all three over 0.9 s: shortest kept, cut to 0.72 s), hurt_1 c0, hurt_2 c0, hurt_3 c2, roar_1 c1, roar_2 c1, breath_1 c2, breath_2 c2, death_1 c2, death_2 c1, last_breath c2.

Foley (stand-ins from tools/derive_guardian_foley.py, 27 wavs): light quick boots, claw swipe and flesh rake, tail whip-crack, leathery wing beat and fold, kiss, charm chime, mirror shimmer, gust rush, heartbreak. Kits: light + voice. A bare "hit" and "cast" are silent (their move's own entry carries the sound).

Illusions: they play her own clips, so they also fired her clip foley and voice (doubled steps and grunts). Now an illusion sounds her clips' foley 14 dB quieter and never in her voice (ClipEvents.gain_db / no_voice, tested).

## Rounds

- Round 1 (previous worker): her effects recoloured from Ravus's Fable-fixed set; illusions made her own body.
- Round 2: at zoom 8 her effects read near-black (Ravus's ash backing): Hit/Impact dark backing 210 -> 90 alpha and wine, bloom glow raised to rose, Bloom/Impact rings and dust rose, Veil wine smoke lifted, Whirl's black ring and dark swirl made rose, gust streaks brightened (Blend, never Add), death light dimmed to wine-rose (it washed the floor cream), left-rake whoosh added, illusion foley quietened.
- Round 3 (final takes): gust streaks widened (7 m) so the wind reads along the cone.
- Round 4 (contrast): every effect re-layered as a light-rose core over a deep-wine edge (Blend layers, never Add-white):
  - kiss: a deep-wine trail and wine edge under each bolt, a light-rose core at the head;
  - Hit / Impact: they read as a small dot in game; now about 1.7x larger and held longer, with a wine backing, the rings growing by size_curve (wine ring under a rose ring);
  - Bloom (mirror, masquerade): its rings and star 1.5x larger, wine petals under rose petals; masquerade blooms 1.45x mirror's plus an Impact at each copy; illusions get a soft fading rose rim;
  - tail: three rose bursts along the crescent edge; claws: a wine gouge under each light rake line;
  - gust: 7 streaks (was 3) fanned across the cone, wine under light rose, held to about +1.3 s (about 0.5 s longer), wing smoke at 0.9;
  - masquerade: the masking (left) hand gets a large Charge (5.5x), wine-rose smoke and two rose flashes through the wind-up;
  - heartbreak: hearts bigger, with a wine outline, turning to and fro (never edge-on); they burst into rose shards; Impact 1.3-2.0x;
  - death: the smoke off her body is fuller (head and both arms added, sizes ~1.7x, fed 1.5 s);
  - charm Whirl and Charge: wine ring and glow under rose.
- Staging (takes only, no gameplay change): STAGE=1 runs two kiss casts from 8 m at a standing hero right before heartbreak, and `--memory=120` holds her heartbreak memory for the take (her hearts are kept by the wall clock, and a --write-movie take runs several times slower than real time, so 10 s of memory lapsed in about 2 s of take time). Now the hung hearts and their crack are on screen.

## Independent review (information only; the final judge is by eye at zoom 8)

A fresh vfx-review subagent with no authoring context scored the final floor 1 zoom 8 sheets (review_scores.json; round 3's is
review_scores_r3.json), out of 27 (9 criteria x 3). Mean 14.0 -> 18.3 (death newly scored). Six of nine ship.

| effect | r3 | r4 | verdict | its note (r4) |
|---|---|---|---|---|
| kiss | 17 | 18 | ship | some bolts overshoot the hero at +1.0-1.3 s (the bolts' flight, not the effect) |
| charm | 19 | 18 | revise | tail: the disc is still full at +1.8 s; collapse it inward while fading from about 1.5 s |
| mirror | 13 | 18 | revise | motion: copies appear on flat discs with no particles; add a shard/sparkle burst rising from each bloom |
| tail | 15 | 19 | ship | the crescent only fades; erode its trailing end first |
| gust | 11 | 14 | revise | shape change: straight, still streaks read as rays, not wind; curved streaks travelling out through the cone |
| claws | 16 | 21 | ship | no single brightest rake; make the second the peak |
| masquerade | 11 | 19 | ship | the hand flare is visible but small; grow it into a mask-shaped veil across her face |
| heartbreak | 10 | 19 | ship | at a wall edge the burst disc spills onto the void |
| death | - | 19 | ship | her first smoke burst is small next to the shared Guardian death props |

Still at revise: gust (its streaks are stretched billboards that grow and fade in place; reading as moving wind needs a
travelling or curved streak, more than a quick tune), charm (its disc's fade-out) and mirror (particles at the copies'
blooms). The reviewer also notes the shared Guardian death prop's yellow/magenta rings paint across the void past a
wall (not hers).

## Kiss hit rate (real game, report only: nothing changed)

The kiss is the stock "pages" fan (5 homing bolts). The kiss_hits scenario (main.gd, `--scenario=kiss_hits --shot=...`)
casts it 15 times per cell against the real hero moving at his move speed: 180 bolts, **91 hit (51%)**.

| range | still | strafe | toward | away |
|---|---|---|---|---|
| 5 m | 3/15 | 0/15 | 9/15 | 15/15 |
| 8 m | 9/15 | 0/15 | 3/15 | 15/15 |
| 11 m | 9/15 | 10/15 | 3/15 | 15/15 |

Every miss flies at 2.4 m, 0.5-0.9 m from his centre: over his head (his capsule is 0-2.2 m). The bolts start at
y = 2.4 m because first_guardian.gd adds +1.2 and Projectile.create adds another +1.2 (Lilith's and Isaac's "pages" share it).
What-if only (`--kiss_y=1.4`, not shipped): 116/180 (64%), toward at 5 m 15/15. A gameplay decision for the manager.

## Accepted minor

- Gust, charm and mirror at revise (above).
- Hearts are kept by the wall clock (Time ticks), so a pause also eats into heartbreak's 10 s memory; the takes stage it with `--memory`.
- Illusion foley: kept, 14 dB under hers and with no voice; judged by design and test, not by a listening pass.
- Her foley is derived stand-ins until her own is recorded (audio_req/aria_voice.json "gaps").

Her run (clips B3): the trailing wing finger that read as a pole is fixed; before/after still at the game camera:
[../../aria_ownrig/clipsB3/ingame/ingame_run_B2_vs_B3_zoom8.jpg](../../aria_ownrig/clipsB3/ingame/ingame_run_B2_vs_B3_zoom8.jpg)

## Files

Recorded 2026-12-09 at seed 11; BEFORE = ARIA_FX=0 (her old look), AFTER = her round-4 look, staged (STAGE=1: two kisses land before heartbreak).

- `aria_before_after_phone.mp4` (14.8 MB, with sound): each move before then after, floor 1 then floor 7, zoom 8.
- `aria_showcase.mp4` (5.8 MB, with sound): floor 7 zoom 8, hero hidden except for kiss and heartbreak, opening on her alone, every move, the hearts hung then cracked, her death; `aria_showcase_contact.jpg` its contact sheet.
- `clips/aria_<move>_<floor>_<zoom>.mp4`: per-move before|after side by side (the after take's sound), floor1_zoom8, floor7_zoom12, floor7_zoom8 (24 clips).
- `aria_heartbreak_hearts_hung_z5.jpg`: in game, zoom 5 mid close-up, heartbreak +0.3 s with the hearts hung over the hero.
- `aria_gust_sheet_before_after_f1z8.jpg`, `aria_heartbreak_sheet_r3_r4_f1z8.jpg`: at the game camera, round 3 (top) and round 4 (bottom).
- `review_scores.json` (round 4), `review_scores_r3.json` (round 3): the independent reviews.
