# Circle 1-3 mobs and Olivier's adds: which Tripo base each one wears (approved to build 2026-12-15, with the answers below)

Every regular mob in `data/mobs.json` that spawns in Circles 1-3 (dungeon_generator MOB_TABLES), plus Oathbreaker,
Sister Madeleine, the Penitent Sister summon and Olivier's fight adds. Variants are made in Blender from the base:
recolour (texture hue/value shift, masked where needed), fitted pieces (helmet, hood, tabard, chains, belly), and the
held weapon on the hand socket. Each base gets its own rig and clip set; variants share the base rig and clips, plus
attack clips for their weapon where it differs. Base rigs and clips first, then the variants.

## Circle 1 (floors 1-1 to 1-5)

| Mob (id) | Base | Variant | Held | Attacks to key (game camera must tell them apart) |
|---|---|---|---|---|
| Damned Minion (skel_minion) | MB1 skeleton | as modelled (rags, chains) | rusted short blade R | slash (diagonal) |
| Damned Warrior (skel_warrior, x1.12) | MB1 skeleton | rusted kettle helm + one pauldron (Blender) | axe R, small round shield L | chop, jump chop |
| Damned Rogue (skel_rogue) | MB1 skeleton | dark rag hood + scarf, darker bone tint | two daggers | lunge stab, cross cut |
| Imp (imp, x0.8) | MB10 imp | as modelled | none | spit (throw), claw; fly/hover + wing flaps |
| Fanatical Cultist (cultist) | MB2 robed man | robe recoloured blood red / black, hood up | dagger R, open spellbook L | bolt (shoot), hellfire (raise) |
| Lost Soul (lost_soul, x0.95) | MB7 legless ghost | as modelled, slight blue-white | none | wail; float/drift |
| Damned Huntsman (huntsman) | MB6 lean wanderer | leather hood up, quiver on the back | crossbow | shoot, volley |
| Fallen Reaver (reaver, x1.15) | MB5 brute | iron pauldron + chain over the chest | two-handed axe | cleave (overhead), rush (charge) |
| Oathless Knight (knight, x1.05) | MB4 knight | as modelled, torn black tabard | sword R, round shield L | slash, shield bash |
| Blighted Druid (druid) | MB2 robed man | robe recoloured moss green, bramble crown | gnarled staff | mend (raise), bramble (long cast) |
| Oathbreaker (oathbreaker) | MB6 lean wanderer | torn knightly tabard, broken chains on the wrists | broken sword R | rend |
| Sister Madeleine (madeleine, x1.08, miniboss) | MB3 nun | white wimple trim, rosary, richer habit | censer on a chain R | censer swing, censer spin, rosary cast, hymn, pray, incense (6 own clips) |

## Circle 2 (floors 2-1 to 2-5)

| Mob (id) | Base | Variant | Held | Attacks to key |
|---|---|---|---|---|
| Storm Harpy (harpy, x0.95) | MB11 harpy | as modelled | none (talons) | dive, rake; fly + wing flaps |
| Watcher of the Law (watcher) | **keep classic** | floating eye in a cage: no base fits | - | - |
| Executor of Sentences (executor, x1.3) | MB5 brute | executioner's hood, leather apron | huge axe | behead (overhead), sweep |
| Tormentor (tormentor, x1.05) | MB6 lean wanderer | jailer: keys and chains on the belt, hood down | meat hook on a chain R, iron gaff L | hook (throw), lash |
| Soldier of the Law (soldier) | MB4 knight | recoloured court livery (blue-grey tabard over the plate) | spear R, tower shield L | thrust, shove |
| Gloom (gloom, x0.55) | MB7 legless ghost | recoloured near-black shadow, faint eyes | none | brush; float |

## Circle 3 (floors 3-1 to 3-5)

