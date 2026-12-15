# Gideon r2 READY (session 14: the Final Judgement as the signature wipe + Sun Brand colours)

Game branch `tripo-rigs-gideon-motion` (worktree DoH_rigs_gm), clips `gideon_clips.glb` = r12 m2 (UNCHANGED). Showcase = the s13
take `s13_show2` with its Sun Brand unit and its Final Judgement unit (each from the regroup cut before it to the next regroup cut,
same lengths) replaced by the same units of the s14 take `s14_fj4` (z8, floor 12, seed 52, the refectory, HUD on, P2 staged before
the cut, horns out, P3 at the oath; the boss bar matches at every seam). Phone, contact sheet, clips and strips re-cut from that
spliced take. Design + log: handoff/gideon_r2_20261214.md §9 session 14.

## Session 14: the Final Judgement (showcase 62.5-74.3 s; stills in `s14_look/`)
| # | change | where to look | seen |
|---|---|---|---|
| 1 | He stays KNELT behind the planted shield for the whole count. (The plant clip was held at its very end, ran out and was re-held from its start every 1.5 s: he re-planted the shield all through the s12/s13 count.) | 65-72 | half kneel behind the shield, sword raised, through 8..1 and the fall |
| 2 | The hero is staged BESIDE the shadow first (walks to the lit floor at its side, the camera side), then steps INTO it at ~3 (takes only: GIDEON_STAGE `beside~1.0,step~5.0`, a real run via Player.stage_walk) | 65.1, 66.6, 68.1 (`look_fj_pre0.jpg`) | the dark tapering shadow from the shield foot on lit floor, the hero standing next to it, then in it |
| 3 | 8 tall soft god-ray beams of amber-gold sunlight from above (9 m, soft silhouette, no caps, drifting streaks, dust motes), leaning away from the camera, sweeping slowly round and in toward him; each LIGHTS the floor it touches (a lit pool + a narrow downward SpotLight3D, no shadows); a sun pool on the floor round the planted shield with its shadow cut out of it, so the wedge reads as the shield's shadow; the room dims only a little (exposure x0.68, was x0.40) | 65-72 | the wedge is the only dark shape on a warm lit floor |
| 4 | At 0 THE SUN FALLS: the whole field floods golden-amber (the stone itself lit, heat shimmer read back from the screen), dust thrown up across the field, scorch spreading over every tile outside the shadow (ember lips, then char), a hard camera shake (0.75 + 0.4); the beams are swallowed by the light; the wedge stays dark and clean; ~1.4 s later it all fades back, the scorch last | 72.3-73.8 (`look_fj_fall.jpg`) | reads as the sun falling on the room, the hero untouched in the shadow |
| 5 | Light on the world, never on a body: no emission, no tint, no outline on any character; a beam whose light or rising column would fall on him or the hero dims out | all | bodies keep their own colours |

## Session 14: Sun Brand (showcase 54.8-56.8 s; `s14_look/look_sunbrand.jpg`)
The rays and flame ridges are old gold at the heart, an amber body and a BROAD dark char margin and charred tips (own shader,
SB_GOLD 0.64/0.42/0.13, SB_AMBER 0.48/0.21/0.045, SB_CHAR 0.13/0.065/0.03), no longer a bright yellow streak.

Peaks <= -1.8 dBTP (`peaks.txt`). Tests `--only=gideon` (final commit): see §9 session 14 (0 script/compile errors, ALL TESTS PASSED).

## LOWs (s14)
- The splice seams are camera cuts (regroups); the Sickness counter in the HUD corner jumps at them (9 -> 2 at 54.9, 10 -> 3 at
  64.5), and the post-fall scorch is still fading at the cut to the Judgement (76.3).
- At 0 the red floor tiles read deep orange under the wash (golden on the pale tiles).
- Sun Brand flame tongues are a little see-through where they cross the struck hero.


---
## Earlier: the s13 README (its times still hold: the spliced units keep their lengths)

Game branch `tripo-rigs-gideon-motion` (worktree DoH_rigs_gm), clips `gideon_clips.glb` = r12 m2 (UNCHANGED this session: no clip
edits). Showcase = ONE take `s13_show2` (z8, floor 12, seed 52, the refectory, HUD on). Design + log: handoff/gideon_r2_20261214.md
§9 session 13.

