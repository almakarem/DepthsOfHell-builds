# Whole Knight: his own sounds (branch wk-sounds, DoH_wk_sound)

- `whole_knight_sounds_reel.mp4`: every new sound, one labelled card each with its waveform (36 cards, 1:46). Each card names the sound, its take and where it plays.
- `contact_sheet.jpg`: one frame from each moment of the fight video.
- `whole_knight_fight_sounds.mp4`: the wk_fight scenario recorded in game with the new audio (1:04, 1280x720 at the game camera, the game's own mix with no music; take recorded 2026-12-23 on wk-sounds 8a4dcc90). Twelve marked moments, each with a caption: intro bark, a parried blow, the three notches, the split, chain hook and lance, trophies, Judgement of the Pit, Fallen Oath, Last Light, and the hero's death with the aggro line.

## What is new (assets/audio)
| Sound | Takes | Plays when | Made from |
|---|---|---|---|
| voice_whole_knight_bark | 1 | engage (the line under his boss bar) | George TTS (cloud, coordinator), whole chain |
| voice_whole_knight_shout_aggro_0 | 1 | engage after a restart / hero death | George TTS, whole chain |
| voice_whole_knight_shout_wk_dawn_dusk_0 / wk_eclipse_0 / wk_storm_chain_0 | 1 each | his named specials | George TTS, whole chain |
| vox_whole_knight_grunt / hurt / stagger / roar / death | 3 / 3 / 2 / 2 / 2 | effort, pain, parried, a notch crossed, the split and the Warden's fall | Gideon's own recorded takes, made whole |
| wk_chain_hook | 3 | the Warden's Chain Hook throw | library layers (whip, chain whirl, rattle, metal bite, ember hiss) |
| wk_chain_haul | 2 | the hook's catch; his flail recalled | library layers (chain drag, rope creak, clank) |
| wk_trophy_hum | 2 (loops) | a Trophy weapon stuck in the floor, until it is used | library layers (drone, crackle, blade ring), seamless loop |
| wk_judgement_rumble | 2 | Judgement of the Pit warning (sped or slowed to fit the warning) | library layers (floor groan, cracking stone, straining chains) |
| wk_judgement_collapse | 2 | the floor giving | library layers (deep fall, breaking stone, debris) |
| wk_flood_light / wk_flood_dark | 2 / 2 | Last Light's sweep, one per half (fitted to the sweep) | library layers (holy rush / the Pit's dark roar) |
| wk_fallen_oath | 2 | Fallen Oath wind-up (the stand-in Warden) | Gideon's roar through the Pit throat, plus boss roar, metal snapping and fire |
| wk_seam_tear | 2 | the split at the seam | library layers (metal shriek, a rip, gold chime, ember flare, a boom) |

"Whole chain" means two throats from one take. The main voice is pitched 0.85 with a helm ring and a 23 ms slap. Under it runs the same take pitched 0.8 and filtered dark (the Pit half). The level matches the other guardians (loudnorm -19 LUFS, -2 dBTP).

## Branch and tests
Branch wk-sounds: 2dd4ef9b (the sounds, wired), 42d20c07 (review fixes), b94e3c8b (merge of story-systems 183fd1c7), 8a4dcc90 (import files), 6132be70 (merge of story-systems 2b0e1cd2).
- On 8a4dcc90: wk_ tests (including the new wk_sounds group) 97 ok, 0 fail; story_ tests 226 ok, 0 fail.
- Final run on 6132be70, wk_ and story_ together: 340 ok, 0 fail.

## Kept on purpose
- Library impacts, hits and casts: impact_*, hit_*, ground_slam, wall_slam, fire_explode, break_metal, travel_holy, holy_cast, aura_soulfire.
- The shared Guardian shield and chain foley: gd_shield_*, gd_chain_swing, gd_whoosh_heavy.
- Gideon's own gd_gideonh_* thunder and shield, because the gold half is Gideon.
- The stock miniboss_roar on engage and on the final death.

## Open questions
- The stand-in Warden uses his voice pitched 0.82, because the Warden fight is on hold. The Warden's own line ("The Pit keeps what it holds.") is not recorded and not used.
- Should miniboss_roar on engage stay, or should engage use his own roar?
- One-shot sounds (rumble, floods) keep playing after a restart in the middle of the event.
