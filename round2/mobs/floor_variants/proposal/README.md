# Floor variants: proposal and mock-up (nothing built or shipped)

These are variants of the shipped Tripo mob bodies (tripo-mobs @ 65562117), matched to each floor. Each variant is
a repaint plus at most one small piece. The paint is albedo only: nothing is emissive and nothing glows (AMSA's
standing rule).

- `mockup_sheet.jpg`: 6 of the variants, each shown NOW and as the VARIANT, from the front and from the game camera.
- `fv_mockup.py`: the Blender render script. `fv_sheet.py` lays the renders out as the page.

## 1. Floors: mob tables, repeats, themes

Sources:
- the mob weights come from `DungeonGenerator.MOB_TABLES / SECOND_ / THIRD_MOB_TABLES`;
- the room themes come from `*_THEME_WEIGHTS`, and each theme's mob lean (`*_THEME_MOBS`) is in brackets;
- the floor names come from `data/story.json`;
- the grounds and their tints come from `data/ground.json`;
- the ambient light comes from `main.gd`: ENV_NORMAL, ENV_SECOND, ENV_THIRD.

### Circle 1

Light: ambient violet (0.30, 0.20, 0.45), torches warm orange.
Ground: neutral stone. Flags, cracked, dirt, tiles, shrine and ash, all untinted.

| Floor | Name | Main room themes | Mob table (weight) | Body repeats |
|---|---|---|---|---|
| 1-1 | The Ossuary Gate | kitchen 30, storage 30, ossuary 20, hall 20 | skel_minion 50, skel_warrior 30, huntsman 20 | MB1 x2 = 80 % skeletons |
| 1-2 | The Witch's Larder | kitchen 25, storage 25, ossuary 20, shrine 15, hall 15 | minion 30, warrior 20, rogue 20, huntsman 15, reaver 15 | MB1 x3 = 70 % |
| 1-3 | The Torture Pits | torture 25, lava 20, ossuary 20, kitchen 20, storage 15 | minion 15, warrior 10, rogue 15, imp 25, huntsman 10, reaver 10, knight 15 | MB1 x3 = 40 % |
| 1-4 | Chapel of the Cult | shrine 30, lava 20, storage 20, kitchen 15, torture 15 | warrior 15, rogue 10, imp 15, cultist 25, reaver 10, knight 15, druid 10 | MB1 x2; MB2 x2 (cultist + druid) |
| 1-5 | Hall of the Fallen | lava 25, shrine 20, torture 20, ossuary 20, kitchen 15 | warrior 10, rogue 10, imp 15, cultist 15, lost_soul 20, huntsman 10, knight 10, druid 10 | MB1 x2, MB2 x2 |

C1 is the home look. Every body's "as built" paint is the C1 version, so C1 needs no variants.

### Circle 2: Lust, Verrier's realm of law in Dante's storm

Light: ambient cold blue (0.20, 0.24, 0.40) at 0.50, moon 0.42. Lightning flashes at (0.75, 0.85, 1.0).
Ground: C1 paintings tinted cold blue:
- `flags_cold`, `cracked_wet`, `dirt_wet` and `vault_cold`;
- `shrine_sepia`, the only warm one, in the archive.

Corridors, the start room and the arena are `*_storm`.

| Floor | Name | Main room themes | Mob table (weight) | Body repeats on the floor |
|---|---|---|---|---|
| 2-1 | The Condemned Cells | **cells 55** (flags_cold + dirt_wet, grates, drains), archive, judgement, cloister 15 each | soldier 30, tormentor 20, gloom 20, skel_warrior 15, knight 15 | **MB4 x2 (soldier + knight = 45 %)**, MB6, MB7, MB1 |
| 2-2 | The Archive of Oaths | **archive 50** (shrine_sepia), cells 20, judgement 15, gallery 15 | soldier 20, watcher 25, gloom 20, tormentor 15, cultist 10, skel_rogue 10 | MB4, MB7, MB6, MB2, MB1 |
| 2-3 | The Drowned Cloister | **cloister 50** (cracked_wet + puddles), gallery 20, archive 15, cells 15 | harpy 25, gloom 20, watcher 15, soldier 15, lost_soul 15, tormentor 10 | **MB7 x2 (gloom + lost_soul = 35 %)** |
| 2-4 | The Storm Galleries | **gallery 50** (flags_cold + cracked_wet, rubble), cloister 20, judgement 15, archive 15 | harpy 30, executor 15, watcher 15, soldier 15, gloom 15, tormentor 10 | one of each |
| 2-5 | The Halls of Judgement | **judgement 50** (vault_cold), archive 20, gallery 15, cells 15 | executor 25, soldier 20, watcher 15, tormentor 15, harpy 15, gloom 10 | one of each |

