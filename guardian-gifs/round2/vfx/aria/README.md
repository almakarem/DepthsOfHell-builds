# Aria Nightshade, the Beguiling: her own look, voice and sound (Guardian package)

Code: tripo-rigs-aria @ 191bc6e (on her clips B3, 6fcc610). Effects: scripts/combat/aria_fx.gd (class AriaFx), hooks in
scripts/enemies/aria.gd, effect sources vfx/src/_aria.py + VFX_Aria_*.py (8), data/mobs.json "fx" on her 8 moves.
ARIA_FX=0 (or the Classic look) draws her old look: every BEFORE take below is that.

## Her colour: nightshade rose

A seductive rose-magenta, hue about 330-335 degrees: a soft rose at its brightest (never white: max channel 219 in
the effects, CORE 0.81/0.48/0.64 in the meshes), magenta-rose in its body (ROSE 0.67/0.24/0.46), wine-plum in its
smoke and at its rim (WINE 0.33/0.08/0.22).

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
| wing gust (aria_gust) | Veil off both wing hands; 3 rose wind streaks (VFX_Aria_Gust) run out along the cone from her feet toward the hero, rose dust blown before them; Hit on the hero | both wings | cloth gd_wing_flap, gust:hit gd_aria_gust (rush of air), grunt |
| claw rakes (aria_claws) | Charge on her right hand; rose trails on both claws; each rake leaves 3 rose claw-rake marks (own shader) and a Hit on the hero | right hand, then left hand | whoosh gd_whoosh_claw before EACH rake (the left rake's is new: set by time, 0.817 s), claws:hit gd_claw_rake x2, grunts |
| masquerade (aria_masquerade) | Charge on her left hand then both hands; blooms and illusions as mirror | left hand, then both hands | masquerade:cast gd_wing_flap, masquerade:hit gd_aria_mirror |
| heartbreak (aria_heartbreak) | Charge on her right hand; every heart over the hero cracks into two halves that fall; VFX_Aria_Impact (rose ring, star, sparks) at the circle, Hit at the hero's chest if any hearts broke; her own fading wine-rose scorch (~3 s) | right hand | heartbreak:hit gd_aria_heartbreak (heartbeat cut off by a crack) |
| death | rose Veil smoke off her hips, chest and wings; dim rose death sparks and a dim wine-rose flash (0.3/0.1/0.21: tints, never washes the floor pale) | hips, chest, wings | voice death / last breath, death:floor/knee_r gd_wing_fold, the light kit's fall |

All telegraphs opt into FloorClip (they stop at walls). No Light3D anywhere (tested); her body is opaque and never self-lit; her stock hit flash stays (she is opaque: no x-ray).

## Sound

Voice: her recorded takes (builds_mccams 640d274, audio_req/aria_voice_out) through voice_fx "aria" (pitch 1.04, chorus, echo): 27 shouts (3 per move and her enrage, data/mobs.json "shouts") and 14 efforts. Picks (rule: length inside its seconds, not clipped, loudest; no candidate clipped): grunt_1 c2, grunt_2 c2, grunt_3 c0, grunt_4 c2 (all three over 0.9 s: shortest kept, cut to 0.72 s), hurt_1 c0, hurt_2 c0, hurt_3 c2, roar_1 c1, roar_2 c1, breath_1 c2, breath_2 c2, death_1 c2, death_2 c1, last_breath c2.

Foley (stand-ins from tools/derive_guardian_foley.py, 27 wavs): light quick boots, claw swipe and flesh rake, tail whip-crack, leathery wing beat and fold, kiss, charm chime, mirror shimmer, gust rush, heartbreak. Kits: light + voice. A bare "hit" and "cast" are silent (their move's own entry carries the sound).

Illusions: they play her own clips, so they also fired her clip foley and voice (doubled steps and grunts). Now an illusion sounds her clips' foley 14 dB quieter and never in her voice (ClipEvents.gain_db / no_voice, tested).

## Rounds

- Round 1 (previous worker): her effects recoloured from Ravus's Fable-fixed set; illusions made her own body.
- Round 2: at zoom 8 her effects read near-black (Ravus's ash backing): Hit/Impact dark backing 210 -> 90 alpha and wine, bloom glow raised to rose, Bloom/Impact rings and dust rose, Veil wine smoke lifted, Whirl's black ring and dark swirl made rose, gust streaks brightened (Blend, never Add), death light dimmed to wine-rose (it washed the floor cream), left-rake whoosh added, illusion foley quietened.
- Round 3 (final takes): gust streaks widened (7 m) so the wind reads along the cone; checked by eye: streaks run from her feet toward the hero, never white, no olive or grey, illusions read as her with rose rings.

## Independent review (information only; the final judge is by eye at zoom 8)

A fresh vfx-review subagent with no authoring context scored the final floor 1 zoom 8 sheets (review_scores.json),
out of 27 (9 criteria x 3). Mean 14.0. It found the colour right everywhere (rose-magenta, never white, olive or grey);
its common note is contrast: no light-rose core or deep-wine edge, so the effects sit soft on the pink-lit floor.
Round limit reached: its fixes are listed for the coordinator's zoom-8 check, not done.

| effect | score | verdict | its fix |
|---|---|---|---|
| kiss | 17 | revise | From +0.80s to +1.30s give each bolt head a small light-rose (not white) hot core sprite over the rose trail, and darken the trail's tail to deep wine, so the heads pop against the pink floor. |
| charm | 19 | revise | At +1.15-1.50s add a thin bright rose leading edge to each contracting ring (keep the soft wash behind it) so the inward draw is the brightest thing on screen. |
| mirror | 13 | revise | At +0.80-1.00s add a short rose petal/shimmer burst rising from each illusion's spawn point plus a brief rose rim tint on the illusion bodies that fades by +1.40s. |
| tail | 15 | revise | At +0.62-0.85s emit rose sparks/petals off the crescent's outer edge that fling fast then slow and drift down until ~+1.10s. |
| gust | 11 | revise | From +0.80s to +1.10s spawn 6-10 brighter rose wind streaks (stretched billboards, light-rose core, wine edges) running along the floor out through the cone, fast then slowing. |
| claws | 16 | revise | On each rake hit (+0.60s, +0.80s) widen the claw-mark streaks with a brighter rose core and a dark wine under-line, plus a 2-4 frame rose flash on the hero. |
| masquerade | 11 | revise | From +0.60s to +1.05s draw rose mist swirling into each illusion spot, then a single bright rose burst at +1.05s as they appear, bigger than mirror's to separate the two moves. |
| heartbreak | 10 | revise | At +0.85s fire an actual burst on the hero: rose heart-shard particles flying outward fast then slowing over ~0.4s, over a brief expanding rose ring on the floor. |

## Accepted minor

- **Hearts over the hero do not show in the takes.** The kiss fan (the stock "pages" homing bolts, the same in the old look)
  flies past the standing scripted hero, so no kiss lands within heartbreak's 10 s memory; heartbreak plays its "No hearts"
  form (rose ring, scorch). The hearts (real extruded heart meshes over the hero, one per landed kiss) and their crack into
  two falling halves are checked by the vfx_aria test, not by eye.
- Gust: the streaks read along the cone at +0.8 s but are gone by about +1.0 s.
- Death smoke (rose Veil off hips, chest, wings) is modest at zoom 8; the death flash only tints the floor.
- Illusion foley: kept, 14 dB under hers and with no voice (doubled steps and grunts otherwise); judged by design and test,
  not by a listening pass.
- Her foley is derived stand-ins until her own is recorded (audio_req/aria_voice.json "gaps").
- The reviewer's revise list above.

Her run (clips B3): the trailing wing finger that read as a pole is fixed; before/after still at the game camera:
[../../aria_ownrig/clipsB3/ingame/ingame_run_B2_vs_B3_zoom8.jpg](../../aria_ownrig/clipsB3/ingame/ingame_run_B2_vs_B3_zoom8.jpg)

## Files

Recorded 2026-12-09 at seed 11; BEFORE = ARIA_FX=0 (her old look), AFTER = her look at 191bc6e.

- `aria_before_after_phone.mp4` (17.5 MB, with sound): each move before then after, floor 1 then floor 7, zoom 8.
- `aria_showcase.mp4` (9.6 MB, with sound): floor 7 zoom 8, hero hidden, opening on her alone, every move and her death; `aria_showcase_contact.jpg` its contact sheet.
- `clips/aria_<move>_<floor>_<zoom>.mp4`: per-move before|after side by side (the after take's sound), floor1_zoom8, floor7_zoom12, floor7_zoom8 (24 clips).
- `aria_gust_sheet_before_after_f1z8.jpg`: the gust at the game camera, before (top) and after (bottom).
- `review_scores.json`: the independent review.
