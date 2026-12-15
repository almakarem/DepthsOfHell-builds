# Batch 1 Tripo models: raw mesh coverage audit (before rigging)

Tool: `tools/mob_tripo/raw_audit.py` on DepthsOfHell branch `tripo-mobs` (read-only on the .glb).
Sizes are at each model's game size from MODEL-SPECS (beasts by body length).
`montage1.jpg` / `montage2.jpg`: all 17, six views each (front, back, side, side, game 3/4 from above, low 3/4).
**Red = you are looking at a backface (into a one-sided shell). Green = background.** `<code>_seethru.jpg` is the full-size sheet, `<code>_audit.json` the numbers.

The post-rig audit (`handoff/tools/mesh_audit/audit.py`: arm loss raw vs rigged, raised-arm coverage) runs per model at gate A and before READY.

| Model | Tris | See-through (red share, worst view) | Floating / split parts | Open shells & holes | Fix in mesh prep |
|---|---|---|---|---|---|
| MB1 skeleton | 15.9k | 5 % low 3/4: inside of the loincloth | 1 bit 8.5 cm² by the left hand (2.4 cm off); 105 tiny islands (ribs, chain links, as designed) | loincloth one-sided | AMSA's known tiny floating bits: delete; give the loincloth a back (solidify) |
| MB2 robed man | 15.1k | 0 % | both hands are separate islands 1.2 cm from the sleeves | sleeve/neck openings only (inside the robe) | bind hands whole to the hand bones; check the sleeve cuff covers the gap in bends |
| MB3 nun | 14.9k | 5 % low 3/4, 1 % front: inside of the veil by the face and the hem | **no legs**: bare feet are islands 6-8 cm below the open hem; hands 1.3-1.7 cm off the sleeves | hem open (619 cm), veil one-sided | build shins under the robe (feet otherwise float when she walks); solidify veil edge; AMSA's gloss fix (raise roughness) |
| MB4 knight | 18.3k | 0.1-0.6 % | 2 plate pieces at the elbows 1.2 cm off | plates are shells over a body: check under raised arms at gate A (Gideon rule) | arm coverage audit after the hand swap |
| MB5 brute | 16.1k | 3 % low 3/4: inside of the kilt | body is 3 layered shells (torso, legs, kilt) 1.4-1.7 cm apart; 3 tiny bits | kilt one-sided | kilt back; for the Glutton variant enlarge the belly |
| MB6 lean wanderer | 16.0k | 0 % | none | only small eye/mouth openings | none needed |
| MB7 legless ghost | 11.0k | **10 % low 3/4, 4-5 % front**: tattered hem strips | none | hem tatters one-sided (35 % of hem area) | solidify the tatters (one-sided is visible from the game camera in a turn) |
| MB8 hound | 16.9k | 0 % | none | 2 small eye holes | AMSA's known fix: remove the genitals |
| MB9 rat | 7.2k | 1 % sides: fur cards on the back | 212 tiny islands (whiskers, fur cards, claws) | fur cards one-sided | AMSA's known tiny floating bits; fur cards double-sided material |
| MB10 imp | 15.3k | **4 % front, 6.5 % low**: the back of each wing membrane and the loincloth | none | wing membranes one-sided | solidify membranes (they flap: both sides show) |
| MB11 harpy | 18.8k | 3 % front, 5 % low: inside of the skirt | left foot is its own island 2 cm off the leg; 2 wing-root plates 1 cm off | skirt one-sided | weld/bind the foot to the shin; skirt back |
| O-M1 debt collector | 15.2k | 2 % back: an ear tip | 3 small bits by the monocle/quill (6-10 cm²) | small | delete or bind bits |
| O-M1 sack | 4.2k | **10 % game camera**: open neck of the sack | 2 tiny | sack neck open | cap the neck inside |
| O-M2 beggar soul | 10.9k | **7 % low, 3 % sides**: torn sleeves and hem | legs (7700 cm²), both feet and both hands are separate islands 1.5-2.5 cm off | rags one-sided | bind parts whole; backs on the rags |
| R Ruth | 27.1k | **16 % front, 14 % low**: the whole inside of the cloak, plus the eyes | none | cloak one-sided | cloak lining (solidify + inner paint); eye sockets |
| T Talitha | 30.0k | 0-0.5 % | both hands 1.2 cm off the sleeves | none | none needed |
| WK whole knight | 40.8k | 0.6 % front | a 1750 cm² hip plate 1.5 cm off, 5 small tasset bits | plate shells: Gideon rule at gate A | bind plates whole to their bones |

Reading the table:
- "Floating" = an island more than 1 cm from everything else. Most of these are layered clothing or hands modelled as their own piece, which is normal for Tripo and is handled by binding each island whole to one bone. The ones that would float in the air when the body moves are called out in the Fix column (MB3's feet, MB1/MB9 debris).
- The "holes" counted in the json are mostly the openings where one piece goes into another (neck, sleeves, hems). The only big ones that show are the open hems, the sack's neck and the one-sided cloth listed above.
- No model has Gideon's hollow arm (one-sided armour with nothing inside) in the raw file; MB4 and WK are re-checked after the rig.