Mobs that walk all five C2 floors: soldier, tormentor and gloom. The C1 mobs that come back appear on one floor
each: skel_warrior and knight on 2-1, cultist and skel_rogue on 2-2, lost_soul on 2-3.

Today the soldier and the knight wear the **same** MB4 body with no paint change. MAPPING's "blue-grey court livery"
for the soldier, and the knight's "torn black tabard", were never built. On 2-1, where both are common, only the
held props tell them apart.

### Circle 3: Gluttony, the Drowned Convent of Louviers in cold, filthy rain

Light: ambient grey-cold (0.24, 0.26, 0.32) at 0.48, moon 0.36.
Ground: olive and umber, wet:
- `mud_field`, `cracked_mud`, `flags_moss`, `tiles_grease`, `shrine_dark` and `vault_wet`;
- corridors, the start room and the arena are `*_rain`.

Rain falls in the open rooms and chills the hero (rain.json). The room is open on: mire 100 %, crypt 50 %,
dormitory 35 %, refectory 30 %, confessional 30 %.

| Floor | Name | Main room themes | Mob table (weight) | Body repeats |
|---|---|---|---|---|
| 3-1 | The Sleet Fields | **mire 55** (mud_field, puddles, always open to the rain), dormitory, crypt, refectory 15 each | mired_soul 30, swill_hound 25, rain_wraith 20, tormentor 15, lost_soul 10 | **MB7 x2 (rain_wraith + lost_soul = 30 %)**, MB6 |
| 3-2 | The Convent Dormitory | **dormitory 50** (flags_moss + mud), refectory 20, mire 15, confessional 15 | penitent_sister 28, flagellant 20, candle_bearer 20, mired_soul 12, rain_wraith 10, swill_hound 10 | MB3, MB2, MB7 |
| 3-3 | The Refectory | **refectory 50** (tiles_grease, drains), dormitory 20, confessional 15, mire 15 | glutton 25, larder_rat 20, maw 12, flagellant 13, swill_hound 15, penitent_sister 15 | own bodies, MB8, MB9, MB3 |
| 3-4 | The Confessionals | **confessional 50** (shrine_dark), crypt 20, refectory 15, dormitory 15 | confessor 22, hollow_cherub 22, reliquary_mimic 12, candle_bearer 14, penitent_sister 15, rain_wraith 15 | **MB2 x2 (confessor + candle_bearer)**, MB3, MB7 |
| 3-5 | The Crypt of Louviers | **crypt 50** (vault_wet + mud), confessional 20, mire 15, dormitory 15 | drowned_monk 24, ossuary_swarm 18, possessed 12, hollow_cherub 12, glutton 12, confessor 12, mired_soul 10 | MB2 x2 (monk + confessor), MB1 |

The C2 mobs that come back on C3: tormentor and lost_soul, both on 3-1 only. On 3-1, lost_soul shares the MB7 body
with rain_wraith, which is pale sleet with a hood. Lost_soul's own look is a near-white ghost, so a lost_soul there
needs to read clearly apart from the wraith.

## 2. Proposal: one line per variant

How to read each line: **where - mob - paint + piece - why**, then the wiring and the cost in MB.

### First batch (approved scope)

