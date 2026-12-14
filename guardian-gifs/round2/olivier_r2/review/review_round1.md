# Olivier round 2: independent visual review

OUT = C:/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_r2/rev/out

Scope: all 21 z8 clips (a 12-frame strip of each, plus full-size frames and crops of anything suspicious), olivier_silhouettes.jpg, olivier_siliou.txt, the showcase contact sheet, and overview strips of olivier_showcase.mp4 and olivier_phone.mp4. The cursed_* clips are not in this cut. olivier_phone.mp4 is captioned "cursed ...", but at phone size the cursed form looks the same as the normal form.

## Verdict: FAIL (2 HIGH)

## HIGH
1. **death, 0.0-0.30 s: pale light and glow on him.** At the start of the death clip a bright white-yellow hot spot flares behind the ledger. By 0.25 s his whole robe is washed out near-white by a light at his position, and the floor and wall around him light up. This breaks "no holy light, no self-glow". There is also a flat white blob to his left at 0.0 s that reads as a shell or sheet. The purple crystal light at his feet from about 0.4 s looks like the game's stock loot drop.
   Frames: OUT/death_crop_0-1.jpg (tiles 1-4), OUT/death_crop_0.0_zoom.jpg, OUT/f_death_0.25.jpg, OUT/f_death_0.05.jpg
2. **bankrupt (all three outcomes), floor transition: a glowing floor grid.** When the arena changes back from the gold or dark floor to the normal tiles, pale pink-white X lines light up at every tile corner across the whole floor. It reads as a glowing grid or render glitch, not as ink.
   - bankrupt_his_half_doomed 3.8-3.9 s: OUT/f_bankrupt_his_half_doomed_3.85.jpg, OUT/halfdoomed_3.2-4.0.jpg (tiles 7-8)
   - bankrupt_hero_heavier_crushed ~3.5 s: OUT/strip_bankrupt_hero_heavier_crushed.jpg (tile 8), OUT/f_bankrupt_hero_heavier_crushed_3.55.jpg (red seam grid on the dark floor)
   - bankrupt_balanced_by_throws ~3.7 s: OUT/strip_bankrupt_balanced_by_throws.jpg (tile 6), OUT/f_bankrupt_balanced_by_throws_3.7.jpg

## MED
3. **sweep vs twin_pans read the same** (silhouette IoU 0.948, flagged). Both have the same horizontal low wind-up of the pole and the same thin gold-to-green ribbon arc at floor level around his feet. Twin pans only sets itself apart late, when the seals land (about 1.4 s or later). The first beat needs a different prop path or trail.
   sweep 0.8-1.2 s: OUT/sweep_0.8-1.2_crop.jpg. twin_pans 0.6-1.0 s: OUT/twinpans_0.6-1.0_crop.jpg
4. **tithe vs ledger_flick read alike.** Both lay the same black ink lane with gold glyphs from him toward the hero. Tithe's lane is longer and he raises a quill-dagger, but at z8 the floor effect is the same.
   tithe 0.9-2.0 s: OUT/strip_tithe.jpg. ledger_flick 1.0-2.6 s: OUT/strip_ledger_flick.jpg
5. **Flat, untextured figures in many clips.** Faceless tan blobs and blue-grey witch-hat figures appear in compound_interest, garnishment, collateral, compounding_toll, audit, judgement, every bankrupt clip and death. They read as clay or placeholder models next to the textured hero and boss. If they are Olivier's summons (debtors or auditors), this is HIGH. If they are harness stand-ins, ignore it.
   OUT/f_compound_interest_0.3.jpg, OUT/f_garnishment_2.0.jpg, OUT/f_bankrupt_his_half_doomed_3.5.jpg
6. **compounding_toll, ~0.5-1.5 s: floating gold disc above the halo.** A second gold ring or coin hangs above his halo with no support. The rest of the 5.8 s clip shows almost no readable effect at z8: he mostly repositions. The attack is weak to read.
   OUT/f_compounding_toll_1.0.jpg, OUT/strip_compounding_toll.jpg
