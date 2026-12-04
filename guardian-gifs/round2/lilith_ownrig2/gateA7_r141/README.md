Lilith r141 (build r145.glb): the skin wedge under the right armpit, and the old opening's outline
=================================================================================================
Builds:
- r141: r145.glb. Same md5 (0fd8d9a2...) as the `lilith_tripo.glb` committed to assets on tripo-rigs.
- r140: r144.glb.
- Clips: `lilith_clips.glb` on lilith-clips fdb49c3, the same clips on both rigs. Not re-baked.

What the faces were (PICK, `scripts/probe141.json` for r140)
------------------------------------------------------------
The wedge at the clip peaks and the band at up 140 come from the armpit's vault behind the shoulder joint. Faces at rest x -0.198..-0.218, y 0.03..0.13, z 1.63..1.73.

- **Weights.** They are shared between the trunk (chest 0.1–0.95) and the arm (upperarm.r + upperarm_tw.r + pit.r).
- **Texture.** Tripo baked them beige (about 0.52/0.43/0.40).
- **Why they stayed skin.** Their arm share is over 0.5, so the r140 paint treated them as the bare arm's own skin.
- **The stretch.** The worst one is the 8.8 mm edge from a chest 0.95 vertex to an arm 0.6 vertex. As the arm rose it stretched ×29.5 at up 140 and ×16.3 at the clip peaks. That pulled the beige faces into a fan.

What changed (rig_a.py, all gated to Lilith's FEAT)
---------------------------------------------------
1. **pit_back r** (box x -0.32..-0.17, y -0.04..0.20, z 1.56..1.80, 10 passes; the arm's core is left out). The trunk/arm weights behind and under the right armpit are eased over several rings, the same mechanism the left side has used since A5. One edge no longer carries the whole change.
2. **pit_vault r** (trunk share at least 0.10 before the easing, within 17 cm of the shoulder joint, behind it). The vault's skin-coloured faces are painted the robe's colour:
   - above the pit line, the inner purple in shade;
   - below it, the outer purple.

   The front of the armpit is left alone, because at rest it is seen as the inner arm. In r141's first try it went dark there, which I caught on the head and shoulder sheets' rest front tiles and fixed. The bare arm stays skin.
3. **Outline.** The pinkish ring was two things:
   - (a) The beige left in the texture's empty gutter between UV islands drew every face edge of the painted area as a thin warm line. This was proven with a flat-lit, texture-only render. On the armhole_tone side the paint is now carried 6 px into the gutter (texels no face covers).
   - (b) The rim of the pushed "ribs" patch shaded as a faceted ring. That side is now eased 30 more passes, on her side only (out past 14 cm), within 5 cm of the pushed vertices, with the robe's open edges pinned.

   Easing without those limits pulled her collar's rim, and lining showed at the left collar (81 px). Easing without pinned edges opened a gap at the armhole's front rim. Both were caught and fixed before this build.

Numbers (within 22 cm of the right shoulder joint, vs rest)
-----------------------------------------------------------
| state | r140 worst edge / >×2.2 / >×5 | r141 worst edge / >×2.2 / >×5 |
|---|---|---|
| up 140 | ×29.5 / 133 / 36 | ×9.0 / 156 / 20 |
| roar f50 (clip peak) | ×16.3 / 73 / 12 | ×5.6 / 57 / 3 |
| roar f52 | ×16.2 / 73 / 12 | ×5.6 / 57 / 3 |
| skycurse f41 (clip peak) | ×16.3 / 71 / 12 | ×5.6 / 57 / 3 |
| skycurse f44 | ×16.2 / 68 / 12 | ×5.6 / 57 / 3 |
| skycurse f100 | ×14.1 / 59 / 11 | ×4.9 / 43 / 0 |

- At up 140 more edges pass ×2.2 (the change is now shared), but far fewer pass ×5.
- The gate's own upperarm.r sheet now prints up 140: max edge ×9.0, against ×29.5 on r140.
- On the clip frames, the whole-mesh maximum (×9–10) is now elsewhere: at her right hand in the clip's grip. Those vertices are unchanged from r140 (no moved vertices or changed weights there), so that figure is the same on r140; it was hidden under the armpit's ×16 there.

Files
-----
- `item2_stretch/cmp_<state>.jpg`. Rows: back, side (her right), game. Columns: r140 | r141 | r140 worst edges | r141 worst edges.
  - All columns use the same 3x window: ortho 0.283, rendered natively, centred on r140's worst edges.
  - Solid red: the edge is seen in that view. Dashed pink: her own front-facing surface hides it.
- `item3_outline/cmp_outline_side.jpg`. The side view at 3x on the old opening for rest, up 140 and the clip frames. Columns: r140 | r141 | both with a contrast aid.
- `sheets/`: the 16 gate A sheets that changed, full r141 sheets, JPG q90. The header reads build r145.glb. The other 11 sheets are unchanged from the A7 r140 set:
  - 06, 07, 08, 13, 15, 16, 17, 19, 20, 21, 90.
- `diff/<sheet>_diff.jpg`: every changed tile as r140 | r141 | changed pixels (more than 30 levels). `diff/changed_tiles.json` lists them all.

What I see
----------
- **Side, clip peaks.** The skin-brown wedge is gone. Under the arm there is now the robe's purple with a darker band of shade where it meets the arm. The stretched edges that remain (×4–6) are short and lie in purple, along the arm's lower edge.
- **Side, up 140.** The long pale band down the robe is gone. The area under the raised arm is a purple drape in shade.
- **Back.** Unchanged in look. The mantle flap still covers the area, and the marked edges are shorter.
- **Game.** Unchanged in look. Hair and head cover the area.
- **Outline.**
  - At up 140 the polygon ring is gone in the plain render. Faceting is softer, with a few soft facet edges left.
  - On the clip frames the warm lines are gone. One faint straight facet edge remains on the far (front) side of the panel; it is the robe's own modelled fold, also in r140. It shows only with the contrast aid.
  - The small dark gap behind the robe's front rim at skycurse f41 is the same size as in r140 (not opened further).
- **Rest (gate sheets).**
  - The head and shoulder sheets' front tiles change only at her right side between the arm and the robe. The side panel there sits a little flatter, and a thin darker strip of armpit shade shows beside the arm.
  - Back tiles change only at the right armpit's back edge.
  - The hips, spine and chest changes are in the same place. The leg sheets' few changed tiles are the right arm at the frame's edge.
  - Nothing else moved: the vertex comparison against r140 shows no vertex moved at x > -0.14 (her side only) and the 194 vertices whose weights changed are all on her right (x < 0).

Checks
------
- Lining audit (gate set and pages):
  - 0 px outside openings, 0 shard px, 0 of 16 small islands.
  - The exclude list is unchanged (304 faces).
- The nine tests pass on the imported r141.
