# c5flow audio request: the Fifth Circle's ground rules (SFX)

Worker: c5flow (circle-five integration). Wire-in: data/sounds.json ids below, played from
scripts/world/fifth_rules.gd, hands.gd, drowning_soul.gd. Until they land the game uses
existing placeholders (impact_water) or silence.

Music is already delivered (music_circle_5, music_sullen_choir: thank you, wired).

## SFX cards (all mono, -18 dBFS, dry; the game adds its own space)

| id | length | what it is | notes |
|---|---|---|---|
| c5_mud_wade | 2.0 s seamless loop | wading knee-deep through thick black swamp mud: slow sucking squelches, two steps a second | plays while a hero is in deep mud; quiet bed, not wet slapping |
| c5_hand_bubbles | 1.0 s | the warning: big slow bubbles rising and popping in black tar, building over the second | must read as "move now" without being loud; ends just before the grab |
| c5_hand_grab | 0.6 s | a drowned hand bursting up out of mud and clamping on a leg: wet burst + grip + a short suck | the hero is rooted for 1 s after it |
| c5_pool_wash | 0.9 s | stepping into a small pool of clear, clean spring water: a bright splash and a soft rising shimmer | the only clean, bright sound in the circle (washes the Stain off) |
| c5_stain_up | 0.3 s | a small wet smear of muck on cloth and skin | ticks each time Stain rises; very soft, may repeat often |
| c5_drowning_reach | 3.0 s loop | a soul sunk to the chest in mud, gurgling, a muffled pleading moan through mud | quiet, plays near a Drowning Soul; harmless, sad, not scary |
| c5_drowning_pulled | 1.4 s | pulling a body up out of deep mud: long suction pop, a gasp of first air, a breath of relief | the reward moment (Humanity); gentle |
| c5_water_rise | 4.0 s seamless loop | black water slowly rising round islands: deep churn, low rumble, lapping | 5-5 only, under the fight; very low in the mix |

No voice lines from c5flow (Guardians' and Gressil's lines come from their own workers).
