# Gideon fight: W3 drops (Dawnbreaker + Sun Sigil)

Branch `gideon-fight-drops` @ e96c4cce (DepthsOfHell); the drop glory fix is cf500d09. Each take has a short mp4 and gif, four full-size frames, and full-size `_keyNN` frames at the moments that matter. Captures: floor 12, seed 52, game camera (38°, zoom 8) plus close takes. Frames are full size. Clips are 30 fps (every 2nd frame at 60).

## What is here
| take | what |
|---|---|
| `arc_game/` | Dawn Arc at the game camera, zoom 8. Charge (gold motes up the blade, one-handed), the cut, the crescent along the floor. The near foe is struck by the cut, the far ones by the crescent. |
| `arc_close/` | The same at zoom 4.5: the hand-keyed one-handed cut (`Cast_Dawn_Arc_Loop` / `Cast_Dawn_Arc_Release`), the sword in hand. |
| `sigil_game/` | Sun Sigil at the game camera. Raised from the weapon's button, the gold sun at the chest. Two blows are parried: the sun flares and the striker is stunned (the stock pale stun tint). Then the riposte, a sure crit. The gem sits on the hero's own greatsword here: it fits any weapon. |
| `sigil_close/` | The same at zoom 4.2: the chest flash, no glow on the body. |
| `drop_floor/` | `GideonDrops.drop(main, at)`: Dawnbreaker and the Sun Sigil on the floor with their gold columns. |
| `drop_close/` | The same at zoom 4: the sword lying flat with its gold ring, the gem beside it. |
| `bag/` | Both in the bag (whole screen): Dawnbreaker's own bag picture, the Sun Sigil's icon. |
| `blender/` | The Blender strips of the three hero clips (front-right, front-left at 38°), the clips the game plays. |

## Pieces
- **Dawnbreaker** (`data/items.json` dawnbreaker):
  - Gideon's greatsword. The model is built in Blender from his own sword build (`tools/weapon_models/dawnbreaker.py`), with calmer metals, three sockets and blade_tip/blade_inner marks.
  - Holy element. Boss drop only (`boss_drop: gideon`), never in shops, loot or vaults.
  - Item level = the hero's level, as ItemFactory gives it for his circle and floor (`GideonDrops.item_level`).
  - Looks: x1.5 in the hand, held 8 cm down the grip. Its own floor model and bag/tooltip pictures (`assets/ui/items/dawnbreaker*.png`).
- **Dawn Arc**, its own heavy (`data/attacks.json` weapon_heavies.dawnbreaker):
  - Swung one-handed as Gideon swings it: the left-hand grip IK lets go for this heavy only (`Player.one_handed_now`). Every other two-hander is untouched (tested).
  - Its own hand-keyed hero clips, `assets/characters/hero_casts/hero_gideon_clips.glb`:
    - built by `tools/boss_gems/gideon_clips.py`, a path search over the arm's poses;
    - the game plays them as keyed: no generic coil, twist or lean on top (`own_coil`).
  - VFX:
    - the charge's gold motes rise off the blade itself;
    - the cut's ribbon is GideonTrail;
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
  - 30 s cooldown. Its own icon (`assets/ui/icons/sun_sigil.svg`).
  - On use, a gold sun flashes at the chest: a depth-tested sprite, no Light3D, never pure white (Color(1.0, 0.7, 0.26)).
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
- `--only=gideon_drops,boss_gems` on e96c4cce: **174 ok, 0 FAIL**, ALL TESTS PASSED, 0 script or shader errors. The drops group alone gives 73/0. It covers:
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

## Accepted minors
- **Pommel touches the hip.** During the cut the sword's pommel end passes 1.3–2.6 cm into the hip/belt for 6 frames (0.08–0.13 s and 0.35–0.37 s of the 1.0 s cut). It is 30 cm behind the hand, inside the body's silhouette at the game camera, and the coordinator accepted it as a minor.
- **Three rings in `drop_floor/` and `drop_close/`: fixed after these takes, in cf500d09.** The drop makes only two pickups, Dawnbreaker and the Sun Sigil. The take logs list exactly those two on every frame. There is no stock enemy loot here, since nothing dies in this take. The extra ring is the drop's own gold `drop_glory` (a column, an expanding shockwave and sparks): it was drawn at the requested spot, but `Pickup.spawn` scatters each item by up to 0.8 m. So around the sword, the gold shockwave stood off its stock legendary ring (the persistent ring and beam every legendary has), and the gem's gold was off the gem. The gold is now drawn on the landed pickup, so it is concentric with the legendary ring and its column merges with the beam. The two drop takes will be re-taken after the co-op window.
- **Where the drop lands.** The sword lands at `at + (-1.4, 0, 0.9)` and the gem at `at + (1.4, 0, 0.9)`. A hero standing within about 1.2 m of either takes it at once, as with any loot. The story passes Gideon's knelt spot.
- **The white-gold ring and starburst on the struck foe** (the Dawn Arc cut, the riposte) are the stock heavy-blow and crit look (ElementHit). Every heavy blow and crit in the game has them; they are not part of these pieces. The struck foe's pale tint is the stock stun look.
- **Gem window and cooldown scale with the gem.** The window grows +0.04 s a gem level, and the cooldown takes the game's usual cooldown cuts (gem level, cooldown stats), as every gear skill does.