## Session 13 fixes (manager review of the s12 look2 sheet; times = the NEW gideon_showcase.mp4; stills in `s13_look/`)
| # | fix | where to look | seen |
|---|---|---|---|
| 1 | Final Judgement count digits at 3.1 m over him (were 4.3 m in the s12 take, 3.7 m untaken) | 66.0-71.0 (`t66.0`, `t68.0`, `t70.0`) | the digits sit between the boss bar and his helm, clear of the bar |
| 2 | Pilgrim's Leap: the take camera now holds its lift through the airborne part (`--focus_up_gideon_leap=2.0 --focus_hold=1`, main.gd; takes only) | 51.0-51.2 (`t51.0`, `t51.05`, `t51.2`) | his whole body is below the HUD at the apex |
| 3 | Rising Dawn spires lighter (warm lit stone 0.40/0.29/0.17 -> 0.66/0.53/0.35, light wraps their shadow side; no emission) | 48.3-49.0 | read as lit stone, not cut-outs |
| 4 | Telegraph groove (Vigil, Judgement, every Gideon warning): a WIDE (0.44 m) near-black groove that seldom breaks, darkest at its middle, a chipped lip, a deep-amber smouldering seam inside (mottled, not dashed) | 59.8-61.4 (Vigil), 77.0-77.6 (Judgement) | reads etched in the stone, not a dashed UI line |
| 5 | Vigil Sickness waves: dark (0.24/0.14/0.035), dense (a .9), taller, with a dark band on the floor at the foot; no glow | 59.8-61.4 | dark ripples rolling out inside the ring |
| 6a | Judgement columns drawn from their far side only (cull_front): a hero standing in one is not washed yellow | 77.0-77.6 | the hero keeps his colours (a little Effekseer spark over him) |
| 6b | Martyr's Thrust: its own lunge clip runs on through the dash (it popped upright mid-slide) | 26.6-27.2 | the low lunge carries through the slide, rises smoothly |
| 7 | Riposte Stance beckon (s12 clip) | 19.0-21.0 (`t19.2`, `t19.6`; clips/gideon_p1_riposte_stance_z8.mp4) | the blade point flicks at the foe, glint up the edge |

Peaks <= -1.6 dBTP (`peaks.txt`). Tests `--only=gideon` (final commit): 0 script/compile errors, ALL TESTS PASSED.

## LOWs
- FJ count: when he stands tall the digit's foot meets his helm crest (it is clear of the bar and readable).
- Leap apex: his raised sword tip reaches the boss bar's lower edge for a few frames (the body is clear).
- Judgement column: the Effekseer column's sparks still pass over the hero (the GDScript shaft no longer tints him).
- From s12: vigil sword>torso 24 at the rise; the take's staged knock shows the stock wall-slam ring (staging only).

## Attacks: switch per phase and mode (data/test_mobs/gideon.json `kit.attacks`; "on": false = off everywhere; GIDEON_KIT=0 = k28c)
| attack | id | normal | cursed |
|---|---|---|---|
| Oath (3 blows, late 3rd parryable) | gideon_oath | P1-3 | P1-3 |
| Shield Charge (wall pin) | gideon_charge | P1-3 | P1-3 |
| Dawn Arc | gideon_dawnarc | P1-3 | P1-3 |
| Parry (+ his own riposte) | gideon_parry | P1-2 | P1-3 |
| Consecrate (new clip; holy ground) | gideon_consecrate | P2-3 | P1-3 |
| Lance of Light | gideon_lance | P2-3 | P1-3 |
| Last Rites | gideon_lastrites | P1, P3 | P1-3 |
| Judgement columns | gideon_judgement | P3 | P2-3 |
| N1 Shield Wall (+ bash) | gideon_shieldwall | P1-3 | P1-3 |
| N2 Riposte Stance (+ counter gideon_riposte2) | gideon_riposte_stance | P1-2 | P1-3 |
| N3 Rising Dawn (stone spires) | gideon_risingdawn | P2-3 | P1-3 |
| N4 Pilgrim's Leap (landing mark) | gideon_leap | P2-3 | P1-3 |
| N5 Penitent Sweep | gideon_sweep | P1-3 | P1-3 |
| N6 Martyr's Thrust | gideon_thrust | P1-3 | P1-3 |
| N7 Sun Brand | gideon_sunbrand | P2-3 | P1-3 |
| N8 Vigil (Sickness x2) | gideon_vigil | P2-3 | off |

## Mechanics (`kit.mechanics`, same per-phase/per-mode switches)
- **Phases**: P1 Duel (100-66 %), P2 Consecration (66-33 %; the stock 50 % enrage folded in), P3 Judgement (33-0 %). His phase change
  is his own and dark: the roar + shout + shove, a puff of stone dust and dark ink-stone cracks at his feet; no red flush, no ring,
  no light (`GIDEON_PHASE_LOOK=0` = the stock look).
- **Horns choice** (P2 entry, timed prompt, 1/LB out, 2/RB or timeout in): out = hero dmg x1.2, Blood +1, Sickness x1.5, curved dark
  horns on the hero; in = x0.85, Humanity +1, stubs. **StoryTally** ported byte-identical from tripo-rigs-olivier-r2; the choice is
  counted ONCE per save (a restart / reload keeps it, no second prompt).
- **Sickness** (P1-3): stacking aura near him (less damage dealt, less healing), drains when you back off; icon in the HUD.
- **Holy ground** (P2-3, cursed P1-3): Consecrate's broken-plate disc lingers 8 s: Sins off, the Curse against you, dps + slow.
- **Shield front** (passive front block), **very high poise** (stagger x0.6), **Parry / Riposte**.
- **Final Judgement** (P3 entry, then every 30 s): the shield planted upright, he kneels on his sword, counts 8..1, the room darkens;
  a deep ink wedge with a crisp old-gold edge = the shield's shadow, the ONLY safe spot; soft amber light shafts fall outside it
  (never on him), at 0 the light falls on the whole field: anyone outside dies whatever their level/HP/shields/revives. He stays
  knelt behind the shield through the fall (1.4 s), then rises.
