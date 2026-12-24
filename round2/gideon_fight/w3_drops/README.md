# Gideon fight: W3 drops (Dawnbreaker + Sun Sigil)

Branch `gideon-fight-drops` @ **40307d01** (DepthsOfHell): the Fable check's fixes (40307d01), below; the four fixes of the coordinator's full-size check (1da006b8); the Sun Sigil's own stone (0f4f486e) and its drop's warmed landing rings (ed8d19b8); on the fix round (c6d23c26), on e96c4cce and the drop glory fix cf500d09. Each take has a short mp4 and gif, four full-size frames, and full-size `_keyNN` frames at the moments that matter. Captures: floor 12, seed 52, game camera (38°, zoom 8) plus close takes. Frames are full size. Clips are 30 fps (every 2nd frame at 60).

## 2026-12-24: the Sun Sigil drops half the time (ea193c2a)
AMSA chose 0.5. `gems.json` sun_sigil `drop_chance` 1.0 -> 0.5, as its own commit, **ea193c2a** on `gideon-fight-drops`. The drops tests check the tooltip and the rate: 51.2% of 3000 rolls.
- **`bag/` is re-taken** on it, at the hero's item level, same as before. **`bag/bag_key14.png`** is the Sun Sigil's tooltip: "Boss gem · only Gideon leaves it **(50%**, after his fight, spared or finished)". `bag_key20.png` shows the same line with the Sigil in Dawnbreaker's socket. The key stills are now full-size PNGs, the frames as captured (1280x720); they replace the old `bag_key*.jpg`.
- The drops are on **`tripo-rigs` at 33cf6637**, a fast-forward with AMSA's yes. That is the drops' 16 commits plus the chance commit. The drop-spot fix is not in it.
- **The drop-spot fix** is **cc01d2c1** on `gideon-fight-drops`. The drops lie 1.5 m clear of his kneeling and lying body and his halo, off the laid arms and the hero, with no light over him at the game camera. W4 merges it and re-takes the story takes. **d87f35e0** makes the tests steady when the machine is busy.

## What is here
| take | what |
|---|---|
| `arc_game/` | Dawn Arc at the game camera, zoom 8. The charge: the blade gathers light (gold motes clinging along it, a gleam running hilt to point), one-handed. The cut: a gold ribbon trails the blade while it sweeps, only ahead of him, and is gone by the blow (no grey reach band). Then the crescent along the floor. The near foe is struck by the cut, the far ones by the crescent. |
| `arc_close/` | The same at zoom 4.5: the blade's light up close, the hand-keyed one-handed cut (`Cast_Dawn_Arc_Loop` / `Cast_Dawn_Arc_Release`). |
| `arc_side/` | The ribbon from the side (f29-32), and **the crescent's proof:** a low, close side view (pitch -14°, ortho 4.5). The crescent is a 3D mesh skimming the floor (a wash 0.03 m over it and an upright lip along its arc), not a card facing the camera. (The bottom of the frame, past the floor's edge, is cropped off.) |
| `sigil_game/` | Sun Sigil at the game camera. Raised from the weapon's button: gold ray blades burst out of the chest, then stand round him as a slowly turning wheel for the 1.2 s window and fold away at its end. Two blows are parried: a gold flare at each blow's contact point, the striker stunned (the stock pale stun tint). Then the riposte, a sure crit. The foes stand at the blade's reach. The gem sits on the hero's own greatsword here: it fits any weapon. |
| `sigil_close/` | The same at zoom 4.2: the ray blades are 3D and depth-tested (his body hides those behind him), no glow or tint on the body. |
| `drop_floor/` | `GideonDrops.drop(main, at)` at the game camera (zoom 8): Dawnbreaker (now x1.5, 1.35 m) and the Sun Sigil on the floor with their gold columns, which fade out below their tops and leave no pool. The gold shockwave of each is centred on its landed pickup (no third ring). |
| `drop_close/` | The same at zoom 4: the sword lying flat in its legendary ring, the gold concentric with it (the gold sun stone is at the right edge; `drop_floor` shows both). |
| `bag/` | Both in the bag (whole screen), then Dawnbreaker's tooltip (`bag_key06`: Sockets 3 of 3 max, three empty), then the Sun Sigil's (`bag_key14`), then the Sigil set in the worn Dawnbreaker's first socket (`bag_key20`: its stone in the sword's socket on the doll and on the RMB Weapon button; its tooltip moved over the bag so the doll shows). Dawnbreaker is the tall orange-framed item at the bag's right edge, at the hero's item level (`GideonDrops.item_level`, as the real drop). **The Sun Sigil's icon is the gold 12-point sun stone** (its own, `gem_sun_sigil.png`) with the sun glyph in its corner, bag row 3, column 2 (about x 793-835, y 222-262 in the 1280x720 frame). Clip at 3 fps. |
| `socket_game/` | The Sun Sigil's stone in Dawnbreaker's socket at the game camera (zoom 8): in the hero's hand (the gold sun at the guard), on a Dawnbreaker lying on the floor socket face up (the stone shows at its guard), and a loose Sigil turning on the floor beside it. |
| `socket_close/` | The same at zoom 3.5. |
| `stone/` | The stone itself: its icon (`gem_sun_sigil.png`), the stock holy stone it replaces for this gem (`gem_holy.png`), and 720p crops of it on the floor and in the hand. |
| `blender/` | The Blender strips of the three hero clips (front-right, front-left at 38°), the clips the game plays. |

