# c5gub audio request: the Cantor of the Sullen (Guardian of 5-4)

Worker: c5gub (branch c5g-gub). Speaker: **cantor**, voice_id `McrRijeeBy0xWwDPX9gB` (main 17:21Z; c5flow adds the
voice_cast entry, I only reference it). His gurgle is applied after, from voice_fx (wet, half-drowned: every line
sounds sung up through mud). A choirmaster of the sullen, sunk to his chest in the Styx's mud: slow, sorrowful,
patient, conducting. He never shouts until his choir is killed; then he is wounded and furious.
Tags in [brackets] are delivery notes, not words.

Wire-in: Enemy._shout -> Sfx.say_any("cantor_shout_<key>") picks one take at random, so the files are
data/sounds.json `voice_cantor_shout_<key>_<n>`; `voice_cantor_bark` is his engage line. His music is
music_sullen_choir (c5flow's, 64 bpm); his hand grabs fall on its beats, so nothing here needs to be in time.

Voice: mono, -18 dBFS peak-normalised. SFX: mono, dry, -18 dBFS peak, 2 takes where marked.

## Voice lines

| line id | text | efforts / notes |
|---|---|---|
| voice_cantor_bark | [hushed, sung low, sorrowful] Hush now. The choir is singing. | engage, once |
| voice_cantor_shout_bubbles_0 | [murmured, a held note] Breathe the hymn. | Bubble Burst |
| voice_cantor_shout_bubbles_1 | [murmured] Down, where it is quiet. | |
| voice_cantor_shout_drag_0 | [coaxing, gentle] Come under. Sing with us. | Drag Under |
| voice_cantor_shout_drag_1 | [coaxing] Join the choir. | |
| voice_cantor_shout_mudwave_0 | [sharp, a choirmaster's rebuke] Hush! | Mud Wave; a heave of effort under it |
| voice_cantor_shout_mudwave_1 | [stern] Silence in the nave! | |
| voice_cantor_shout_toll_0 | [slow, solemn] The bell tolls for you. | his bell swung (Toll) |
| voice_cantor_shout_call_0 | [rising, conducting] Sing! Sing for me! | Choir Call (he raises his singers) |
| voice_cantor_shout_call_1 | [weary, patient] Again. From the beginning. | |
| voice_cantor_shout_surface_0 | [shocked, wounded] Who stopped the singing? | the last singer dies: he surfaces |
| voice_cantor_shout_surface_1 | [grief, breaking] My choir... my choir! | |
| voice_cantor_shout_enrage_0 | [rising to a roar, then sung loud] Then I will sing it myself! | berserk: he rises out of the mud |
| voice_cantor_shout_death_0 | [fading, a last sung note] The hymn... ends... | death |

## SFX cards

| id | length | what it is | placeholder now |
|---|---|---|---|
| c5_cantor_beat | 0.6 s | the hymn's grabbing beat: a deep muffled bell under mud, felt more than heard | vault_toll |
| c5_cantor_hand | 0.7 s | a drowned hand bursting up through thick mud and closing: a wet suck, a slap of muck, knuckles creaking shut | impact_earth (c5flow's hand grab SFX if in) ; 2 takes |
| c5_cantor_bubble_burst | 0.6 s | a big tar bubble bursting: a thick glop and a spatter of black mud | impact_earth; 2 takes |
| c5_cantor_mudwave | 1.4 s | a crest of mud rolling across the floor: a low surging slosh that grows and breaks | ground_slam |
| c5_cantor_drag | 1.0 s | the mud sucking someone under: a long greedy suction gurgle and a wet slide | (none) |
| c5_cantor_toll | 1.2 s | his bell swung hard: a cracked iron bell, dull and dead, its ring choked by mud | vault_toll |
| c5_cantor_surface | 1.2 s | the choir cut off mid-note (a ragged breath) and a heavy body heaving up out of mud to the waist | ground_slam |
| c5_cantor_rise | 2.2 s | berserk: a huge form tearing itself out of the mud, sucking mud, a groaning heave and mud sheeting off | ground_slam + impact_earth |
