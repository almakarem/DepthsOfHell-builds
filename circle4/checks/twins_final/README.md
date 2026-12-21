# Avarice Twins: final showcase (4-2, the real fight)

Working branch `tripo-rigs-twins` (miser + waster merged; not merged anywhere else).
Commits: f24ad573 (merge), 84880f09 (tug, death sack, finish fix, showcase flags), 400010bb (showcase staging).

## twins_showcase.mp4
In-game, 60 fps with audio, 1280x720, zoom 8. The hero and his sword are hidden (`--hide_hero=all`). Floor 12 (4-2), refectory, open spot.
Order of play (fight time; mp4 time = fight time):
- Miser: twin_hook 6.3, twin_rake 8.2, hoard_shield 10.0.
- Waster: gold_hurl 17.4, coin_spill 19.4, sack_slam 21.7.
- Together: tug_of_war 25.3, with the chain between them.
- The Waster is brought down at 32.5. The Miser enrages, takes up his moves and roars.
- The Miser then uses the Waster's moves: gold_hurl 37.3, coin_spill 39.0, sack_slam 42.3.
- The Miser dies at 45.8, and the Waster dies with him; he stays where he lies.
- "regroup" entries are cuts that put both back in the open floor.
- Per-clip timings for both twins are in timeline.txt.

## Waster tug wind-up (k12)
- He leans well back on the chain, and the sack is swung round behind his back (left arm behind, low).
- Silhouette IoU, tug wind-up against the hit recoil: 0.839 at k10, now no longer in the most-alike list. The top pair is now roar:windup~hit:held at 0.837.
- 0 past-cap frames; no limb fails; foot slide 0.
- The sack never comes within 0.5 m of his head (none within the probe reach). Body-sack is at least 20 cm.
- Max step 1.8 deg; loop seam 1.0 deg.

## Waster death sack (k12)
- He lets go of the sack at f20. It falls under gravity and its lowest point reaches the floor at f51 (0.007 m).
- It tips onto its broad side (f51-f59) and rests at 0.004 m from f55 to f144.
- Its centre xy stays at (1.003, -0.137) from f51 to f144: 0.000 m of slide on the floor. Before, it slid about 1 m from f30 to f75.
- It lands beside the body: body-sack minimum is 8.2 cm (at the release). FLOOR_TOTAL is 0.
- Seen in game: the sack lies beside the downed Waster throughout (key_frames_tug_down_both_deaths.jpg).