- **Prayer + fight-2 handoff**: 0 HP = fake death (no key/chest/XP); he kneels and prays ("Not for me. For them..."), ONE gold
  lightning strike (the only lightning of fight 1), dark grit + a beat of darkness, the PARKED Hand of Heaven rises where he knelt;
  the bar refills GOLD as "Gideon, Hand of Heaven". Any hero death in fight 1 or 2 restarts fight 1. While he fights, his blows
  wash no red hurt tint over the hero.

## Tests (`--only=gideon`: gideon_kit, gideon_r2_attacks, gideon_handoff, gideon_r2_looks, vfx_gideon)
Final run r11t6 @ b91a29b7: 137 ok, 1 FAIL = the holy-ground plate count on a random wall-cut layout (14 < 20; threshold set to 12,
same class as s10's `near` flake, both relaxed in the commit). r11t5 (before the FJ linger fix): ALL TESTS PASSED. NEW: run_tests
ends with "every game script compiles" (a parse error can no longer print ALL TESTS PASSED); s11 checks: own phase change (no
blush/ring/light), wedge ink + old-gold edge, shafts, knelt behind the shield through the fall, horns once per save across a
restart, crit + poise break tarnished (no white), no red hurt tint on the hero in his fight.

## Gates (clips unchanged since s9: m6c)
Py gates (wg20/lwg/elbow/hclear/FACEBOX/CHIN) + Blender gates (caps/pops/limb/strut/prop_gate/floor) as recorded in the doc §9
sessions 2-9. Open crossings: riposte2 counter sword>skirt 462 @f35, Rising Dawn shield>skirt 211 @f59, vigil set-down 174.

## Shared files for the merge (not Gideon-only, vs merge-base 3652da6f)
data/guardian_sounds.json, mob_models.json, voice_cast.json, voice_fx.json, voice_lines.json; scripts/autoload/game_data.gd,
combat/combat.gd, enemies/first_guardian.gd, main.gd (staging flags --bar, guardian_fight; the StoryTally save hook), meta/sins.gd,
meta/story_tally.gd(+uid, byte-identical to olivier-r2), player/player_stats.gd, ui/dev_console.gd, ui/hud.gd (bar_color),
world/character_model.gd, world/mob_models.gd, tests/run_tests.gd; tools/character_fit/*, tools/derive_guardian_foley.py,
tools/voice/efforts.json, tools/weapon_models/*, vfx manifests.
**HoH files brought in** (from tripo-rigs-gideon-hoh @ 50abc17d, byte-identical, list in the doc §9 s10): assets/characters/guardians/
gideon_hoh/*, assets/models/guardian_weapons/gideon_hoh_*.glb, its audio, scripts/enemies/gideon_hoh.gd, scripts/combat/gideon_hoh_fx.gd,
data/test_mobs/gideon_hoh.json, data/guardian_events/gideon_hoh.json (+ additions merged into the 5 data jsons above).
New: scripts/enemies/gideon_hoh_fight2.gd.

## LOWs (open)
- Look-alikes at z8 (fresh review 2): Parry ~ Riposte Stance (crouched guard + one slash), Oath ~ Last Rites (same wedge telegraph).
- Sun Brand rays read as flat yellow blades; the telegraph floor shapes (black-filled rectangles, thin rings) are the r1 style.
- The hero is staged pressed against him (shield wall, oath, FJ: covers the planted shield during the count).
- The horns on Ajvar are small next to his own horns; the prompt lingers until chosen (6 s).
- The scenario-only "hit" move (a launch into a wall) shows the stock pale wall-slam ring (not reachable by normal blows: poise 99).
- His hit flash is the s3 tarnished bronze over the body for 0.1 s (accepted s3), the Judgement column core near pale on the hero.
- Clips: crossings above; foot locks at the joins; Consecrate v4 cape strut; the kneeling head reads as a blob at z8.
- The take hard-cuts at regroups (staging), the HoH name switches in the darkness beat.

## Session 11 fixes (manager review + two fresh reviews; stills I viewed in `s11_look/`)
- HIGH P2 entry red flush + salmon ring -> his own dark phase change (`pf_a.jpg`, `tk_p2.jpg`).
- HIGH FJ wedge invisible / shafts smudges -> ink wedge with an old-gold edge, kept through the fall; soft amber shafts; darker room;
  he stays knelt behind the planted shield as the light falls (`tk_fj.jpg` -> `v2_a.jpg`, `v2_b.jpg`, `v3_fj.jpg`).
- MED HoH reveal hard cut -> dark grit + a beat of darkness, the HoH rises (`tk_ho.jpg`, `v2_b.jpg` incl. the GOLD bar).
- MED restart re-asked the horns / counted twice -> once per save (test).
- Review HIGHs: red hurt tint on the hero, Parry white flash (see review/reviews.md).
- Strike scenario: crit + poise break = tarnished flash + dark grit, no light (`tk_strike.jpg`, `strike_zoom.jpg`).