1. **C2, all floors it walks (2-1) - skel_warrior.**
   - Change: bone washed to a cold, storm-wet slate (#b9c3d1 x the texture's value), darker toward the feet. The
     rusted kettle helm and pauldron are repainted as dark blued gaol iron.
   - Piece: a prisoner's iron collar with a short chain and a blank verdict plate.
   - Why: 2-1 is the Condemned Cells. The C1 warm bone reads wrong under the blue storm light, and the collar says
     "sentenced".
   - Wiring and cost:
     - shared C2 bone jpg, ~0.9 MB;
     - helm and pauldron by a held colour multiply, 0 MB (or two repainted helm/pauldron glbs, ~0.3 MB);
     - collar as a held glb on `chest`, ~0.03 MB;
     - **about 0.95 MB.**
2. **C2 (2-2) - skel_rogue.**
   - Change: the same C2 slate bone (one shared jpg with the warrior), with the rag hood and scarf dyed oak-gall
     ink, blue-black.
   - Piece: none.
   - Why: in the Archive of Oaths, the thief of oaths has ink-dyed rags.
   - Wiring and cost: shares the bone jpg; hood by a held colour multiply, 0 MB (or a repainted hood glb, ~0.3 MB).
     **About 0-0.3 MB.** Rendered, not on the sheet.
3. **C2 (2-1) - knight.**
   - Change: plate darkened to storm-blued iron, on the low-saturation texels only, so skin, leather and rust edges
     keep their paint. The round shield's face is blued to match.
   - Piece: the torn ink-black tabard MAPPING always meant him to have, with a pale struck-through bar down the
     front (the broken oath).
   - Why: on 2-1 he shares the cells with the soldier, who wears the same body. This makes him the condemned
     oathbreaker, not a guard.
   - Wiring and cost:
     - plate jpg ~0.73 MB;
     - the tabard is a skinned piece through `mb6/variant_body.py` (as the MB6 tabard). The variant glb is
       ~0.85 MB once share_tex shares the MB4 normal map;
     - **about 1.6 MB.**
4. **C2 (2-2) - cultist.**
   - Change: the blood-red robe re-dyed oak-gall ink, blue-black, on the red texels only. The folds and the hem go
     near black.
   - Piece: a sealed oath scroll with a red wax seal, on a cord at the left hip.
   - Why: in the Archive of Oaths the cult's book becomes the court's paper.
   - Wiring and cost: robe jpg ~0.67 MB plus a held scroll glb on `hips`, ~0.03 MB. **About 0.7 MB.**
5. **C3 (3-1) - tormentor.**
   - Change: mud caked to the knees, with a ragged noisy edge and a dried ochre-umber colour. The shirt and leather
     are greyed and grease-dark.
   - Piece: the MB6 huntsman's hood, already built, repainted as a sodden olive oilcloth and worn up.
   - Why: the gaoler came down with the rain into the Sleet Fields. The mud matches `mud_field`, and the hood is up
     against the sleet that chills the hero.
   - Wiring and cost:
     - mud jpg ~0.66 MB;
     - hood: `variant_body.py` of `mb6_torm` plus the existing hood npz. MB6 variant glbs carry ~4.7 MB of mesh and
       morph data each, so **about 5.4 MB**;
     - cheaper option: the hood as a rigid held glb on `head`, ~0.1 MB, so **about 0.8 MB**. The risk is that the
       hood's rim cuts into the shoulders on a head turn, which is why the huntsman's hood was skinned with a drape.
     - Or ship it as paint only, at 0.66 MB.
6. **C2 (2-3) - lost_soul.**
   - Change: drowned. Cold blue-green skin, wet dark hair, and the shroud soaking darker to a deep water-teal at the
     hem.
   - Piece: none.
   - Why: the lovers' storm broke the cloister's roof, and the water stayed. It also reads apart from the gloom, the
     near-black MB7 that shares 2-3 with it.
   - Wiring and cost: paint jpg ~1.0 MB.
7. **C3 (3-1) - lost_soul.**
   - Change: sallow grey-olive skin. The shroud is caked in umber mire up to the waist, with a ragged tide line.
   - Piece: none.
   - Why: a soul pulled out of the mire. It reads apart from the rain_wraith (pale sleet with a hood) on the same
     floor and the same body.
   - Wiring and cost: paint jpg ~1.0 MB.

### Per-floor touches for the C2 regulars (soldier, tormentor, gloom)

8. **C2, every floor - soldier: build the court livery MAPPING asked for. Recommended.**
   - Piece: a clean, untorn blue-grey court tabard over the plate. It reuses the knight's tabard mesh with its own
     paint.
   - Why: the soldier is the most common mob in C2 (15-30 on every floor). Today he is the C1 knight's body with a
     spear.
   - Wiring and cost: one tabard variant glb shared with the knight, ~0.85 MB (counted once), plus a ~0.1 MB paint.
9. **2-5 Halls of Judgement - soldier: verdict livery. Recommended.**
   - Change: the tabard paint swapped to bone-white with a black bar, the court's judgement colours.
   - Why: judgement rooms are 50 % of 2-5 and lean soldiers x1.5. It is the strongest single-theme floor for him.
   - Wiring and cost: a second tabard paint only, **~0.1 MB**.
10. **Skipped for the other floors and mobs:**
    - **Tormentor:** no C2 per-floor touch. He is the cells' gaoler (keys and chains, lean x2 in the cells), and that
      already is C2's theme. The same gaoler on every floor is continuity, and a recolour would blur the one mob
      whose look already tells the story.
    - **Gloom:** no touch. It is a near-black wisp at x0.55, and a hue shift under value ~0.15 does not read at zoom
      12 or 8. On 2-3, where a drowned look would fit, the lost_soul variant already carries it.
    - **2-2 and 2-4 soldier:** skipped. The Archive (sepia stone) and the Storm Galleries (lightning) suggest nothing
      that paint can show on a plated guard without emissive, and five soldier looks would break his identity.

### Elites (optional, later)

An elite pack could wear its floor variant plus a second piece of the same family:
- a warrior with collar *and* chain to the wrist;
- a knight's tabard with a pauldron in the same iron;
- a tormentor with the hood plus extra mud up to the waist.

All albedo only, on top of the existing elite ring and the x1.15 rare scale. It would be wired as a `"elite"`
sub-override in the same block (see section 3).

## 3. How they would be wired

`MobModels.entry(id)` has no floor today. The proposal is a small game change for the manager.

1. **Floor override in the tripo sub-entry.** Add `"floors"` inside the tripo sub-entry, keyed by circle (`"c2"`)
   or by floor (`"2-5"`, which wins over the circle):
   ```json
   "skel_warrior": {"tripo": {..., "floors": {
       "c2": {"paint": {"mob_mb1": "res://assets/characters/mobs/mb1/mb1_c2_bone.jpg"},
              "held_tint": {"mb1_helm.glb": "#7a889e", "mb1_pauldron.glb": "#7a889e"},
              "held_add": [{"glb": "res://assets/characters/mobs/mb1/mb1_collar.glb", "bone": "chest"}]}}}}
   ```
   - `entry(id, floor_index)` merges the matching block over the tripo keys, as tripo merges over the outer keys.
     A null drops a key.
   - `Enemy._build_body` passes its own `floor_index`, which is set before `_ready`, so it is ready when the body is
     built.
   - `MobModels.warm(FloorMobs.of_floor(index))` passes the same index, so the variant's files are preloaded too.
2. **`"paint"`: a new, small key.** It maps a body material name to an albedo texture. `MobModels.dress` duplicates
   that surface's material and swaps its `albedo_texture`.
   - A paint-only variant then costs only its jpg: no second copy of the mesh, skin or morphs, and the clips play
     unchanged.
   - This is the cheap path for warrior, rogue, cultist, both lost souls and the tormentor's mud.
   - The jpg is written by PIL with no Exif/ICC, as `variant_mb2.py` does.
3. **`"held_tint"` / `"held_add"`.**
   - `held_tint` extends the existing held `"albedo"` scalar to a colour multiply, used for the helm, pauldron, hood
     and shield.
   - `held_add` appends rigid pieces: the collar and the scroll.
4. **Skinned pieces** (the knight's and soldier's tabard, the tormentor's hood) need a body variant glb.
   - Build it with `tools/mob_tripo/mb6/variant_body.py`, which appends a primitive and leaves the skin byte for
     byte, with zero morph targets to match.
   - Then run `share_tex.py` on the family (`mb4_*_tripo.glb`) so the normal map and hands are stored once.
   - Set the override's `"glb"` to that variant.
   - The paint uses the robe mask of `variant_mb2.py`: texel to rest-space point to mask.
5. **Gates for each built variant:**
   - grep the glb for `emissiveFactor` or `KHR_materials_emissive_strength`: there must be 0;
   - grep the import log for the blend-shape-count drop;
   - take an in-game still at zoom 12 and 8, under the game light only.

**Total for the first batch:**
- about 7.5 MB with the tormentor's skinned hood, or about 3 MB with the rigid hood or paint only;
- the soldier livery and the 2-5 touch add about 0.95 MB.

**Savings available now that more than pay for this:**
- MB7's family is not share_tex'd. `mb7_gloom.glb` and `mb7_rain_wraith.glb` each embed their own copy of the
  Normal (3.77 MB) and ORM (2.64 MB) maps, so running share_tex on `mb7/` saves **~12.8 MB**.
- MB2's base and four variants each embed Normal 1.34 MB and hands 0.40 MB, so share_tex on `mb2/` saves **~7 MB**.

## 4. The mock-up

`mockup_sheet.jpg` shows six variants, each NOW and VARIANT, from the front and from the game camera (ortho,
pitch 38, yaw 45):
- skel_warrior C2;
- knight C2;
- cultist C2;
- tormentor C3;
- lost_soul C2;
- lost_soul C3.

The skel_rogue C2 was also rendered, but it is not on the page.

How it was made:
- the bodies are the real shipped body glbs, with the game's own held list (`data/mob_models.json`) attached by
  `gmoves.attach_held`;
- the pose is a frame of their own Idle or Float clip;
- the paint is a node mix in the material: the texture's own value times the new colour, with masks from the
  texture's saturation and hue and the undeformed body height, plus noise for the mud edges;
- the pieces are crude block-ins: torus links, boxes, flat toothed panels, and the real MB6 hood lifted from
  `mb6_hunt_tripo.glb`;
- it was rendered in EEVEE under a neutral white key and a grey ambient, so the colours are the albedo as it would
  be painted, not tinted by the circle's light. In game, the C2 blue and C3 grey ambient will cool them further.

To run it:
```
blender -b --factory-startup -P fv_mockup.py -- <tripo-mobs worktree> <out dir> [warrior_c2,knight_c2,...]
python fv_sheet.py <out dir> mockup_sheet.jpg
```
