# c5boss audio request: Gressil, Third Prince of Thrones (the boss of 5-6, the Mire)

Worker: c5boss (branch c5g-boss). Speaker: **gressil** (the designed voice in data/voice_cast.json, gressil, AGPGJFMNBMA9qHWNlGmJ; reference only; voice_fx gressil: none).
A fallen Throne turned the Demon of Impurity: black tar under a cracking white porcelain mask, an aspergillum in his hand. He talks like a
soft-spoken priest at a font, sweet and oily, and the rage of Wrath breaks through it as the fight goes on (phase 2) until the mask
shatters (phase 3) and he screams. Tags in [brackets] are delivery notes, not words.

Wire-in: voice files are assets/audio/voice_<id>.mp3, no sounds.json entry needed (Sfx.say / say_any find them by name). Enemy._shout(key) ->
Sfx.say_any("gressil_shout_<key>") picks one take at random (voice_gressil_shout_<key>_<n>). Dialog lines map text -> id in
data/voice_lines.json (done on c5g-boss). Until a file lands nothing is said, so nothing breaks.

All mono, -18 dBFS peak-normalised, dry (no reverb: the game adds the room).

## Voice lines (speaker gressil unless noted)

| line id | text | efforts / notes |
|---|---|---|
| voice_gressil_bark | [sweet, oily, amused] Clean? Here? Child, nothing down here has ever been clean. | engage bark and the intro's first line |
| voice_gressil_intro_2 | [confiding, pleased] For now. I keep them so, for a while. Then I bless them, one by one, and they come out like me. | intro |
| voice_gressil_intro_3 | [grand, then sour] Gressil. Third of the Thrones, once. Now I wash the Fifth Circle, and nothing comes out whiter. | intro |
| voice_gressil_intro_5 | [soft, cruel] Try. The water is all I have left to foul. | intro, last line |
| voice_gressil_again | [knowing] Back in my water? It remembers you. | walking in again (second time on 5-6) |
| voice_gressil_rematch | [mocking] Back to be washed again? The water is all mine now. | cursed altar rematch |
| voice_gressil_defeat_0 | [dying, a broken laugh in it] Scrub all you like. The child saw the horns. | his LAST WORDS: slow, the mask gone; the line the story turns on |
| voice_gressil_shout_aggro_0 | Come closer. Let me bless you. | he sees the hero: oily, sweet, a priest's welcome |
| voice_gressil_shout_aggro_1 | You are filthy already. I only make it show. |  |
| voice_gressil_shout_aggro_2 | Kneel in it. Everyone does. |  |
| voice_gressil_shout_swing_0 | Be sprinkled. | aspergillum swing (Sprinkle) |
| voice_gressil_shout_swing_1 | Asperges me. |  |
| voice_gressil_shout_swing_2 | Hold still. |  |
| voice_gressil_shout_spray_0 | A blessing. | Filth Spray |
| voice_gressil_shout_spray_1 | Drink it in. |  |
| voice_gressil_shout_spray_2 | Wear it. |  |
| voice_gressil_shout_tide_0 | The mire comes for its own. | Mire Tide (a wave of mud) |
| voice_gressil_shout_tide_1 | Down, into the warm. |  |
| voice_gressil_shout_tide_2 | Wade, then. |  |
| voice_gressil_shout_rush_0 | Brothers! There, the clean one! | Wrath: he drives the brawlers in a rush; a shout, roused |
| voice_gressil_shout_rush_1 | Hate him for me. |  |
| voice_gressil_shout_rush_2 | Go on. Tear. |  |
| voice_gressil_shout_drown_0 | Under you go. | Drown grab: holding the hero under, close and quiet |
| voice_gressil_shout_drown_1 | Breathe it. |  |
| voice_gressil_shout_drown_2 | Baptised. |  |
| voice_gressil_shout_sprinkle_0 | Once. Twice. Ever. | Sprinkle Combo, three swings |
| voice_gressil_shout_sprinkle_1 | And again. |  |
| voice_gressil_shout_sprinkle_2 | Asperges. |  |
| voice_gressil_shout_baptism_0 | Rain on them. | Baptism of Filth (filth rains down) |
| voice_gressil_shout_baptism_1 | From above, the filth. |  |
| voice_gressil_shout_baptism_2 | Every head anointed. |  |
| voice_gressil_shout_wings_0 | See what I wear now. | Tar Wings (a ring of tar feathers): bitter, proud |
| voice_gressil_shout_wings_1 | Feathers of Heaven. Look at them. |  |
| voice_gressil_shout_wings_2 | Fall, as I fell. |  |
| voice_gressil_shout_fouling_0 | Nothing stays clean. | Fouling: he plunges the aspergillum into a spring |
| voice_gressil_shout_fouling_1 | Let me bless the water. |  |
| voice_gressil_shout_fouling_2 | There. Like me. |  |
| voice_gressil_shout_touch_0 | My hand on you. | Unclean Touch (a palm strike) |
| voice_gressil_shout_touch_1 | Touched. Unclean. |  |
| voice_gressil_shout_touch_2 | There, more. |  |
| voice_gressil_shout_sink_0 | I am the mire. | Sink and Foul: he sinks into the mud |
| voice_gressil_shout_sink_1 | Find me, then. |  |
| voice_gressil_shout_sink_2 | Down. |  |
| voice_gressil_shout_phase_0 | Enough washing! Rage, all of you! | phase 2, Wrath: rage breaking through the priestly calm |
| voice_gressil_shout_phase_1 | Wrath, my brothers! Wrath! |  |
| voice_gressil_shout_phase_2 | You splash my face? Then drown! |  |
| voice_gressil_shout_phase3_0 | Look at me! LOOK! Nothing is clean! | phase 3, Nothing Is Clean: the mask shatters, raw and screaming |
| voice_gressil_shout_phase3_1 | The mask was a kindness. No more. |  |
| voice_gressil_shout_phase3_2 | Not one spring. Not one. |  |
| voice_gressil_shout_mask_crack_0 | My face! | clean water hits his porcelain face: pain, outrage |
| voice_gressil_shout_mask_crack_1 | You dare wash me? |  |
| voice_gressil_shout_mask_crack_2 | Clean water... it burns. |  |
| voice_gressil_shout_spring_fouled_0 | Another one gone. | a spring goes black: satisfied, quiet |
| voice_gressil_shout_spring_fouled_1 | Black. As it should be. |  |
| voice_gressil_shout_spring_fouled_2 | Fouled. |  |
| voice_gressil_shout_spring_kept_0 | You keep it clean? For how long? | the hero kept a spring clean: dismissive |
| voice_gressil_shout_spring_kept_1 | Pointless. |  |
| voice_gressil_shout_spring_kept_2 | It will rot. |  |
| voice_gressil_shout_soul_pulled_0 | You waste clean water on that? | the hero spends water on a drowning soul: contempt |
| voice_gressil_shout_soul_pulled_1 | Sentiment. |  |
| voice_gressil_shout_soul_pulled_2 | He will sink again. |  |
| voice_gressil_shout_brawler_hit_0 | Fools! Not me! | a brawler hits him: snarled |
| voice_gressil_shout_brawler_hit_1 | Off me, beasts! |  |

## The hero's two intro lines (speaker player, Ajvar's voice)

| line id | text | notes |
|---|---|---|
| voice_player_gressil_intro_1 | [wary, dry] Your springs look clean enough. | Ajvar, the intro (the player voice) |
| voice_player_gressil_intro_4 | [flat, resolved] Then I'll wash you. | Ajvar, the intro |

## SFX cards (optional; placeholders already play)

| id | length | what it is | placeholder now |
|---|---|---|---|
| gd_gressil_mask_crack | 0.4 s | porcelain cracking under a splash of water: a sharp ceramic tick and a short crackle, wet | gd_lucia_halo_shatter, quiet and high |
| gd_gressil_mask_shatter | 1.0 s | a porcelain mask bursting into pieces, the shards pattering into mud | gd_lucia_halo_shatter |
| gd_gressil_sink | 1.2 s | a heavy body sinking into thick mud: a deep suck, a glug, bubbles | impact_water (low) |
| gd_gressil_feathers | 0.8 s | a ring of tar-heavy feathers thrown out and slapping down on mud | swing_whip |

Music is done (audio_out/music: music_gressil_1..3) and wired on c5g-boss.