| Mob (id) | Base | Variant | Held | Attacks to key |
|---|---|---|---|---|
| Mired Soul (mired_soul) | MB7 legless ghost | mud recolour (brown-grey, wet dark hem) | none | grasp (raise), claw |
| Swill Hound (swill_hound, x0.8) | MB8 hound | as modelled (genitals removed) | none | lunge, bite (snout forward 0..+25 deg at bite peaks) |
| Rain Wraith (rain_wraith) | MB7 legless ghost | pale sleet recolour, hood (Blender) | none | sleet (shoot), touch |
| Penitent Sister (penitent_sister) + summon | MB3 nun | as modelled (less gloss) | none | charge, claw |
| Flagellant (flagellant) | MB5 brute | DARK SACKCLOTH penitent's hood (never a tall white pointed hood: it read as KKK), welts painted on the back; scaled to about 1.85 m; kept simple, its own Tripo model comes in batch 2 | knotted scourge R | scourge (chop), whip (horizontal) |
| Candle Bearer (candle_bearer) | MB2 robed man | brown hood as modelled | pole crowned with tapers | kindle (raise), candle (chop) |
| Glutton (glutton, x1.25) | MB5 brute | enlarged belly (Blender), stained bib | none | belly (slam), maul |
| Maw (maw) | **keep classic** | a mouth in the floor: no base fits | - | - |
| Larder Rat (larder_rat, x0.7) | MB9 rat | as modelled (debris removed) | none | nibble (bite + lunge, snout forward at peaks) |
| Confessor (confessor) | MB2 robed man | black cassock recolour, purple stole, hood deep | rod with a silver cross | confess (long cast), rod (chop) |
| Reliquary Mimic (reliquary_mimic) | **keep classic** | a box with legs: no base fits | - | - |
| Hollow Cherub (hollow_cherub) | **keep classic** | plaster baby with little wings; MB10 would read as an imp | - | - |
| Drowned Monk (drowned_monk, x1.1) | MB2 robed man | bloated grey-green recolour, weed strands, hood back | bronze censer on a chain R | drown (raise), censer (chop) |
| Ossuary Swarm (ossuary_swarm, x0.55) | MB1 skeleton | as modelled, no weapon | none | rattle |
| Possessed (possessed, x0.95) | MB7 legless ghost | dark violet recolour, nun's veil rags (from MB3's veil) | none | shade (shoot), touch |

## Olivier's fight adds

| Add | Base | Variant | Held | Clips |
|---|---|---|---|---|
| Debt Collector | O-M1 | as modelled | O-M1 sack | idle, walk, run, sack swing, grab/steal, hit, death |
| Beggar Soul | O-M2 | as modelled | Olivier's bowl/coin as now | idle, walk, plead (kneel, hands up), hit, death |
| Miser (weights) | O-M1 | verdigris recolour, no sack | none | walk, push (shoulder to the weight), hit, death |
| Waster (weights) | O-M2 | verdigris recolour | none | run, fling, hit, death |

## Not mobs: story characters
R Ruth, T Talitha: idle, walk, run, talk/gesture. WK Whole Knight: the same plus a basic combat set (guard, slash, thrust, block, hit, death; his weapon and halo are Blender props).

## What this means for the clip sets

| Base | Rig | Shared clips | Weapon / kind clips |
|---|---|---|---|
| MB1 | humanoid | idle, walk, run, hit, death | 1H slash; axe chop + jump chop + shield; dual-dagger lunge + cut; rattle |
| MB2 | humanoid, robe panels | idle, walk, run, hit, death | 2 casts (shoot, raise), long cast, dagger stab, 1H chop (rod/candle), censer chop |
| MB3 | humanoid, robe panels, veil | idle, walk, run, hit, death | charge, claw; Madeleine's 6 censer/prayer clips |
| MB4 | humanoid, plate | idle, walk, run, hit, death | sword slash + shield bash; spear thrust + shield shove |
| MB5 | humanoid, kilt | idle, walk, run, hit, death | 2H overhead + sweep; rush; scourge chop + whip; belly slam + maul |
| MB6 | humanoid | idle, walk, run, hit, death | crossbow shoot; hook throw + lash; rend |
| MB7 | ghost (spine + hem chains, no legs) | float idle, drift, fast drift, hit, death | wail, claw/touch, grasp, cast |
| MB8 | quadruped | idle, walk, run, hit, death | bite, lunge |
| MB9 | quadruped + tail chain | idle, walk, run, hit, death | bite, lunge |
| MB10 | humanoid + wings + tail | idle (hover), walk, fly, hit, death | spit, claw, wing flaps |
| MB11 | humanoid + wings, bird legs | idle, walk, fly, hit, death | dive, rake, wing flaps |
| O-M1 | humanoid, hunched | idle, walk, run, hit, death | sack swing, grab, push |
| O-M2 | humanoid | idle, walk, run, hit, death | plead, fling |

## Answers (coordinator, 2026-12-15)
1. Watcher, Maw, Reliquary Mimic and Hollow Cherub stay classic; the first three get their own Tripo models in batch 2 (X1-X3).
2. Oathbreaker: broken sword in the right hand (may change).
3. Madeleine on MB3 in this batch, after the regular MB3 clips pass.
4. Miser and Waster: verdigris recolours of O-M1 / O-M2, kept as reusable variants (they are also Circle 4 floor mobs).
5. Flagellant: dark sackcloth hood, simple; its own Tripo model comes in batch 2 (X4-X9).
