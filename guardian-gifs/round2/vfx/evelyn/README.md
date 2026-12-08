# Evelyn VFX: her own dusk light (round 3)

Game branch `tripo-rigs-evelyn` at 8ec9dd1, not merged. Her colour is a pale violet-white (#e8e0ff, the colour of her parry and crusade in mobs.json) that cools to deep violet over a dark plum body. Isaac's is gold.
"Before" is her old look (the same build run with `EVELYN_FX=0`). "After" is the new one. Both are real-game captures with sound (`guardian_fight --mob=evelyn --open=4 --face=0 --seed=11 --strike_parry=1`), on floor 1 at zoom 8 and floor 7 at zoom 12.

- **Phone:** `evelyn_vfx_before_after.mp4` (with sound). It plays each attack before, then after: first floor 1 at zoom 8, then floor 7 at zoom 12.
- `clips/`: one before|after clip per attack and floor, side by side, with the after sound. `evelyn_rush_long_*` are after-only takes where she rushes down the longest clear line of the room (`--face=long --gap=6 --back=4`), so the whole wake shows.
- `review_scores.json`: the independent review of each effect, scored on in-game captures, with the earlier review totals as history.

## Final review fixes (2026-12-08, game a4c2859 on `tripo-rigs-evjudged`)
The final independent review found three faults in Evelyn's look at the game camera. All clips, the phone video and the showcase are re-rendered from new takes (same seeds and commands as before).
- **Rush wake.** The old wake read as a texture glitch at zoom 8: an upright pale card behind her and a floor strip of white blocks with square ends. Both are gone (the Effekseer `VFX_Evelyn_Rush_Wake` is no longer played on her rush, and the ribbon afterimage and echo are removed). Now:
  - **On the floor**, one soft violet band from her feet back along her path, 1.2 m wide. It is alpha blended (deep violet, so a pale floor can't wash it out white), with feathered sides, a dim violet glow down its middle, and tapered ends: it narrows to a point at her feet and at its tail. It fades within 0.9 s.
  - **Afterimages**: every 0.7 m she runs, a snapshot of her own pose (her body, sword and shield) is left as a violet ghost, brighter at its outline. It appears 0.05 s after she has moved on, so it never lies over her, and it is gone 0.3 s later.
- **Warnings past walls.** Her red warnings (rush line, oath cross, combo and bash cones, leap, wings and each crusade circle) now use the same FloorClip as the Judged. The part a wall stands in front of is cut away, so nothing is drawn out over the dark beyond a wall. Telegraph itself, the hit tests and the timing are unchanged.
- **Leap and crusade crater.** Her landings no longer leave the stock pure-black mark that stayed for the rest of the floor and merged into a black smear after the crusade. Each landing now leaves a dark plum-brown scorch with a soft ragged rim at about half opacity. It holds 1.2 s and is gone by 3.5 s. The landing ring, cracks and splash are unchanged.
- Gameplay values are unchanged.
- **Before/after stills** at the game camera are in `round2/vfx/final_fixes/` (BEFORE is the round 3 take, AFTER the new one): `1_*` the rush wake (floor 1 zoom 8, floor 7 zoom 12), `2_*` the warnings at the walls (rush on both floors, oath on floor 7), `3_*` the crusade's landings, `4_*` the Judged's shield.
- **Not changed (noted):** when a rush ends against a wall, the stock wall-stun debris (grey-violet blocks flung 1.5 m ahead) can land out past the wall. It is shared by every charging boss, so it is left as it was.

## What changed in round 3 (the last effects round)
- **Bash.** The shield blow now lands clearly: a bright stack of rings runs from the shield's face to the target (a cone of force) over a dark underlayer, a strong flash at contact, sparks and grit sprayed forward, and a bigger impact with dust where it lands. The rings hold longer before they fade.
- **Rush.** A stronger wake: the floor scour is wider (1.1 m), brighter and dark-rimmed and lasts 0.9 s; the afterimage has a bright crest, a dark rim and a dimmer echo further back; more dust and sparks. It now reads on floor 7 too.
- **Leap and crusade.** A splash of light bursts out over the floor at the landing, kept low (below her knees) so it never washes over her. The landing ring and crater are unchanged.
- **Wings.** One clear downstroke after they open (the wings sweep in and down, then spread past open and flare bright), fuller feathers. The span stays 3.2 m.
- **Combo.** Every blade ribbon has a thin white-hot edge and a dark rim round its violet body; the finisher's arc has a thinner, hotter edge over a wider dark band.
- **Blade impact.** Dust and stone chips instead of a glowing crack: a bigger dust puff, twice the chips, and only a dark crack that glows for a moment.
- **Oath plant.** Its tail now outlasts the cross: the column of light stands on after the lines fade, a seal ring glows round the point and motes rise from it.
- Kept as they were: the charge, the oath's cross of lines, the landing ring, the wings' shape.

## What changed in round 2
- **Wings.** Back to about 3 m across (the test measures 3.2 m). Feathered, opening from her shoulder blades, one beat with a soft second dip while they hold (0.75 s), then they break into falling diamond motes of light. Darker plum underlayer and a deeper violet vane, so they read against a pale floor. Depth-tested; nothing lights her.
- **Rush.** A violet wake: bright scours on the floor with a dark plum underlayer, short ghost ribbons of her silhouette, and her dust. The ribbons are short (0.16 s) so she stays visible.
- **Combo.** Narrower, brighter violet ribbon arcs from mid-blade to the tip, with a short trail (0.22 s) and a dark rim. Each blow lands about 1.3-2.4 m ahead of her (off her body) with cracks, sparks and dust. The last blow's arc and impact are the biggest.
- **Parry / charge.** Two rings close in on the sword's point one after the other, with specks streaking inward, then the star lets go.
- **Bash.** A forward cone shockwave from the shield face toward the target, and a bigger impact.
- **Oath cross and landings.** Kept as they were. The oath's plant now lands just before the four lines start.
- **Death flare.** Unchanged (the shared gold burst).

## Rules kept
- **Placement and depth.** Every effect starts at the part that casts it (sword point, sword path, shield face, her back, her feet). Every layer is depth-tested, so walls and her own body hide it.
- **No glow on her.** Nothing lights her body. No effect adds a light, and her materials are untouched (the vfx_evelyn test checks both).
- **Gameplay unchanged.** Damage, areas, timing and cooldowns are the same.
- **Fallback.** Without Effekseer (the Classic look), or with `EVELYN_FX=0`, her old look is drawn.

## Scores (information only; the coordinator judges by eye)
One fresh independent reviewer scored round 3 from in-game captures (out of 27). Earlier rounds' reviews are in `review_scores.json`.

| Effect | Round 2 (review C) | Round 3 |
|---|---|---|
| Wings | 17 | 19 |
| Shield_Bash | 17 | 18 |
| Oath_Plant | 17 | 18 |
| Leap_Impact | 16 | 17 |
| Charge (unchanged) | 19 | 16 |
| Rush_Wake | 16 | 15 |
| Oath_Line (unchanged) | 18 | 15 |
| Blade_Arc | 15 | 14 |
| Blade_Impact | 15 | 12 |

Charge and Oath_Line did not change between the rounds, yet lost 3 points each: single reviews move by several points.
The round 3 reviewer saw the first version of the leap's light splash (a tall dome over her legs); it was lowered below her knees before these clips were recorded.

## Notes
- Floor 7 is a storm floor: the white flashes that light the whole room are its lightning, not her.
- On floor 7 the rush is cramped by walls; the wall crash debris and the STUNNED text are the shared game feedback.
- The oath cross and the landings were kept as they were, as asked.

## Open
This was the last effects round. The round 3 reviewer's remaining notes, for reference: the blade ribbons could erode from the tail; the blade impact reads mostly as the shared gold hit at zoom 8; the rush scour could taper; the oath lines could grow out and erode; the bash rings could be thinner with a violet rim.
