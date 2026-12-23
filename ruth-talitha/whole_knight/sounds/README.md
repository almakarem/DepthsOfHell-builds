# Whole Knight: his own sounds (branch wk-sounds, DoH_wk_sound)

- `whole_knight_sounds_reel.mp4`: every new sound, one labelled card each with its waveform (36 cards, 1:46). Each card names the sound, its take and where it plays.
  - Each card's audio is padded or trimmed to that card's own frames, so there is no drift: video and audio are both exactly 106.400 s.
  - The trophy hum's loop cards fade out at the end.
- `whole_knight_fight_sounds.mp4`: the wk_fight scenario recorded in game with the new audio (1:09, 1280x720, at the game camera). It is take3, recorded on wk-sounds 4ec5df57 (the full take is the same on ca18960f).
  - The audio is the game's own mix with no music. The game's master limiter sits at -0.5 dBFS and the shared combat hits reach it, so the video's audio is a flat 1.5 dB lower: -1.6 dBTP, -16.5 LUFS.
  - The audio is cut sample-exact from the take, so video and audio are both exactly 69.200 s.
  - Twelve marked moments, each with a caption: intro bark, a parried blow, the three notches, the split, chain hook and lance, trophies, Judgement of the Pit, Fallen Oath, Last Light, and the hero's death with the aggro line.
  - New in take3: each notch is crossed by the take's blow itself (74%, 49%, 24%), so his roar and the banner come first and the special is named after them, as in play. The ending holds a second longer after the aggro line.
  - Re-cut after Fable round 3: the parried-bash moment ran 1.3 s into notch 1's footage, so notch 1 played twice. Each moment now ends where the next one starts (the parried bash is 2.0 s), and no stretch of the take appears twice.
- `whole_knight_engage.mp4` (9.4 s): the engage alone. His own roar, then his bark under his boss bar, heard to the end (-1.8 dBTP).
- `whole_knight_notches.mp4` (25.2 s): the three notches back to back. Each one: his roar and its banner as the bar crosses the tick, then the special named (Dawn and Dusk, Eclipse, Storm Chain) (-2.0 dBTP).
- `contact_sheet.jpg`: one frame from each moment of the fight video.
- `whole_knight_hud.png`: the HUD at the game camera, 100% text. The Pit's tagline now wraps onto two lines left of the boss bar (it ran under the bar before). An idle meter (Burden here) is dimmed to 0.6 (was 0.35).
- `whole_knight_hud_other.png`: the same HUD rule on another boss (Luvart, the chapel screenshot scenario). The chapel's objective wraps left of his bar, clear of his own rows under it. (This scenario skips the walk-in, so it shows the chapel's first line, not the in-fight "Free Sister Madeleine..." line. That one wraps the same way.)
- `whole_knight_hud_bark.png`: an open point. While his bark subtitle is up (engage, restart), it covers the Twilight meters. See Open questions.

## What is new (assets/audio)
| Sound | Takes | Plays when | Made from |
|---|---|---|---|
| voice_whole_knight_bark | 1 | engage (the line under his boss bar) | George TTS (cloud, coordinator), whole chain |
| voice_whole_knight_shout_aggro_0 | 1 | engage after a restart / hero death | George TTS, whole chain |
| voice_whole_knight_shout_wk_dawn_dusk_0 / wk_eclipse_0 / wk_storm_chain_0 | 1 each | his named specials | George TTS, whole chain |
| vox_whole_knight_grunt / hurt / stagger / roar / death | 3 / 3 / 2 / 2 / 2 | effort, pain, parried, his engage, a notch crossed, the split and the Warden's fall | Gideon's own recorded takes, made whole |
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
Branch wk-sounds: 2dd4ef9b (the sounds, wired), 42d20c07 (review fixes), b94e3c8b (merge of story-systems 183fd1c7), 8a4dcc90 (import files), 6132be70 (merge of story-systems 2b0e1cd2), 21df78b6 (final-check fixes), 4bef8412 (his own engage roar; set-piece sounds stop on restart), 7a535913 (take: notch blows that land; --part=notch), a56e4835 + 4ec5df57 (HUD: the tagline wraps clear of the boss bar; idle meters 0.6), ca18960f (take: the engage and notch parts wait out his bark).
- On 8a4dcc90: wk_ tests (including the new wk_sounds group) 97 ok, 0 fail; story_ tests 226 ok, 0 fail.
- Final run on 6132be70, wk_ and story_ together: 340 ok, 0 fail.
- On 21df78b6: wk_ 97 ok, 0 fail.
- On 4ec5df57: wk_ 102 ok, 0 fail (including the new checks: his own roar on engage, the restart stopping set-piece sounds, the tagline clear of the bar, an idle meter at 0.6).

## Final-check fixes (21df78b6), measured on take2 against take1
- His bark and his aggro line now start 1.8 s after his engage roar, so the roar no longer buries the words. His engage roar is also 1.5 dB lower (-3.5 dB).
- wk_fallen_oath is 1.5 dB lower. In the first 2 s of the oath, RMS went from -17.3 to -18.7.
- Last Light's floods are 1.5 dB louder, and they carry further (range 60). In the first 3 s, RMS went from -23.8 to -20.1 dBFS.
- His voice carries further (range 60). The three notch moments now sit at -20.5, -19.8 and -17.9 dBFS RMS.
- The take holds after the restart until his aggro line ends.

## Kept on purpose
- Library impacts, hits and casts: impact_*, hit_*, ground_slam, wall_slam, fire_explode, break_metal, travel_holy, holy_cast, aura_soulfire.
- The shared Guardian shield and chain foley: gd_shield_*, gd_chain_swing, gd_whoosh_heavy.
- Gideon's own gd_gideonh_* thunder and shield, because the gold half is Gideon.
- The stock miniboss_roar, now only at his final death (the engage uses his own roar).

## Open questions
- The stand-in Warden uses his voice pitched 0.82, because the Warden fight is on hold. The Warden's own line ("The Pit keeps what it holds.") is not recorded and not used.
- The bark subtitle sits under the boss bar at the same height as the Twilight meters, and is wide enough to cover them while it is up (a few seconds at engage and after a restart). The wrapped tagline moved the meters fully into its band; before, it covered the bottom of the Burden meter. Possible fixes: the bark keeps clear of the HUD's top-left column (a small DialogBox change, game-wide), or the meters sit above the Curse box (Whole Knight only). Not changed yet.
- An idle meter at 0.6 reads well on the darker floor but stays faint on the bright gold floor (Burden's dark red most). A heavier outline on the meter labels, like the objective line's on wk-pit-art, would help.
- Both are now fixed on wk-sounds 43ae1ea4 (the meters above the Curse row, a heavy dark outline on their labels and bars), to be shown on the next still.
- "Hold, chain!" (Storm Chain) sat level with the special's own chains. It is +4 dB on wk-sounds feb2d138, to be heard on the next clip. The videos here still have the old level.
