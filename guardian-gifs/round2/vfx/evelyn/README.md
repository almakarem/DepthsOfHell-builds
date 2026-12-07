# Evelyn VFX: her own dusk light

Game branch `tripo-rigs-evelyn` at d9ab92a, not merged. Her colour is a pale violet-white (#e8e0ff, the colour of her parry and crusade in mobs.json) that cools to deep violet over a dark plum body. Isaac's is gold.
"Before" is her old look (the same build run with `EVELYN_FX=0`). "After" is the new one. Both are real-game captures with sound (`guardian_fight --mob=evelyn --open=4 --face=0 --seed=11 --strike_parry=1`), on floor 1 at zoom 8 and floor 7 at zoom 12.

- **Phone:** `evelyn_vfx_before_after.mp4` (with sound). It plays each attack before, then after: first floor 1 at zoom 8, then floor 7 at zoom 12.
- `clips/`: one before|after clip per attack and floor, side by side, with the after sound.
- `review_scores.json`: the independent Lab review of each effect.

## Each attack
- **Combo.** Pale arcs follow the sword's path around her. Each blow lands on the stone with a small impact: cracks, sparks, dust and chips. The last blow is bigger.
- **Rush.** Violet scours on the floor behind each stride, with her old grey dust still kicked up between them.
- **Parry.** Light gathers on the sword's point while she braces. When struck, her shield rings (a small bash at its face) and the riposte cuts with a big blow.
- **Leap and crusade.** Each landing gets a lilac crater: a ring, cracks that glow and cool, a splash of light, dust and chips. The shared orange smoulder no longer shows under it.
- **Oath.** Light gathers on the blade. Then the sword's point goes into the stone and four lines of light run out along the floor in a cross, cracking it as they go. A wall stops a line.
- **Bash.** A ring, flash and dust at the shield's face.
- **Wings.** Light gathers on the blade. Wings of light open behind her back and beat once, and a ring and dust run out over the floor to the edge of the circle.

## Rules kept
- **Placement and depth.** Every effect starts at the part that casts it (sword point, sword path, shield face, her back, her feet). Every layer is depth-tested, so walls and her own body hide it.
- **No glow on her.** Nothing lights her body. No effect adds a light, and her materials are untouched (the vfx_evelyn test checks both).
- **Telegraphs** are unchanged and subtle.
- **Gameplay unchanged.** Damage, areas, timing and cooldowns are the same; only an "fx" key was added in mobs.json.
- **Fallback.** Without Effekseer (the Classic look), or with `EVELYN_FX=0`, her old look is drawn.

## Her death glow (37.6-38.2 s in her clipsB take)
The glow had two causes:
- the hero's level-up flash, a ring plus a light at the hero standing about 1 m from her;
- the shared Guardian death flash, whose light sat 1.2 m up, inside her chest, so it lit her cloak and arms from within.

Her materials have no emission and are not unshaded. The fixes:
- The death flash's light now sits 2 m times her body scale up, over the body, so she is lit only from outside. This is shared code, so it applies to every Guardian.
- A hidden hero (`--hide_hero`) shows no level-up ring or light.

## Open
The independent Lab review (out of 27) passed Leap_Impact at 22. The others are marked "iterate":
- Shield_Bash 17
- Blade_Arc 15
- Oath_Plant 15
- Wings 15
- Blade_Impact 13
- Charge 11
- Rush_Wake 11
- Oath_Line 11

Several of these are judged on the Lab dummy, not in the game. Oath_Line is a beam the game aims along the floor, so in the Lab it hangs in the air. The wings sit high on the Lab's small dummy. In the game, the oath cross and the landings read strongly. The rush, the bash and the wings themselves are subtle at zoom 8 to 12, and these are the ones to push next round.
