# Ravus the Vengeful Specter: his own attack effects, voice and foley (branch tripo-rigs-ravus)

Ghost-ash: the drained moon-pale light of a hanged man's ghost, near colourless on purpose (Isaac is gold, Evelyn
violet, Evelyn Judged bronze, Lilith green, Malakar crimson, Lazarus soul-blue, lazarus_chained chain-teal). Ink-black
grave-smoke (3,4,5 %) under ash-grey (128,140,158 at most in the 3D marks) with one thin pale edge (184,196,214); the
Effekseer layers peak at (140,143,148) and none at white. 8 Effekseer effects (`VFX_Ravus_*`, made from Lazarus's
and drained, then dimmed by hand in round 3) plus game meshes in `scripts/combat/ravus_fx.gd` (`RavusFx`): his cut's
crescent, his real three-strand hemp rope and nooses, his wanted poster, the rings of his wail, his own fading scorch.
All are real 3D and test the depth buffer; no Light3D; nothing on his body's materials (tested: his body is never
self-lit). Fallback: with `RAVUS_FX=0`, without the Effekseer runtime, or in the Classic look his old effects are drawn
(tested). Only `"fx"` keys were added to mobs.json; no gameplay value changed; his effects use their own random
numbers (tested). Code at 17145a1 (tripo-rigs-ravus; rig b12 89c3200) on top of the approved sabre arm (bake k7, e1741b2);
the Fable fixes below on top (2026-12-09). Every clip, the phone cut and the showcase were re-recorded 2026-12-09.

Props: ravus_sabre in data/mob_models.json "metallic": 0.62, "roughness": 0.24, "albedo": 1.7 (lighter, more specular
steel so the blade separates from his coat; no emission; see ../../ravus_ownrig/sabre_steel/).
Warnings: all his telegraphs opt into FloorClip (they stop at walls). Marks: his own fading scorch (ash rim round a
slate middle, at most 42 % opaque, gone by 3.2 s), never the stock lasting black mark.

## Fable re-check notes (fixed 2026-12-09, second and third pass; all AFTER takes, clips, phone cut and showcase re-recorded)

| note | what was done | evidence |
|---|---|---|
| his face showed through the see-through hat brim as a pale lavender mask, the largest light area on him | ravus.gd `_ghost_look`: his ghost body draws with a depth pre-pass (TRANSPARENCY_ALPHA_DEPTH_PRE_PASS), at spawn, at the phase's thin look (0.22) and when the phase ends, so his hat brim and coat hide what is behind them. Head and face albedo not touched (not needed). No emission. | face / coat p90 luminance (Rec601), mist floor 1 zoom 8 at 1.33 s of the clip: before 111 / 73, after 38 / 59. Showcase opening frame: before 94 / 71, after 25 / 32. His hand (about 80-140) is now the lightest part of him. `ravus_face_mist_before_after.png`, `../../ravus_ownrig/showcase/ravus_face_prepass_before_after.png`; in-game stills facing, 45 deg and side at zoom 8, idle and walk: `ravus_prepass_stills_np_pp.jpg` (top no pre-pass, bottom pre-pass; the room differs between the two runs). Test: every body surface draws with the pre-pass. |
| the wanted soul was weak | VFX_Ravus_Wisp: the soul, its wisp, heart and smoke stronger in value (Blend 190-214 grey-lavender at 245-255 alpha, slightly larger); still no glow, nothing Add | `ravus_wanted_soul_before_after.jpg` (floors 1 and 7, zoom 8) |
| yellow-gold sparks at his death | the stock Guardian death burst (MiniBoss._die: 50 gold sparks and a gold light flash) now takes its colours from `death_glow()`; Ravus returns ghost-ash (sparks 0.34,0.32,0.38, light 0.55,0.53,0.60) in his own look, the stock gold with RAVUS_FX=0 or Classic; every other Guardian unchanged | gold pixels at his death in the showcase (hero hidden): before 179, after 0. Tests: ash in his look, stock gold in Classic. |
| the x-ray look came back for a moment at his death (hat pale, skull and teeth through the hat, legs through the coat) | cause: the stock hit flash, an unshaded overlay (shaders/hit_flash.gdshader) put on every mesh; it draws every layer of his see-through body, so each flash (every blow, the killing blow) x-rayed him for its 0.1-0.25 s. Confirmed in game stills (flash held on, death pose and idle); his ash death light alone changes nothing visible. Ravus only (ravus.gd `_hit_flash`, each frame): his meshes and sabre drop the overlay, and the flash shows in his own pre-pass ghost material as a brief ash-tinted emission (as strong as the flash, off between flashes and on a frozen corpse). Other Guardians' flash unchanged. | `ravus_hit_flash_stills.jpg` (no flash; hit flash before: a white x-ray silhouette; after: his own body lightens; death-pose flash before / after); `../../ravus_ownrig/showcase/ravus_death_flash_before_after.jpg` (31.72-32.0 s). Tests: no overlay on him, the flash in his pre-pass material, unlit after. |
| the standing skeleton by the lantern on floor 7 | room dressing, not a mob or an NPC: one of the level's "bones" props (DungeonBuilder._add_prop, a Skeleton_Minion CharacterModel owned by the Level node, three along that wall). It is not in the "enemies" group, so --clear=all leaves it. It should lie in a death pose but stands; a level-dressing matter, not his, left. | take debug log (temporary, removed): the three Level-owned models at the same spots at every cut |

