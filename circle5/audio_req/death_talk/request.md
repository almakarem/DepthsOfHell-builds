# main c5 audio request: death_talk lines for the Circle 5 roster (Story D2b, c5d2b, 2026-12-29)

Source: data/story.json after_death on branch c5-story-d2b (19 wake lines + 8 Guardian taunts). Every other after_death line is recorded (assets/audio/voice_death_*.mp3); these 27 are new and babble until recorded. Ids follow tools/voice/voice_script.py: death_<rule id>. The text is the recording's text word for word (no {name}/{count} blanks in any of them; say = text).

## Wake lines: the King of the Underworld (voice **king**, PzbOnG7KhDcFjF26UQHP, as every voice_death_wake_*)
Mood: as the other wake lines: dry, amused, a little cruel; the last clause a piece of advice.

| line id | text |
|---|---|
| voice_death_wake_drowning_soul | A Drowning Soul? It never fights, Ajvar. It only reached up, and somehow you went down. |
| voice_death_wake_brawler | The Brawler hits whatever stands nearest, and you stood nearest. Pull him into his own kind next time. |
| voice_death_wake_gnasher | The Gnasher bit and would not let go. Dash when it lands on you, Ajvar, and shake it off. |
| voice_death_wake_mire_hound | The first Mire Hound called the pack and you met them in the open. Find a narrow place, Ajvar. |
| voice_death_wake_wrath_knight | The Wrath Knight glowed white and you kept hitting him. Stop before he boils over, Ajvar. |
| voice_death_wake_mud_imp | A Mud Imp threw the marsh at you until you stopped getting up. Close in, Ajvar. It is soft. |
| voice_death_wake_sullen_drowned | The Sullen Drowned came up under you and took you down with it. Watch for the bubbles, Ajvar. |
| voice_death_wake_sullen_cantor | A Sullen Cantor sang, and the hands rose to the hymn. Strike it before the last note. |
| voice_death_wake_mire_leech | The Mire Leech drank its fill of you. Step aside when it lunges, Ajvar. It only knows straight lines. |
| voice_death_wake_crossing_climber | The drowned climbed aboard and dragged you over the side. Keep them off the skiff, Ajvar. |
| voice_death_wake_crossing_argenti | Filippo Argenti climbed out of the mud and took you with him. Knock him off the skiff, Ajvar. The other souls will do the rest. |
| voice_death_wake_washer | The Washer wrapped you in her shroud. Wash in a clean pool before the Stain fills, Ajvar. |
| voice_death_wake_ragnar | Ragnar's Rage filled and he never slowed. Back off and let him cool, Ajvar. |
| voice_death_wake_phlegyas | Phlegyas rammed you down the lane his fires lit. Watch the fires, Ajvar. They show where the skiff comes. |
| voice_death_wake_cantor | The Cantor kept the beat and the hands kept time. Kill his singers, Ajvar, and he has to come up. |
| voice_death_wake_furies | Alecto. Strike one sister and the other two answer for her. Spread your blows, Ajvar. |
| voice_death_wake_furies_megaera | Megaera's whip, and one more grudge for her to keep. She forgets nothing, Ajvar. |
| voice_death_wake_furies_tisiphone | Tisiphone's sickle. She hunts whoever has killed, and you have killed a great deal down here. |
| voice_death_wake_gressil | Gressil fouled every spring and left you nothing to wash in. Keep one clean, Ajvar, and throw it in his face. |

## Guardian taunts (when you come back for a Guardian who killed you), each on the Guardian's own voice
Processed through data/voice_fx.json under the fx key given (as their barks and shouts).

| line id | voice | voice_fx | mood | text |
|---|---|---|---|---|
| voice_death_washer_back | washer | washer | weary, scolding, a scrubbing housewife's contempt | Back, and dirtier than you left. I'll scrub you again. |
| voice_death_ragnar_back | guardian_male (voice_cast has no ragnar key; Ragnar = Guardian Male) | ragnar | roaring, gleeful bloodlust; shouted words | BACK? Good! I was not done with you! |
| voice_death_phlegyas_back | phlegyas | phlegyas | grumbling, gruff old boatman | You again? I sank you once. The Styx has room for twice. |
| voice_death_cantor_back | cantor | cantor | hushed choirmaster, half-drowned | Back for the hymn? It never ended. Hush, and listen. |
| voice_death_furies_back | furies (as Alecto) | furies | Alecto: hot, unceasing anger | You again? I never stopped being angry. Not for a moment. |
| voice_death_furies_megaera_back | furies (as Megaera) | furies_megaera | Megaera: cold, jealous, keeps every grudge | Back again? I remember every blow you struck. Every one. |
| voice_death_furies_tisiphone_back | furies (as Tisiphone) | furies_tisiphone | Tisiphone: low, certain, the avenger of blood | Your blood was paid once. It is owed again. |
| voice_death_gressil_back | gressil | gressil | soft, sweet-oily priest's voice with spite | Back from the wash? You came out no cleaner. |

**Wire-in (the c5 side does this when the files land):**
- assets/audio/voice_death_<rule id>.mp3 for each id above (process_voices.py with the voice_fx key; the King's lines as the other voice_death_wake_*);
- data/voice_lines.json: add `"<text>": "voice_death_<rule id>"` for each line (voice_script.py rebuilds it, but its run on circle-five also rewrites unrelated entries, so add the 27 by hand).

Format: mono, -18 dBFS peak-normalised, dry, as the earlier after_death takes.
