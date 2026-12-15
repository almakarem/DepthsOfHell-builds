# Old art still on screen (DoH_icons, hotbar-icons, 2026-12-16)

A read of the code for every picture the player still sees as an SVG, a flat
shape, a code-drawn glyph or a unicode symbol. Sizes are in the HUD's
1280x720 units (u); at 1080p multiply by 1.5 (px@1080).

Already painted (PNG in assets/ui/icons/skills/): every gem, every synergy,
the attacks and dash, potions, key, Curse, Soul Crystals, the 7 Sin
families, the 16 status icons, the consumables. The SVG loads for those are
only fallbacks that never fire.

## Priority picks (what a player actually looks at)

1. **Gem badge in the bag**: the small flat SVG symbol on every gem (22 element/kind SVGs, ~21 px at 1080p). Needs tiny-size painted glyphs, not the 256 px icons.
2. **Minimap marks**: exit, Guardian, Merchant, vault, loot, player arrow (code-drawn dots and shapes).
3. **Elite affix chips** on rare/champion nameplates (12 SVGs, 24-36 px).
4. **Journal page** (journal_page.svg): 3:4 art stretched into a near-square box (distorted, ~1.4x wide).
5. **Title sigil** (title_sigil.svg): title, loading, end screens, behind the Character doll.
6. **◆ Soul Crystals** in shop, forge, stash, Character panel, messages (the HUD already uses the painted crystal).
7. Small extras: Luvart hint glyphs, vault hourglass, codex pips/marks, forge ★ and ◀ ▶.

## 1. Minimap (scripts/ui/minimap.gd)

Panel 220x220 u top-right (hud.gd:370-377); one cell (4 m) = 6 u (minimap.gd:12). Big map scales map-space marks 0.4-4x (:189-191), loot icons keep their size. Fed by the floor layout (cells, lava, exit, boss), marker_guardian / marker_merchant nodes, the vault node, groups secret_walls / enemies / loot, Coop.teammate_marks() (:126), and the hero's position/facing (hud.gd). There is **no** chest, shrine, door or key marker; "exit" is the stairs/portal.