## The Fable check's fixes (40307d01)
The Fable check came back FIX; the coordinator confirmed items 1-3 at full size. Re-taken here on 40307d01's code: `arc_game`, `arc_close`, `arc_side`, `drop_floor`, `drop_close`, `socket_close`, `socket_game` and `bag`. `sigil_game` and `sigil_close` are unchanged.
1. **The Dawn Arc ribbon was detached.** The blade swept with no ribbon, then a still gold wedge appeared at the blow where the blade had been (low over his boots at z8; at shoulder height through his torso in `arc_side`).
   - Cause: the old ribbon (Gideon's GideonTrail) was lit only at the blow, from the blade's path in the 0.3 s before it, and held after the blow.
   - Fix: Dawn Arc has its own ribbon, `DawnArc.Ribbon` (GideonTrail and Gideon's fight are untouched). Every frame it samples the blade's outer half (mid-blade to 0.18 m past the point) and draws the last 0.16 s of it as a band. The band is amber to a gold core, soft at both edges and at both ends: it starts at the blade and thins away behind it.
     - It is lit only where the point moves fast against the hero, so the held blade and his lunge draw nothing.
     - It is lit only ahead of him along the cut's aim (from 0.35 m, full by 0.75 m) and never within 0.45-0.75 m of his axis. Where the blade sweeps low past his feet or behind him it draws nothing, so it never lies over his legs or body.
     - It fades out over the 0.07 s before the blow and is gone at the blow. Then the crescent takes over.
     - It is depth-tested and mixed, with no Light3D, never white.
   - Tested: it lights on 30 frames from 0.31 s to 0.51 s, and the blow comes at 0.52 s. Its band is never nearer than 1.54 m to his axis and always at least 0.43 m ahead of him.
   - In the takes: `arc_game` and `arc_close` f28-32 show it trailing the blade ahead of him, gone at f33, before the hit at f34 (`arc_game_key30`, `arc_close_key30`). In `arc_side` (f29-32, `arc_side_key30`/`key31`) it passes in front of his chest, as the blade itself does from that camera. It is depth-tested and 1.5 m or more from his axis, so it never goes through him: where it passes behind him, his body hides it.
2. **The drop columns had hard straight card sides.** `sun_column` now fades its light to nothing toward both sides, as it does at the top: full in the middle 30%, nothing from 45% out, short of both edges. Tested.
3. **The socketed Sun Sigil barely showed on the lying Dawnbreaker.**
   - Cause: all three of its sockets are on its painted face. On the floor the thinnest side lies up, either way round, and that face lay down, so only a sliver of the stone showed under the guard.
   - Fix: a model entry's `"floor"` may now say `"sockets_up": true`. A lying weapon is turned over when its first socket would face the floor. Dawnbreaker's entry says so. The stone now shows at the guard (`socket_close_key16`, `socket_game`).
   - Tested: the socketed stone faces 0.96 up.
- **(a) The warm light on the hero and the floor at the riposte (`sigil_game` f20-23) is not ours.** It is the stock crit light: `scripts/combat/combat.gd:193`, `if crit: Effects.light_flash(world, enemy.global_position, Color(1, 0.85, 0.5), 1.6, 4.0, 0.15)`, a 0.15 s warm OmniLight with a 4 m range at the struck foe, on every crit in the game. The riposte's own look (`BossGemFx.riposte`: sparks, a painted streak, the RIPOSTE text, hitstop) adds no light, and the Sun Sigil's chest flash has none either. It is on AMSA's list below.
- **(b) The bag and the doll now agree on sockets.** `bag_key06` said "Sockets (2 of 3 max)" while the doll showed 3: the drop rolled a legendary's 2 or 3 sockets, and the capture forced 3 on the held one. `GideonDrops.dawnbreaker` now always makes its three (`GideonDrops.SOCKETS`: the guard's sun boss, the collar and the pommel, as its model has), empty, and the capture no longer forces a count.
   - Tested: every roll of 12 drops gives 3 of 3, empty.

## Four fixes (1da006b8)
The coordinator checked the drop, socket and bag takes at full size. Those takes were re-taken then; all of them are re-taken again above on 40307d01.
1. **Dawnbreaker's floor model was half its in-hand size** (a thin needle at z8 that read as a dagger).
   - Cause: every weapon on the floor is fitted to 0.9 m long (`ItemLooks.place_on_floor`, FLOOR_SIZE). A stock greatsword's pickup is 0.90 m too, while in the hand Dawnbreaker is 1.95 m.
   - Fix: a model entry may now carry `"floor": {"scale": s}`, applied after that fit (`ItemLooks.floor_model`; pickup.gd is untouched). Dawnbreaker's is x1.5, as in the hand: **1.35 m**, half again a stock greatsword's pickup.
   - Its entry moved to its own `data/item_models/dawnbreaker.json`, because `uniques_gems.py` rewrites uniques_gems.json from its own list.
   - Tested: 1.35 m against the stock greatsword pickup's 0.90 m.
   - In the frames: in `socket_close_key16` the lying sword is about 345 px long against about 470 px in his hand (it was about 240 against 460). In `drop_floor` at z8 it is about 175 px (it was a needle of about 75 px).
2. **The right-hand gold ray had a hard square top, and a pale flat smear lay beside the gem.**
   - Cause: both are the drop's painted column (the stock light-rays picture, `PaintedFx.LIGHT_RAYS`). Its rays run to the top of the picture, and the sprite's square edge cut them flat there. The smear is the picture's own painted floor pool, 84% of the way down: an upright pale card about 0.5 m above the floor, drawn through everything (not depth-tested). The slanted one of its four pictures read as a tilted card.
   - Fix: the column is now `BossGemFx.sun_column`, with its own shader. Every ray fades to nothing from 40% of the way down to 4% from the top. The rays fade out by 74%, where the floor is, so the pool is gone. It uses straight pictures only, is depth-tested, and keeps the same gold.
   - The narrow column is the stock legendary beam every legendary has (pickup.gd, 6.5 m). It leaves the frame at z8 and is unchanged.
   - Tested: two columns per drop, depth-tested, straight, standing on the floor, faded at both ends, within the gold caps.
3. **"always" in the Sun Sigil's tooltip.** It already came from `drop_chance` (`BossGems.drop_line`): "always" only at 1.0, otherwise its percent. At 0 no odds are said now.
   - Tested: 1.0 reads "always", 0.5 reads "50%", 0.06 reads "6%", and 0 gives none.
4. **L10 on a level-14 hero.** The real drop was right: `GideonDrops.drop` uses `GideonDrops.item_level`. The captures made their Dawnbreakers at a fixed level 10. They now use `GideonDrops.item_level(p)` too.
   - The item level is the higher of the hero's level and the floor's drop level, at most 5 over the hero (the README said only "the hero's level").

## Fix round (85625da3 .. c6d23c26)

**Which code each take ran on.** `arc_game`, `arc_close`, `arc_side`, `drop_floor`, `drop_close`, `socket_close`, `socket_game` and `bag` ran on 40307d01's code (the Fable check's fixes). `sigil_game` and `sigil_close` ran on c6d23c26's code; nothing since changes what they show.