**How he reads now:** the pre-pass changes how he reads in every clip, not only from the front. He is one darker see-through figure (slate-navy, the floor faintly through him) instead of a lighter blue-violet figure with his inner layers (face, shirt, belt keys) glowing through the coat. Hence every AFTER take was re-recorded.

## Fable fix (independent final check returned FIX; code on tripo-rigs-ravus after 950be25)

Every AFTER take, per-move clip, the phone cut and the showcase were re-recorded on 2026-12-09 after these fixes
(rig b12, clips k7, seed 11). The BEFORE takes (RAVUS_FX=0) are the earlier ones (same rig and clips).
White below = pixels with all three channels >= 238 in the play area (HUD cut), floor 1 zoom 8, worst frame per move;
"prev" is the 950be25 AFTER take, "now" the new one. Scattered 1-7 px points are floor and steel glints (the BEFORE
take shows the same in moves with no effect of his there, e.g. gallows 6 px).

| # | finding | what was done | evidence |
|---|---|---|---|
| 1 | solid at spawn, see-through only after his first phase | ravus.gd `_build_body` -> `_ghost_look()`: his mobs.json alpha (0.55) from the moment he stands, the same tint his phase's end puts back (enemy.gd unchanged) | test vfx_ravus "see-through ghost (alpha 0.55) from the moment he stands"; showcase opening and every cut show the same see-through figure. Face check (in-game still, facing, walk): face p90 luminance 48 vs his hands 73 and coat 47: the face is not the brightest part, but it does read as a dim lavender-navy face under the now see-through hat brim (mean rgb 31,22,63). No emission added, body otherwise unchanged. |
| 2 | his guilty mark a flat pure-white ring pulsing every 0.7 s | `RavusFx.guilty` + `Mark`: one soft ash ring (0.58,0.50,0.62, shaded ink at its sides, torn ash along its round) on a shallow tube about 7 cm high (never a flat line edge-on), breathing slowly, following the hero while marked, fading after; radius cut by FloorClip's wall rays; not drawn while the hero is unseen (the showcase's hidden hero: no ring on empty floor). The poster's ring at the feet is the same Mark. Stock ring kept for RAVUS_FX=0 / Classic. | white px in phase: prev 2598, now 7 (scattered glints); wanted prev 2657, now 1. Tests: drawn, a 3D tube, dim (luminance 0.53), hidden with the hero, fades, comes back when marked again. |
| 3 | first-cut wedge: hip blob, flat straight-edged fan | the hip blob was the sabre-point Charge at 1.5x (its 1.2 m dark backing and glow disc while the sabre hung at his hip): Charge rebuilt small and dim (below, #5). The trail is now `RavusTrail`: Malakar's trail (tapered at both ends, cut on a jump, faded at the floor and edge-on) drawn blended, never added, in ash (0.50,0.46,0.54) over ink, torn into soft streaks along the stroke with feathered sides | cuts white px prev 223, now 1. Test: "his sabre's trail is his own feathered ribbon, blended". |
| 4 | pure-white star flares (cuts, noose and gallows landings, graves) | every star is `star()`: a Blend ghost-ash star (150,146,156), never Add; the stock `spark_burst` (its second layer is pure WHITE at emissive 2.2) replaced by one dim ash streak layer; blooms, ring decals, souls and the grave column dimmed | nooses white px prev 379, now 3; gallows prev 89, now 3. Test: every star is Blend and no Add layer of his reaches 135 (colour x emissive). |
| 5 | pale 0.4 m puff on the sabre's point, a black orb in the gallows | Charge: no dark backing, no grave-fire licks; a small ash smoke curl, a faint glow and dim specks, played at 0.8 (was 1.5). The black orb was the gallows souls' (Wisp) dark backing leaving the point: now a thin ink haze | gallows sheet: no puff, no orb (ravus_gallows clips). |
| 6 | olive-green cast (furrows, trails, grave dust, hand smoke, ropes) | the greys were neutral (and the dust texture warm-yellow) on warm magenta floors, so they read olive (more so after video chroma subsampling). Every Blend layer of his now has its texture's own tint divided out and its green a fifth under red, blue a tenth over (`_deolive` in vfx/src/_ravus.py); trail ash de-olived; rope hemp grey-brown (0.62,0.50,0.41) with a warm emission instead of the cold ash one | `ravus_olive_before_after.jpg` (phase furrow, nooses rope, mist grave dust; left the 950be25 AFTER take, right now) |
| 7 | wanted: a UI-icon poster, a barely visible soul | the poster is now the real model (ravus_wanted.glb, a torn sheet with depth), lit by the room, hung from its nail turned to the camera (never edge-on), swaying; the soul is drawn by value (Blend ash soul and heart, ash smoke trail, thin ink haze; no glow) over a slower flight (0.5 s) | wanted clips; test "his wanted poster is the real paper with depth, lit by the room" |
| 8 | showcase opened with no sabre for 6 frames | see the showcase README | |
| 9 | a skeleton mob in shot in the showcase | `--clear=all` (scripts/main.gd guardian_fight regroup): every other mob on the floor is freed at a cut, not only his summons | see the showcase README |
| 10 | per-move clips predated the death fix | all AFTER takes re-recorded (f1z8, f7z12, f7z8), 24 clips, phone cut and showcase rebuilt | clips dated 2026-12-09, death in every take is the grave-smoke |
| - | sabre front-right (coordinator decision) | option (c): lighter, more specular steel | ../../ravus_ownrig/sabre_steel/ |

Not changed: gmoves_c1.py, the clips glb and the rig.

## The chest orb (removed)
The round-2 wind-up on his chest (phase, count) and head (wail) was VFX_Ravus_Charge at 1.8x with a glow, a bone-white
flare and bright specks: a white orb sitting on him. The phase's burst off his chest was VFX_Ravus_Wisp played in
place (a soul glow with a white heart): a second orb. Both are gone. On his body the wind-up is now
**VFX_Ravus_Shroud**: ink grave-smoke curling off the part, ash wisps (T_AmsaSouls 4x4 flipbook) tearing loose and
drifting up, a few dim strands; no glow, no flare, no white point; Add layers under half alpha and emissive under 1.
The phase sheds the same smoke off his chest, left behind as he rushes. VFX_Ravus_Charge (sabre point, left hand) lost
its bone-white point and half its glow. Test vfx_ravus: "the wind-ups on his body (chest, head) are grave-smoke, never a
lit orb".

## Effects (in game, judged from the game camera)
Scores: one fresh independent reviewer (vfx-review rubric) on floor 1 zoom 8 sheets of the round-3 iteration take,
before the round-3 polish below (information only; 27 = 9 criteria x 3; final judge by eye). Full notes in
`review_scores.json`. The polish answered its main points (white on and near him, olive earth, still poster).

| move | starts at | look | score |
|---|---|---|---|
| every wind-up | his sabre's point (cuts, gallows: dim ghost-ash charge); his left hand (wanted, mist, nooses), his chest (phase, count) and head (wail): grave-smoke (Shroud), no light | rides the part frame by frame (test: 0.000 m off while the point moved 2.17 m) | - |
| cuts | his blade / round him | his sabre's feathered ink+ash trail through the three blows; a see-through crescent of torn grave-smoke with one thin ash-pale edge per blow, cut round him; the bite and his fading scorch on the floor, cold sparks on the hero | 18 ship |
| phase | his chest / his feet | he sheds grave-smoke off his chest and goes thin; a grave opens where he leaves; grey furrows torn behind him every 0.9 m; mist settles and his scorch where he stops | 17 revise |
| wanted | his left hand -> over the hero | an ash soul from his hand to over the hero, his poster (the real torn wanted sheet, lit by the room, turned to the camera, swaying on its nail) over their head and his soft ash guilty mark at their feet, both following them | 17 revise |
| nooses | his left hand -> each circle | real three-strand hemp ropes thrown from his hand (read every frame), each noose dropped round its circle and drawn tight, held through the root, pulled back; a small grave and scorch where it lands | 18 revise |
| mist | his feet -> behind the hero | he goes in grave-mist and a whirl of grey dust, a soul streaks to the spot, he comes out of a grave there; dim ash cracks, no lightning | 20 revise |
| wail | his head -> the floor | three thin ash rings of his scream pushed from his head out and down over the floor, a dark scoured ring and grey dust round him | 20 ship |
| gallows | his sabre's point -> over each circle | dim souls flung off the point up over every circle, a noose dropping out of the dark onto each on a rope that rises out of sight, drawn tight, held, hauled up | 19 revise |
| count | his chest / his feet | as the phase, for each dash of the count | 16 revise |

At zoom 8 (floor 1 and floor 7) the cuts read at game speed as grey crescents round him with the hero visible through
them; the ropes and posters read; the graves read as grey pits. At zoom 12 (floor 7) the cuts still read as pale-grey
arcs; the wail rings and ropes read; the chest/hand smoke is not visible (by design: no light). Nothing white sits on
him in the final takes; his sabre's point carries a small dim grey charge.

## Rounds (3 allowed, 3 used)
- Round 1 (judged floor 1 zoom 8, on the old clips): effects dimmed (were white discs), dash trail darker (hard white
  streak), cut crescent darker (white slab), rope thicker hemp (thin black line).
- Round 2 (code from the paused worker, first judged here on the k7 clips, floor 1 zoom 8): still a pale opaque
  crescent slab with a stepped inner edge, white lightning cracks and a white column in every grave (mist, phase,
  nooses, gallows), a white streak along the floor behind the dash (the furrow's vein), white dots of the souls on his
  body (gallows), the white chest orb, thick flat wail rings.
- Round 3 (the last): the chest orb replaced by VFX_Ravus_Shroud; his cut has its own see-through shader on
  Malakar's crescent geometry (torn grave-smoke streaks, ink at his side, ash body, a thin pale edge, feathered both
  sides; band narrowed to the outer half of the reach); every Effekseer layer above 1.0 emissive cut to 62 %, his
  bone-white core (166) to 140, the crack decals to a dim ash at 60 % alpha, the grave's flash and light column
  dimmed; the wail rings thinner and half as opaque; the scorch lighter; the rope now follows his hand after the
  skeleton's pose is applied (it lagged a frame in fast swings: test failed on the k7 clips, passes now).
- Round 3 polish, from the independent review of the round-3 iteration take (no new round of judging; the final
  takes show it): the wind-up on his left hand (wanted, mist, nooses) is the Shroud's smoke too, so nothing lit sits
  anywhere on him; the souls' heart and glow and the landing stars of the nooses and gallows dimmed to ash; his grave
  earth, dust and clods cold grey instead of brown (they read olive-green on his floors); the cut's edge and the wail
  rings pushed down from pale to ash-grey; his poster sways on its nail.

## Sound
Re-checked against the k7 clip events (data/guardian_events/ravus.json, rebuilt with the sabre fix): every event of
every clip resolves to a sound with files. The new whooshes (cuts 4, mist 2, nooses 1, roar 2) take his sabre whoosh
(gd_whoosh_sabre) or, in the roar, the coat swish; count's whoosh moved to 1.4 s; gallows keeps the coat whoosh.
Voice kit: vox_ravus_* (grunt, hurt, roar, breath, death, last breath) and 3 shouts for each of his 8 moves and the
enrage (mobs.json). Foley: tools/derive_guardian_foley.py (ghost boots, sabre ring, phase whisper, wail layer, rope
snap and creak, poster, mist hiss, bell, coat, the dropped sabre). Test clip_events passes. Every clip here has sound.

## His death and the marks of blows (fix after the coordinator's zoom-8 check)
- **Death mist:** the pale white-blue cloud lying at his feet through his death was the stock death splat of his
  "blood" (Enemy._die -> Remains.blood, mobs.json "blood" #8090a8: unshaded, fully opaque, never fades). Now, in his
  own look only (Ravus._die; stock with RAVUS_FX=0 or Classic), no lasting splat is left: dim grave-smoke (the Shroud,
  no glow) tears off his hips, chest and shins as he falls, fed 0.6 s and gone by about 1.5 s; the stock pale-blue
  chips a ghost throws at death are slate. Feet box at zoom 8, floor 7 (showcase take, 570,310-710,410): from +2 s
  to the end peak 178 / p99 176 / mean 122 before, peak ~205 / p99 136 / mean 66 after (the peak after is a lit
  stone edge, not a mark); at +1.25 s peak 254 / mean 160 before, 196 / 59 after. `ravus_death_before_after.jpg`
  (top before, bottom after, 34.0-37.0 s).
- **Marks of blows on him:** the same pale splat was left under him by blows (45 % of hits). In his own look the
  mark is his dim slate (RavusFx.HIT_MARK #2b2f37, half opaque); the sparks of a blow keep his colour. In-game take,
  floor 7 zoom 8, hero visible, 10 blows: splat area peak 202-208 / p99 165-175 before (RAVUS_FX=0), peak 166-182 /
  p99 123-129 after (same box; 105-106 p99 before any blow). `ravus_hit_mark_before_after.jpg` (left before, right
  after, after the 10th blow).
- **The reddish-orange patch** on the floor near him in the showcase (opening, wanted, nooses, gallows, count) is the
  level's floor: the ground shader's dirt patch (data/ground.json theme "patch") under the room's warm lamps. It is
  there from the first second of the RAVUS_FX=0 before takes too. Not his; left.
- Tests: vfx_ravus (new: his death is smoke off his body with no lasting pale mark, let go within 0.8 s; blows leave
  his slate mark, the stock mark with RAVUS_FX=0, the sparks keep his colour), clip_events, guardian_death_props,
  second_circle_guardians, vfx: ALL TESTS PASSED, 0 SCRIPT ERROR. Showcase re-recorded (same setup).

## Accepted minor
- With the depth pre-pass he reads as one dark see-through figure (see the re-check notes). The BEFORE takes
  (RAVUS_FX=0) were recorded earlier and kept, so they show his older, lighter blue-violet ghost body.
- The phase and count furrows still read dark olive on floor 7's blue floor (the painted dust texture under grey).
- The chest and hand smoke is hard to see at zoom 12 (it carries no light on purpose); the warnings carry the tell.
- The gallows' hanged ropes stay solid until they are hauled up (they show the root, which is gameplay).
- A small dim ash smoke curl on his sabre's tip during the cuts and gallows wind-ups (Charge at 0.8, no backing, no glow
  disc).
- Scattered 1-7 px near-white points in some frames are steel and floor glints, as in the BEFORE takes.
- The ring at the hero's feet in the phase, count, mist and wanted is HIS guilty mark (Ravus marks the hero; it was the
  stock pure-white Effects.ring pulsing every 0.7 s, wrongly called the game's hero marker here before). Restyled
  2026-12-09: a soft dim ash ring, not drawn while the hero is hidden (see the Fable fix). In count and death the large
  white shape is the hero's own skill ring, not his.
- The independent scores predate the polish and were not re-scored (3 rounds used).

## Files
- clips/: ravus_<move>_floor1_zoom8.mp4, _floor7_zoom12.mp4, _floor7_zoom8.mp4: BEFORE (RAVUS_FX=0, his old look) |
  AFTER side by side, the AFTER take's sound; b12 rig + k7 clips, seed 11.
- ravus_before_after_phone.mp4: each move before then after, floor 1 zoom 8 and floor 7 zoom 12, with sound.
- review_scores.json: the independent review.
- Showcase: ../../ravus_ownrig/showcase/ravus_showcase.mp4 (+ contact sheet): floor 7 zoom 8, hero hidden, clear
  room, every move with his effects and sound, then his death.