| Kind | Marks | How drawn now | Size (u) | Colour | Line |
|---|---|---|---|---|---|
| Room cell | explored room floor | filled square | 6x6 | (0.68,0.52,0.62) | minimap.gd:238 |
| Corridor cell | explored hall | filled square | 6x6 | (0.5,0.4,0.48) | :238 |
| Lava cell | lava | filled square | 6x6 | orange (0.8,0.3,0.05) | :236-238 |
| Exit | stairs / portal (hidden on boss floors) | filled circle | r 4 | gold open, dull red shut | :251 |
| Guardian | floor Guardian | filled circle + ring | r 4.5, ring r 6.5 | red, orange ring | :256-257 |
| Lost Merchant | wandering merchant | filled circle + ring | r 4, ring r 6 | violet, gold ring | :262-263 |
| Secret wall | cracked wall (Seer's Eye) | two-pass line | 6 long, w 4/2 | dark violet / lilac | :271-272 |
| Enemy | live mobs within 18 m | dot | r 1.8 | red | :279 |
| Teammate | co-op hero | black disc + seat-colour dot | r 4 / r 3 | seat colour | :287-288 |
| Player | the hero, facing | triangle | ~10x8 (x1.6 big map) | cream | :323 |
| Loot rare | rare gear on the floor | square in square | 6 / 4 | rarity colour | :372-373 |
| Loot epic | epic gear | diamond + outline | 10x10 | rarity colour | :375-378 |
| Loot legendary | legendary gear | 5-point star | r 6 | rarity colour | :380-387 |
| Loot cursed | cursed gear | X cross | ±4 | rarity colour | :389-392 |
| Vault | timed vault (pinned to edge when off-view) | disc + ring + hourglass; red X sealed | r 8.5 | gold, pulsing red near end, grey spent | :340-361 |

The Map button (hud.gd:379-390) is text only ("Map", 58x24 u).

## 2. Large SVG art

| Asset | SVG size | Shown | Box (u) | px@1080 | Note |
|---|---|---|---|---|---|
| assets/ui/title_sigil.svg | 800x800 (1:1) | Title screen, screens.gd:245 | 680x680 | 1020 | alpha 0.55 pulsing |
| | | Loading screen, screens.gd:589 | 440x440 | 660 | alpha 0.25 |
| | | End of run, screens.gd:784 | 600x600 | 900 | alpha 0.18 |
| | | Character panel behind the doll, character_panel.gd:187 | 212x212 | 318 | alpha 0.08 |
| assets/ui/journal_page.svg | 900x1200 (3:4) | Journal popup, screens.gd:684 | 680x644, STRETCH_SCALE | 1020x966 | **stretched**: 3:4 art in a ~1.06:1 box. A new page should be ~1.05:1, or the code should keep aspect |

Also SVG, for completeness: dialog portraits assets/ui/portraits/<who>_{mouth0,1,2,blink}.svg (512x512, shown 288 u = 432 px, dialog_box.gd:15/69-74), and the hub floor decals summoning_circle.svg / gate_cross.svg (3D, hub.gd:224/238).

## 3. Gem symbols in the bag and sockets

- ItemArt.draw_item (item_art.gd:188) -> draw_gem_item (:219): the rendered stone assets/ui/items/gem_<element>.png, then **always** the flat SVG symbol over its corner (:225-229), from Skills.glyph_path -> glyph_of (skills.gd:94-103): `assets/ui/icons/<Skills.ICONS[id] | BossGems.ICONS[id] | element | gem>.svg`. The comment there: the painted 256 px icon "turns to mud at badge size".
- Badge = 0.9 x r, r = 0.36 x slot side => ~0.32 x the slot, bottom-right, 2 u in. Bag cell 44 u => **~14 u = ~21 px at 1080p**. Same in shop/stash rows, forge, Character list, reward wheel. "Lv N" in font 11 top-left.
- Socketed gems (bag sockets, equipment slots, HUD gem badge) draw the stone only, no symbol.
- SVG symbols reachable as gem badges (22): air, arrow, buff, crit, dash, death, electric, fire, gem, heal, holy, ice, intellect, physical, poison_smoke, potion_mana, shield, speed, spirits, strength, void, water.
- Mapping (skills.gd:31-40, boss_gems.gd:40): frame_skip/speed_booster -> speed; defence_barrier/ash_ward/great_seal -> shield; berserk/str_booster/behemoths_gluttony -> strength; holy_light/vessels_vigil -> heal; int_booster -> intellect; crit_rate/bulls_eye/non_serviam -> crit; chaos_trail -> poison_smoke; volley/pierce -> arrow; the three spirits -> spirits; grave_call -> death; cinder_brand -> fire; seers_eye -> void; quickening/horn_rush -> dash; soul_siphon -> potion_mana; butchers_fork -> physical; verriers_edict/false_halo -> holy; forced_ascension -> air.
- Still code-drawn: the reward wheel's hub gem (ItemArt.draw_gem r 16 u, reward_wheel.gd:380); jewelry without a _bag render (item_art.gd:155-183; not checked whether any lacks one).

## 4. Other old pictures still shown

### SVGs that render
| What | Where | Size | Line |
|---|---|---|---|
| Elite affix chips | rare/champion nameplates; icons from elites.json: fire, curse, shield, void, holy, ice, poison_smoke, crit, spirits, air, speed, death | 16-24 u (24-36 px) | elite_plate.gd:12, 84, 104-111 |
| Synergy toast, gems sharing an icon (the three Spirits) | HUD synergy banner, forced to the element SVG | 44 u (66 px) | hud.gd:~995 |
| Sins screen, empty pledge slot | curse.svg at 25% alpha | 58 u (87 px) | sins_screen.gd:144 |

### Code-drawn
| What | Where | Size | Line |
|---|---|---|---|
| Vault hourglass | HUD under the minimap | ~24-36 u tall | vault_clock.gd:145-170 |
| Luvart hint glyphs (shield, thread, sister, pew, grid, wind, bell, anchor, eye, sun, shadow, scythe, dash, drop, smoke, rope, ring, halo) | Luvart fight hint box | 26 u (39 px) | luvart_hud.gd:144-147, HintIcon :376+ |
| Synergy chain link | synergy toast; between socketed gems | 24x44 u | hud.gd ChainGlyph; item_art.gd:263-311 |
| Socket "+" | socketing mode on gear | r 8-10 u | character_panel.gd:370-383 |
| Socket rings / empty sockets | bag, slots, HUD gem badge | per piece | bag_grid.gd:392-396, item_slot.gd:187, character_panel.gd:726-737 |
| Shattered crack | broken gear in the bag | slot size | item_art.gd:245-250 |
| Controller/keyboard glyphs | potion bar, attack slots, dialog, prompts | 15-22 u | ui_draw.gd:477-575, ui_glyph.gd:95-156 (keep: these are input prompts) |
| Elite plate horns/studs, reward wheel pointer/bulbs, divider diamonds | frames | small | elite_plate.gd:147-165, reward_wheel.gd:374-385, ui_draw.gd:155 |

### Unicode used as icons
| Symbol | Meaning | Where |
|---|---|---|
| ◆ | Soul Crystals | shop prices (shop_list.gd:231, 262), Character panel stash/purse/sell (character_panel.gd ×12), forge (forge_column.gd ×8), Sin recant (sin_offer.gd:97), death toll (screens.gd:655), choice boxes and messages (main.gd, infinite_mode.gd, coop_*.gd, stash.gd, respec.gd) |
| ◆ / ◇ | filled / empty socket in item tooltips | item_art.gd:413-415 |
| ★ | forge affix rank | forge.gd:87 |
| ● ○ | forge crack pips, codex tier pips | item_art.gd:435, forge_column.gd:299, codex_screen.gd:251 |
| ✦ / ✔ | codex "new" mark / deed done | codex_screen.gd:19, 246, 262, 270 |
| ■ □ | hold-to-activate bar (hub summoning circle) | hub.gd:707 |
| ◀ ▶ | forge prev/next buttons | forge_column.gd:88, 99 |

## Status icons with no picture of their own yet

The new status bar uses stand-ins for these (data/statuses.json):
- **Anointed** (Luvart's holy water buff): uses holy_light.
- **Bleeding** (enemy, from bleed blows): uses status_rot.
- **Soaked / wet** (enemy, Conductive Tide wave): uses status_chilled.
- status_frozen is in the game but nothing in the code freezes yet (chill shows as Chilled).
