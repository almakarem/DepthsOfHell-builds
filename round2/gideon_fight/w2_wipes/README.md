# Gideon fight 2: the Hand of Heaven's two wipes (W2, gideon-fight-wipes)

Branch `gideon-fight-wipes` @ 03db7a90 (pushed). Merges in gideon-fight 64899270, gideon-fight-story c02e3300 (field arena + story) and gideon-fight-drops 71ed3a2d (Dawnbreaker and the Sun Sigil).
Takes are game-camera z8 in W1's field (`--arena=field --phase=2 --hud --bar=1`), with real far_points. A refectory take (floor 12 seed 52) for the fallback path is still to come. 1280x720 clips (crf 30, sound) and full-size PNG stills.
Captures suppress the hero's level-up and curse level-up FX. In the clips and stills, `level-up look off (captures only)` means the take driver unhooks the hero's level-up ring and flash, and gives his kill no rewards (no XP, no curse points), so the crimson curse level-up ring (Player._curse_from_kill) stays out of his fall. Those are hero-side, shared code (player.gd), AMSA's call later. The game is unchanged; his kill still counts for the objective.

## Ground the Storm (once, at 60% of his bar)
He drives hammer, spear and sword into three of the field's far points (W1's `far_points`; with none, points round his spawn). Each weapon gets a rising gold column and a closing ring, all on one shared 15 s count. Hold Interact about 1 s by a weapon to pull it; a blow on the puller cuts the pull. A pulled weapon flies home (the recall). Meanwhile he fights shield-only (bash, charge, guard) and hunts the puller.

| path | clip | stills |
|---|---|---|
| all three pulled: weapons land at 5.0 s; pulls at 8.3, 11.8 and 15.7 s (he charges the puller, 12.7 s); THE STORM IS GROUNDED at 17.2 s | f_storm_all.mp4 | f_storm_all_*.png |
| one left at zero: THE STORM BREAKS, everyone dies (Final Judgement's kill) | f_storm_wipe.mp4 | f_storm_wipe_*.png (20.2 s: the kill) |
| pull cut by his shield charge: INTERRUPTED | f_storm_cut.mp4 | f_storm_cut_*.png (11.1 s) |
| co-op: a teammate pulls the sword (off screen here, at 6.9-7.9 s), the hero pulls the other two: THE STORM IS GROUNDED at 13.8 s | f_storm_coop.mp4 | f_storm_coop_*.png |

To come (re-takes after the PC is free; the code paths are in the tests now):
- r_storm_all: the same all-pulled storm in the refectory (floor 12 seed 52), where there are no far_points, so he drives the weapons into the fallback points round his spawn.
- f_storm_coop2: the co-op pull with the teammate's sword pull in shot (the camera on the teammate's side), then the hero's two.

## The Unbroken Prayer (once, at 30%; replaces the plain prayer AoE)
He throws the hammer, which sticks in the ground, and sets the shield away from himself, then kneels in a gold sigil. The sigil shows the 12 s count and a Break meter worth 6% of his bar. He heals about 8% over the count. The hammer comes home 3-6.5 s in and, by the self-stagger rule, breaks the prayer. Damage fills the meter, and a full meter breaks it too. Broken means a stagger plus a 5 s damage window. If the count runs out, gold light falls (never white) and everyone dies.

| path | clip | stills |
|---|---|---|
| broken by his own hammer (it comes home at 9.9 s: PRAYER BROKEN, the meter reads BROKEN!) | f_prayer_hammer.mp4 | f_prayer_hammer_*.png (9.9 s) |
| a hero in the hammer's way takes the blow (BLOCKED), prayer goes on | f_prayer_hammer_blocked.mp4 | - |
| broken by damage (the Break meter fills) | f_prayer_damage.mp4 | f_prayer_damage_*.png (7.8 s) |
| count ends: Heaven answers (gold shafts, 16.9 s), everyone dies (17.5 s) | f_prayer_answer.mp4 | f_prayer_answer_*.png |

## W1's field review (b-e fixed here; a is not his)
His death in the after take, at full size: f_hoh_after_030.4s / 030.7s / 031.2s / 032.8s.png (no red pool, no violet loot light, no ring round the hero).
`w1review_<item>_before_after.png` puts W1's f2 take (before) beside the same command run on this branch (after: f_hoh_after.mp4, same seed, same move list, same times). The pairs are halo (2.0 s), rain_rings (4.2), groundstorm_door_shadow (8.6), thunderstep (18.7), kill_flash (30.3) and death_pool (32.5).
- a. The white ring and scene flash at 30.4 s are the HERO's level-up on the kill (player.gd `_on_level_up`, effects.gd). They are not Thunder Step, whose frames hold 0 px at >= 240. These files are shared and untouched; routed by the coordinator.
- b. No red pool: his hit marks and death pool are a dark soot scorch (mobs.json `blood` #170f08cc), and his death chips are dark iron and ash. He drops no stock loot any more (drop_loot off on Gideon and the Hand of Heaven: his reward is GideonDrops' Dawnbreaker and Sun Sigil alone). An earlier after take showed a violet light under his body: that was a stock epic's beam. It's gone in this one.
- c. His warning rim is now a deep, near-opaque gold-amber (0.86/0.5/0.1, a 0.85) instead of pale 1/.7/.3 at .46. Circle warnings (rain, thunderstep, groundstorm, heaven) also get a wide band of their own (0.16-0.34 m) with a dark amber outer line.
- d. The shared telegraph shader is already unshaded with shadows disabled. The faint fill blended over the door's shadow was the problem. The opaque rim and band read there now, and the band rides the warning's own mesh, so FloorClip still cuts it at walls. The rain puddles are fuller and kept off walls.
- e. The halo casts no shadow.

## Tests
Headless (tests/run_tests.gd), 0 script errors:
- Run wt4c on 03db7a90: gideon_hoh_wipes 64 ok, gideon_drops 73 ok, gideon_handoff 15 ok. 152 ok, 0 FAIL, ALL TESTS PASSED.
- Run wt4 on acfeb9ee: gideon_transition 37 ok, gideon_kit 34 ok, gideon_hoh_loco 7 ok, plus the groups above. The 4 FAILs there were Dawnbreaker's, fixed in drops 71ed3a2d and merged since.

gideon_hoh_wipes covers every path:
- storm: all three pulled; one left at zero (the wipe); a pull cut by a blow; a co-op pull (and its kill forwarded to the teammate's PC); he dies mid-storm; the field's far points.
- prayer: broken by his hammer; broken by damage; a hero in the hammer's way; the count ends (the wipe); the 8% heal.
- both wipes kill with every save on (i-frames, a shield, Undying, the Sun Sigil's window held open).
- his shouts, the look checks (halo, soot, rim, band), no stock loot, and his weapons back after each wipe.

## Known limits
- Co-op clients see the host's mirrored ring warning only. The weapons, columns and count are drawn on the host. His earlier throws aren't mirrored either, and a client's mirrored circle warnings lack the rim band.
- Final Judgement's kill (`Gideon.judgement_kill`), used by both wipes, is never a blow. No parry, Sun Sigil, i-frames, shield or Undying saves from it; Undying no longer saves from FJ.
- The crimson ring round the hero at his death in the first after take (kill_flash) was the hero's curse level-up (Player._curse_from_kill), not his; it was in W1's take too. Captures now leave it out (above), and the after take shows no ring at his fall.
- Take driver only: `pull=near` takes the nearest weapon after each pull, so its log says "cut off" when it moves on. The pull events themselves are right.
