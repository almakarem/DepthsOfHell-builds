# Inquisitor clips k2 (bake k2k, tripo-rigs-inquisitor 1fa6532)

Fixes queue_inquisitor_k2 against k17 (761db04). 60 fps, smooth_clips + stance_lock, own clips only.

## Brief items
| item | what changed | evidence |
|---|---|---|
| 1 Family A | roar: arms down/back, chest out, head up, iron low out at his right. pyre: iron straight UP over the hat (brim >= 0.22 m) while the shackle circles at his side (one hand on the iron). confess windup: iron drawn back by the hip; verdict windup: iron upright in both hands (left fist on the haft) over the chest/hat | silhouettes/, sheets/ |
| 2 Family B | verdict: slam, iron head on the floor at his RIGHT foot (dead ahead it cut the robe), short bounce, then the free arm swings out at his side. heat: iron up before his face, head above the brim (0.114 m to the hat), no glow, shackle arm out. chains: shackle swung out in an arc (15 -> 70 deg) while the iron is held up high | attack_page/, sheets/ |
| 3 Free arm (game camera) | verdict: arm straight out at his side from f80; heat: arm out at belt-chest height | attack_page/attack_page_b.jpg |
| 4 Shackle throw | windup back + turn, arm out to the target, chain TAUT (HeroSprings eases the springs off while the clip slides the slot into the fist). In game: angle from straight down >= 80 deg on 17 frames (t 2.35-2.61), >= 70 on 19, then reeled. Iron up behind, away from the hat | ingame/shackle_taut_ingame.jpg, tables/shackle_taut_rows.txt |
| 5 Death | springs stay LIVE (k17's influence fade removed); DroppedProps.FloorLimit lays the chain + cuff on the floor link by link. In game the chain falls limp and lies on the floor; the iron lies flat from t 1.6 | ingame/death_low.jpg (pitch -8 side), death_game.jpg, tables/death_chain_rows.txt |
| 6 dropped_props shared change | before (391d708) / after stills of lilith, malakar, lazarus, lazarus_chained, isaac, evelyn, evelyn_judged, ravus, aria: final stills identical (0-0.01 % pixels), mid-fall differences only timing; none worse | death_drops/ |
| 7 Minor | run: lean 21 + counter-swing, iron up. brand: step starts at 0.26, foot pop 0.115 -> 0.062 m. confess hold differs from idle (IoU 0.47 / 0.41) | tables/pop.txt, silhouettes/ |

## Numbers (k2k, every frame)
| check | worst |
|---|---|
| CAPWARN | 0 |
| prop_gate crossings | 0 faces, every clip |
| prop_gate floor | 0 frames (dead chain counted with its cuff) |
| props to head+hat+brim (>= 0.08) | 0.114 heat, 0.174 verdict, 0.181 splash |
| shackle hand above shoulder | never; highest -0.092 m (chains f106) |
| chain -> head | >= 0.553 m |
| pops | 0.068 death, 0.066 run, 0.062 brand |
| slide | one-shots 0 except death 3.0 / 1.6 cm; run/walk treadmill as k17 |
| limb | 2004 pair-frames, shallow sleeve/cassock (worst 3.8 cm run f0) |
| strut | 13, all the belt chain in death f90-94 (Blender only, spring in game) |
| silhouette IoU vs idle | yaw45 0.44-0.57, yaw0 0.34-0.56 (siliou.txt) |
| Isaac rosary before/after | identical (0.254 m, 37.0/37.1 deg, walk 5.4); an early k2 taut version DID change it, fixed by limiting taut to shackles | ingame/rosary_ba_k2.jpg |
| Godot tests (16 groups, --retries 0) | all pass, 0 SCRIPT ERROR |

## Self-review (one fresh reviewer, sheets + checklist only) - OPEN flags
The reviewer passed: verdict slam, death (limp chain, iron flat), shackle throw (taut held), other Guardians' drops, rosary, no floor/pops. It FAILED, and I agree these are real and NOT yet fixed in k2k:
1. brand f58, confess f99 and verdict f99 read alike at yaw 45 (iron diagonal down to screen-left, shackle arm out); closest IoU confess/verdict 0.75.
2. pyre is one-handed; the shackle circle (r 0.09 U) reads as a small swing, not a whirl; upper body close to chains.
3. heat's guard arm sits at belt height (shoulder cap keeps the fist below the shoulder); heat close to splash; in game the iron before his face is partly behind the brim.
4. roar's iron reads at shoulder height across the chest at the game camera, not low at his side.
5. confess windup holds the iron out at chest height (not low behind the hip); verdict windup reads one-handed at the game camera.
6. chains' arc is at hip/waist height at the game camera, near-straight chain.
7. close calls: splash f32 shaft over the hat at yaw 45 (gate distance 0.181 m, so a view overlap), verdict iron head near the hem, death iron end under his hip.
Next (k3): pyre left fist onto the haft (two-handed) or a big whirl; confess two-handed spear but keep the chain off the robe; roar iron lower (ua down); verdict/brand/confess separated by iron angle.

Known: Evelyn has no death clip in the take (same before/after).