7. **Floor Balance stand (phase3_bankrupt, collateral, garnishment, bankrupt clips, death): pans read chartreuse.** The pans are pale yellow-olive and the base is a saturated teal-green with camo blotches. They read closer to lime/chartreuse than tarnished brass.
   OUT/crop_floorscale_phase3_2.5.jpg, OUT/f_phase3_bankrupt_2.5.jpg
8. **audit, ~1.3-1.4 s: a pale translucent sheet.** A large flat, translucent pale-yellow wedge wraps the hero, with small white translucent triangles beside it. It reads as a flat pale card or glow. It may be the hero's stock sword trail; if it is Olivier's, fix it.
   OUT/f_audit_1.36.jpg, OUT/audit_1.05-1.4.jpg (tiles 6-8)

## LOW
9. **Big hanging pan (bankrupt clips): reads as painted camo.** It is mustard-orange with a noisy green camo pattern, so it reads as paint rather than aged metal. It is not lime. Its chain runs up off-screen, so it does not read as floating. OUT/crop_bigpan_halfdoomed_2.0.jpg
10. **Sweep and twin_pans ribbon trails are a thin, flat, fairly saturated yellow** (borderline lemon at the bright end) and look sticker-like. OUT/twinpans_0.6-1.0_crop.jpg
11. **foreclosure, ~2.1 s: the wax seals are a bright orange-red, not oxblood,** and sit on flat olive square decals that look stuck on. The spikes themselves read as 3D. OUT/f_foreclosure_2.1.jpg
12. **gilded_wings, 1.0-2.3 s: the shed feathers lie flat on the floor as olive cards** and read like leaves or stickers. OUT/f_gilded_wings_1.24.jpg
13. **weighing_slam, ~1.2 s: a few impact coins are pale lemon-yellow** among the tarnished and verdigris ones. OUT/f_weighing_slam_1.2.jpg
14. **judgement, ~2.0 s: the ink lane runs through the dining table** (decal over the prop). OUT/f_judgement_2.0.jpg
15. **hook, 1.2 s: seen edge-on, the halo looks like it sits into the crown of the head.** This is minor and only visible in a close crop. OUT/arm_hook_1.2.jpg

## Answers to the brief's questions
1. **Reads at z8:** most attacks read clearly and differently: slam star sigil, hook lane and chain, coin spray, foreclosure spike pads, interest multiplying sigils, judgement lane plus weights, gilded wings ring and feathers, and the three bankrupt outcomes. The pairs that read the same are sweep / twin_pans (MED 3) and tithe / ledger_flick (MED 4). compounding_toll reads weakly (MED 6). The bankrupt stamp / crush IoU flag (0.896) is acceptable in motion, because the outcomes differ clearly (gold floor vs dark floor and crushing pan).
2. **Armour, sleeves and robe:** in crops of raised and bent arms (tithe 0.45, hook 1.2, compound_interest 0.85, gilded_wings 0.6, weighing_slam 0.6, foreclosure 1.1, coin_spray 0.6; OUT/arm_*.jpg) I saw no open sleeve, cut edge, notch or missing forearm.
3. **White or pale glow:** yes, at death 0.0-0.3 s (HIGH 1), plus a possible pale sheet in audit (MED 8). I saw no glow on him at hits, casts or breaks in the other clips. The halo stays a non-emissive gold ring.
4. **Lime, floating props and stickers:** chartreuse-leaning floor Balance (MED 7); lemon-ish trails and coins (LOW). Floating prop: the disc above the halo in compounding_toll (MED 6). Sticker-like: ribbon trails, foreclosure seal squares and wing feathers (LOW).
5. **Broken or cheap:** the glowing tile-corner grid in the bankrupt transitions (HIGH 2) and the untextured figures (MED 5). The gold floor in his_half_doomed is raised, bevelled 3D tiles and does not read as paint. I saw no foot sliding and no props through the face.
6. **Elbows and wrists:** no wrist breaks or forearm candy-wrapping seen at z8 or in the crops. Joints hinge plausibly.