- **Dawn Arc charge:**
  - 40 gold motes, larger, along the whole blade, growing as the charge fills.
  - A gold gleam (a thin depth-tested sleeve on the blade, a band running hilt to point, faster and brighter as it fills).
  - All on the blade, nothing on the hero.
- **Grey band after the cut:** the stock reach arc (`Effects.slash_arc`, player.gd cone branch). Dawnbreaker's heavy now carries `"reach_arc": false` in data/attacks.json, and player.gd reads the flag (default true).
  - **Exception to the "don't change player.gd" rule:** granted by the coordinator for this one data-flag read.
  - Tested: a stock cone heavy (the daggers' Flurry) still draws it; Dawn Arc doesn't.
- **Full charge:** the stock full-charge flash on the hero's body and the burst at his chest are off for Dawnbreaker only (`"charge_flash": false`, the same flag pattern and the same coordinator-granted player.gd exception; characters never glow). The blade's gleam peaks instead. Tested: the stock Flurry still flashes and bursts.
- **Sun Sigil:** the flat chest badge is gone. Everything is world-space gold ray blades, depth-tested, mixed, no Light3D, no body tint, kept off walls (FloorClip's walls and height) and the floor:
  - a burst of 12 out of the chest on raise;
  - a slowly turning wheel at chest height, 0.5-1.0 m round him, for the 1.2 s window, folding away at its end;
  - a flare of 8 short blades at each parried blow's contact point (between him and the striker).
- **Staging:** the sigil takes' foes now stand at blade reach (about 2.1 m).
- **Bag:** frames with the Dawnbreaker tooltip, then the Sun Sigil tooltip.
  - The Sigil's icon is the gem in the bag's lower-left area (white, triangle-shaped, with a gold sun badge).
- **Crescent side view (arc_side):** a low, close camera from the side. GideonFx._wave() is a 3D mesh, not a camera-facing card: a wash 0.03 m over the floor and an upright 0.7 m lip along the arc.

### On AMSA's list (stock, untouched by this branch)
- White cubes off struck skeletons: the stock bone hit debris, scripts/combat/hit_fx.gd:65 `chips(parent, pos, dir, BONE, roundi(9 * k), 0.15)` (HitFx.impact, "bone"). The BoxMesh chips are in chips(), hit_fx.gd:96-100. Every weapon, every skeleton hit.
- The stock grey reach band on other heavies (Effects.slash_arc: the cone heavies, the circle heavies' 359-degree band, and the 60-degree band in player.gd).
- The stock white-gold hit ring and puff; the curse and level rings.
- The stock crit light (`scripts/combat/combat.gd:193`): a warm OmniLight at every crit's foe that lights the hero and the floor for 0.15 s (seen at the Sun Sigil's riposte, `sigil_game` f20-23).
- The stock legendary pickup beam (`Pickup._add_beam`, pickup.gd): a flat, narrow 6.5 m column over every legendary on the floor.
- Every weapon on the floor is fitted to 0.9 m long (`ItemLooks.place_on_floor`: weapons get kind "armor", so FLOOR_SIZE applies, and WEAPON_FLOOR_SCALE 0.8 is never used). Dawnbreaker opts out with its own floor scale; other greatswords still lie at 0.9 m.
- **The other boss gems' stones (an optional follow-up for AMSA; unchanged here).** All 11 other boss gems use their element's stock stone, so 8 of them are the same pale holy stone the Sun Sigil had: luvarts_tether, verriers_edict, non_serviam, great_seal, false_halo, vessels_vigil, forced_ascension, eclipse (holy); butchers_fork, horn_rush (physical); behemoths_gluttony (fire). Each could get its own stone the same way (a gems.json `look`, a model, an icon), one at a time.

## The Sun Sigil's own stone (0f4f486e)
The coordinator's call this round (the stock holy stone was a pale white shard on the floor):
- **Additive look key.** `ItemLooks.gem_key(gem)`: a gem's gems.json `"look"` is used only when `"gem:<look>"` has a model; every other gem resolves exactly as before (its element's stone, or `gem:buff`). `sun_sigil` gets `"look": "sun_sigil"`.
  - Its model entry is a new file, `data/item_models/boss_gem_stones.json` (`gem:sun_sigil` = G11), so `uniques_gems.py`'s rewrite of `uniques_gems.json` can't drop it.
  - Tested: all 59 other gems keep their key, floor key, model and picture path, unchanged.
- **The stone (G11)**, `tools/item_models/sun_sigil_stone.py`, built in Blender (`-b`):
  - a 12-point sun girdle, a crown ring and a table of 24 facets fanned to a low point (the facets catch the room's light in turn, like rays);
  - painted warm gold, deeper amber toward the rim, 12 brighter ray streaks inside and a sun disc ringed in dark amber;
  - never pale (blue at most 0.42, green at most 0.84), non-metallic, no emission: lit by the scene, no glow.
- **Its icon** `assets/ui/items/gem_sun_sigil.png`, rendered by `tools/render_icons.tscn --gems` with the same lights as the other gem icons. Only this file was kept, and no other gem's icon changed.
- **Where it shows:** on the floor (it stands and turns, like every gem), in the bag, in a socket on the doll and on the skill button, in the tooltip, and in 3D in a weapon's socket (Dawnbreaker's guard).

### The landing ring, warmed (ed8d19b8)
The coordinator measured the drop at z8 after the stone: the gold landing rings read pale yellow, near white where brightest.
- **Cause:** the stock ring (`Effects.shockwave`, additive) in his gold saturates over the lit floor and where his two rings cross.
- **Fix:** Gideon's drop now calls `BossGemFx.sun_glory`. It is drop_glory with a mixed, depth-tested gold ring (`SUN_RING` 1.0, 0.66, 0.2), the same blast and lamp jolt, and a column with no hot core. Other bosses keep the stock `drop_glory`.
- **Measured on `drop_floor` at z8** (frames 5-21, the pixels the drop adds, outside the columns):

  | take | pixels with all channels >230 | brightest | B over 0.42 of max | G over 0.84 of max | mean |
  |---|---|---|---|---|---|
  | before | 0.010% | 255, 255, 244 | 16.9% | 16.7% | 218, 150, 70 |
  | after | 0.000% | 253, 244, 231 | 4.9% | 4.7% | 210, 132, 47 |

  The few near-white pixels left are the floor rain's 2x2 splashes, not the ring. `stone/landing_ring_old_top_new_bottom.png` shows before and after.
- **The thin vertical streaks** are the Sleet Fields floor's stock rain, not the drop: pale blue-grey, brightest 188, 202, 221, never above 230 (a 3x4 px splash reached 245, 241, 234). Unchanged here.
- **Tested:** each landing makes a mixed gold ring within the caps, and none is additive.
- **Also:** Luvart's Tether thread (`BossGemFx.Tether`) logged "No vertices were added, surface can't be created" when its first growing frame was under 2 cm long. It now skips that frame.

## Pieces
- **Dawnbreaker** (`data/items.json` dawnbreaker):
  - Gideon's greatsword. The model is built in Blender from his own sword build (`tools/weapon_models/dawnbreaker.py`), with calmer metals, three sockets and blade_tip/blade_inner marks.
  - Holy element. Boss drop only (`boss_drop: gideon`), never in shops, loot or vaults.
  - Item level = the hero's level, or the floor's drop level when that is higher, at most 5 over the hero (`GideonDrops.item_level`).
  - Looks: x1.5 in the hand, held 8 cm down the grip, and x1.5 on the floor (1.35 m). Its own floor model and bag/tooltip pictures (`assets/ui/items/dawnbreaker*.png`).
- **Dawn Arc**, its own heavy (`data/attacks.json` weapon_heavies.dawnbreaker):
  - Swung one-handed as Gideon swings it: the left-hand grip IK lets go for this heavy only (`Player.one_handed_now`). Every other two-hander is untouched (tested).
  - Its own hand-keyed hero clips, `assets/characters/hero_casts/hero_gideon_clips.glb`:
    - built by `tools/boss_gems/gideon_clips.py`, a path search over the arm's poses;
    - the game plays them as keyed: no generic coil, twist or lean on top (`own_coil`).
  - VFX:
    - the charge: gold motes cling along the blade in its own frame, bigger as it fills, and a gold gleam (a depth-tested sleeve on the blade) runs hilt to point, faster and brighter as it fills; at full charge no flash on the body (`charge_flash` false);
    - the cut's ribbon is GideonTrail, and the stock flat reach band is off for it (`reach_arc` false);
    - the crescent is his wave mesh, sized for the hero.
    - All are depth-tested meshes and particles: no Light3D and no glow on the hero.
  - The crescent:
    - hits what the cut missed, out to 5.6 m, at 0.85 of the blow;
    - a wall stops it 0.35 m short, even a wall right in front of the hero;
    - it passes by foes that cannot be struck.
- **Sun Sigil** (`data/gems.json` sun_sigil, `BossGems`):
  - Drop only, from Gideon only, never sold.
  - On use, a 1.2 s window (+0.04 s a level) in which every incoming blow is parried:
    - no harm, no root or shock;
    - the striker staggers (0.5 s);
    - the hero's next blow on it within 2.5 s is a riposte: a sure crit at +100% (+5% a level).
    - A shot's parry leaves the next blow on anyone a riposte.
  - Heaven's wipes are never parried: raw >= `BossGems.UNPARRIABLE` (1e7), and W2's wipes kill through `_die()`.
  - 30 s cooldown. Its own skill glyph (`assets/ui/icons/sun_sigil.svg`) and its own gold sun stone (G11, `gem_sun_sigil.png`; see above).
  - On use: gold ray blades burst out of the chest, stand round him as a turning wheel for the window and fold away; a flare of short blades at each parried blow's contact point. World-space meshes, depth-tested, kept off walls and the floor; no Light3D, nothing on the body, never pure white (Color(1.0, 0.7, 0.26)).
  - `BossGems.raise_sigil(player, gem = null)` opens the window from other code and tests.
  - **drop_chance 1.0**, one number in gems.json: his fight comes once per save, so the gem is certain. AMSA may lower it; the choices put to him are 0.06 (as the other boss gems), 0.5 and 1.0.
- **One call:** `GideonDrops.drop(world, at)` drops both. It wraps `CoopLoot.begin()` / `end()` itself, so the co-op vote needs no more from the caller. The story (gideon-fight-story) calls it once, at the choice.

## Gates (every frame, 60 fps, `gideon_clips.py --gate`)
| clip | wrist flex | radial/ulnar | hand roll | total pronation | hand snap | blade to head | blade to floor |
|---|---|---|---|---|---|---|---|
| Cast_Dawn_Arc_Loop | 0.3° | 2.9° | 5.4° | 70 | 0.1°/f | 39.5 cm | 53.9 cm |
| Cast_Dawn_Arc_Release | 25.9° | 16.7° | 11.7° | 70.7 | 11.6°/f | 35.3 cm | 41.3 cm |
| Sigil_Raise | 7.9° | 18.8° | 7.8° | 20.5 | 0.7°/f (left 14.3) | 62.9 cm | 51.2 cm |

Limits: flex ≤40, radial/ulnar ≤25, roll ≤30, total ≤85, no snap >15°/frame, elbow roll ±60° past 110° flex, props ≥8 cm from the head. The free hand passes too: left flex ≤23.7, total ≤3.7.

## Tests
- `--only=gideon_drops,boss_gems,item_models` on **ed8d19b8**: **237 ok, 0 FAIL**, ALL TESTS PASSED, 0 script or shader errors. New this round:
  - every other gem (59) keeps its element's stone, floor model and picture exactly;
  - the Sun Sigil has its own stone on the floor and in a socket (`gem:sun_sigil`, G11.glb) and its own picture in the bag and its sockets (`gem_sun_sigil.png`);
  - a warm gold stone lit by the room: no emission, never pale (its painting averages 0.82, 0.56, 0.16);
  - each landing makes a mixed gold ring within the caps, none additive;
  - the waits that held a foe, the wheel or the sun flash now hold weak refs (no "Lambda capture ... was freed").
  - One stock ERROR line in the item_models group, not from this branch: `Parameter "material" is null` from `ItemLooks.whip_handle` (item_looks.gd:366) under the headless dummy renderer.
- `--only=gideon_drops,boss_gems` on **c6d23c26**: **183 ok, 0 FAIL**, ALL TESTS PASSED, 0 script or shader errors. New in the fix round:
  - the blade's gleam and its thick motes; at full charge no flash on the body and no burst at the chest (and the stock Flurry still has both);
  - no stock reach band for Dawn Arc (and the stock Flurry still draws it);
  - the sigil's ray blades: the burst, the blades standing 0.4 m and more round him, the flare at the contact point, the wheel freed after the window.
- Before the fix round, on e96c4cce: 174 ok, 0 FAIL. It covers:
  - Dawnbreaker: data, boss-drop only, holy, the item level for hero and floor;
  - its looks: in the hand at x1.5, on the floor as itself, its bag picture;
  - Dawn Arc:
    - one-handed, with the left hand let go and back after;
    - the gold motes on the blade itself;
    - the crescent along the floor: reach, the walls including one right in front, passing untargetable foes, no Light3D;
  - every other two-hander keeps both hands on through its heavy;
  - Sun Sigil:
    - the window parries everything: melee, a shot, an unknown source;
    - the riposte: a sure crit on the striker, and on anyone after a shot;
    - blows land again after the window;
    - a wipe (raw >= UNPARRIABLE) is never parried;
    - about 30 s of cooldown, and the button rests;
    - never sold, drop only, from Gideon only;
    - the gold sun at the chest, with no Light3D and no pure white;
  - `GideonDrops.drop`: both items, on the floor's entities, the co-op gather.
- The neighbours, on 7a2d1b15: **495 ok, 0 FAIL**. The groups were:
  - player_attacks, swing_poses, two_handed, gear_skills, skill_looks, attack_modes;
  - codex, unlocked_gems, weapon_variants, elites/synergy codex, weapon_feel;
  - item_models (+goods), verrier_flow;
  - story_gideon_talk/spare/finish/death, wk_revive;
  - boss_gems, combat_polish, held_stow.
- Import parse (`--import`): 0 script errors.

## Self-review and the independent review
- **Self-review (§13).** The chest sun is drawn 0.45 m toward the camera from the chest, still depth-tested. Seen from behind or the side, as the game camera mostly sees the hero, his body had hidden it. Every take holds the camera on its stage: the floor left a focus point that pulled the view off. The drop take keeps the hero out of the sword's pickup reach. The clips pass the every-frame gates in the table above. No Light3D or glow on the hero. The gold is never pure white, and nothing is cyan or lime. The effects start at the blade and the chest. The rain's pale chill flash is kept out of the takes: it is the Third Circle's own and reads as the sigil's.
- **Independent reviewer** (one subagent, read the code cold). What it found, and what was done:
  - Untracked assets: committed.
  - Dawnbreaker's bag/tooltip pictures: rendered and committed.
  - The riposte test's logic: fixed. It now checks a key-0 riposte on a bystander, and the striker's riposte.
  - The crescent struck untargetable foes: it now passes them by.
  - A wall right in front of the hero: the crescent now stops at it.
  - `is` checks on freed objects: `is_instance_valid` comes first.
  - A shot's `from` staggered bystanders: an unknown source within 0.8 m is no striker.
  - The parry spark fired every tick: rate-limited to 0.2 s.
  - Co-op gather: the gold columns now show for gathered drops.
  - The HUD riposte bar uses the gem's own riposte time.
  - The weak tests were tightened.
- **Kept, with notes:**
  - The window and cooldown scale with the gem (see minors).
  - A guest's item level comes from the host's hero.
  - The wipe is checked through `parry()` itself, not through `take_damage(1e9)`, which would kill the test hero.
- **After the review:** the drops group showed 4 fails (69 ok).
  - A swapped weapon sits on the back while it is drawn, and `_held` looked only in the hand. It is fixed in code.
  - The test timing was fixed for the draw.
  - The cooldown check now calls `fire_gear` itself.
  - Now 73/0.

## Fix-round review
- **Self-review**, every take at full size, at the game camera first:
  - The charge at z8 first read as a few specks dropping to his feet: the motes were in world space. They are now in the blade's own frame, clinging to it (`arc_game` re-taken).
  - In the first sigil re-take the near foe's hip still touched the blade's point: moved to 2.46 m (`sigil_*` re-taken).
  - The side view's bottom showed the void past the floor's edge: cropped.
  - The grey band is gone; the stock hit ring, puff and bone cubes remain (AMSA's list).
- **Independent reviewer** (one subagent, read the diff cold): no blockers. Fixed:
  - the gleam's band jumped about in long sessions (a TIME-based phase): now added up per step;
  - the bag tooltip was put back at the mouse every frame: the stage holds it beside the bag;
  - the stock full-charge flash on the body: off for Dawnbreaker (`charge_flash`);
  - the ray blades' wall margins (their edge and low walls), the flare off walls and the floor, the contact point off walls, the wheel closing on time for co-op guests;
  - stronger tests for the wheel.

## Stone round review
- **Self-review:** every new take was checked at full size, at the game camera first:
  - the stone at 720p on the floor, in the hand socket, in the bag, on the doll and on the skill button;
  - the colour measured on the close take: gold pixels average 225, 130, 36, brightest 1% 255, 190, 116.
  - Two staging faults were caught and fixed:
    - in `bag`, the socketed tooltip covered the doll's socket: it now sits over the bag;
    - in `socket_close`, the floor sword had scattered into the hero's pickup reach and been taken: the floor pieces are now placed exactly, out of reach.
- **The coordinator** viewed the floor, bag and socket frames full size and approved the stone, then had the landing rings and the streaks measured (above).

## Accepted minors
- **Pommel touches the hip.** During the cut the sword's pommel end passes 1.3–2.6 cm into the hip/belt for 6 frames (0.08–0.13 s and 0.35–0.37 s of the 1.0 s cut). It is 30 cm behind the hand, inside the body's silhouette at the game camera, and the coordinator accepted it as a minor.
- **Three rings in `drop_floor/` and `drop_close/`: fixed in cf500d09, confirmed in these takes.** The drop makes only two pickups, Dawnbreaker and the Sun Sigil. The take logs list exactly those two on every frame. There is no stock enemy loot here, since nothing dies in this take. The extra ring is the drop's own gold `drop_glory` (a column, an expanding shockwave and sparks): it was drawn at the requested spot, but `Pickup.spawn` scatters each item by up to 0.8 m. So around the sword, the gold shockwave stood off its stock legendary ring (the persistent ring and beam every legendary has), and the gem's gold was off the gem. The gold is now drawn on the landed pickup, so it is concentric with the legendary ring and its column merges with the beam. The two drop takes here are the re-takes.
- **Where the drop lands.** The sword lands at `at + (-1.4, 0, 0.9)` and the gem at `at + (1.4, 0, 0.9)`. A hero standing within about 1.2 m of either takes it at once, as with any loot. The story passes Gideon's knelt spot.
- **The white-gold ring and starburst on the struck foe** (the Dawn Arc cut, the riposte) are the stock heavy-blow and crit look (ElementHit). Every heavy blow and crit in the game has them; they are not part of these pieces. The struck foe's pale tint is the stock stun look.
- **Gem window and cooldown scale with the gem.** The window grows +0.04 s a gem level, and the cooldown takes the game's usual cooldown cuts (gem level, cooldown stats), as every gear skill does.
