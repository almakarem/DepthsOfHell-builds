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
  - This video is still take3 (wk-sounds 4ec5df57): its HUD has the meters' old place, and "Hold, chain!" is at its old level. The two clips below are new and show both fixes.
- `whole_knight_engage.mp4` (9.4 s): the engage alone, re-recorded as eng3 on wk-sounds feb2d138. His own roar, then his bark under his boss bar, heard to the end (-1.8 dBTP, -13.4 LUFS). The Twilight meters now sit above the Curse row, clear of the bark.
- `whole_knight_notches.mp4` (25.1 s): the three notches back to back, re-recorded as nt6 on wk-sounds b47f4c3d. Each one: his roar and the banner come together as the bar crosses the tick, the banner is gone by 0.9 s, and the special is named at about 1.25 s. In the clip the names come at about 1.6 s (Dawn and Dusk), 9.2 s (Eclipse) and 15.1 s (Storm Chain). -1.7 dBTP, -17.1 LUFS.
  - "Hold, chain!" is 4 dB louder (feb2d138).
  - His set-piece and chain sounds go about 5 dB down the moment he schedules a name. That is before the special's own warning (the flail's chain swing) and his name start, and they come back up as the line ends (b47f4c3d).
  - At the Storm Chain notch in this take, a lightning bolt hits the hero 0.13 s before the name: SHOCKED, -16, with the hero's hurt sound. Its tail is what still sits on the "H" of "Hold" here. It is a hit on the hero where the take stands him, not one of his set-piece sounds. Dawn and Dusk and Eclipse have a clear lead-in, -31 and -27 dB just before the name.
- `contact_sheet.jpg`: one frame from each moment of the fight video.
- `whole_knight_hud.png`: the HUD at the game camera, 100% text. The Pit's tagline now wraps onto two lines left of the boss bar (it ran under the bar before). An idle meter (Burden here) is dimmed to 0.6 (was 0.35). Taken before 43ae1ea4, so the meters are in their old place, under the Curse box.
- `whole_knight_hud_other.png`: the same HUD rule on another boss (Luvart, the chapel screenshot scenario). The chapel's objective wraps left of his bar, clear of his own rows under it. (This scenario skips the walk-in, so it shows the chapel's first line, not the in-fight "Free Sister Madeleine..." line. That one wraps the same way.)
- `whole_knight_hud_bark.png`: his bark up at engage (eng3, 7 s). The Twilight meters now sit above the Curse row, so the bark no longer covers them, and their labels and bars carry a heavy dark outline. An idle meter on the gold floor now reads clearly.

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
Branch wk-sounds: 2dd4ef9b (the sounds, wired), 42d20c07 (review fixes), b94e3c8b (merge of story-systems 183fd1c7), 8a4dcc90 (import files), 6132be70 (merge of story-systems 2b0e1cd2), 21df78b6 (final-check fixes), 4bef8412 (his own engage roar; set-piece sounds stop on restart), 7a535913 (take: notch blows that land; --part=notch), a56e4835 + 4ec5df57 (HUD: the tagline wraps clear of the boss bar; idle meters 0.6), ca18960f (take: the engage and notch parts wait out his bark), 43ae1ea4 (the Twilight meters above the Curse row, with a heavy dark outline), feb2d138 ("Hold, chain!" +4 dB), b71bbe07 + d34fa9db (his set-piece and chain sounds on a BossSet bus, ducked about 5 dB while he names a special; BossSet made after the game's own buses), b47f4c3d (the duck starts as the name is scheduled, before the special's warning sound; the roar fade tried in f5456e52 is removed).
- On 8a4dcc90: wk_ tests (including the new wk_sounds group) 97 ok, 0 fail; story_ tests 226 ok, 0 fail.
- Final run on 6132be70, wk_ and story_ together: 340 ok, 0 fail.
- On 21df78b6: wk_ 97 ok, 0 fail.
- On 4ec5df57: wk_ 102 ok, 0 fail (including the new checks: his own roar on engage, the restart stopping set-piece sounds, the tagline clear of the bar, an idle meter at 0.6).
- On b47f4c3d: the same groups, 308 ok, 0 fail. New check: on Storm Chain the bus is fully down (-5.0 dB) as its warning swing starts and as he names it.
- On 986a0d41: wk_ plus sound, options, accessibility, fire, fire_rings and perf_ui, 307 ok, 0 fail. The new checks measure the duck on his Eclipse line: -4.7 dB 0.04 s after the line starts, held for the 1.4 s line, back 0.24 s after it ends. They also check which lines duck, that his voice and anyone else's sounds stay on their own bus, and that BossSet is the last bus.
- On feb2d138: wk_ 104 ok, 0 fail. New checks: the meters sit above the Curse row and clear of a 900 px bark, and carry the outline. The louder "Hold, chain!" stays within its loudness band and doesn't clip.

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

## Fixed since the last post
- The bark subtitle used to cover the Twilight meters while it was up. The meters now sit above the Curse row (Whole Knight only, wk-sounds 43ae1ea4). See whole_knight_hud_bark.png and the engage clip.
- An idle meter was faint on the bright gold floor. The meters' labels and bars now carry a heavy dark outline (43ae1ea4).
- "Hold, chain!" (Storm Chain) sat level with the special's own chains. It is now +4 dB through a per-line gain in the voice chain (feb2d138). Hear it in the notch clip.
  - The 36-card reel still plays the line at its old level.
- The chains still covered the named shouts in the mix, though each line transcribes fine on its own. His set-piece and chain sounds (everything but his voice) now play on a new BossSet bus under World. It ducks about 5 dB while one of his three named shouts speaks (b71bbe07). Other bosses never use BossSet. This adds a bus to the shared layout. It is made last, so no other bus's index changes. Hear it in the notch clip.
