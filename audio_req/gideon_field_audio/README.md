# Gideon fight: Field of Two Weeks ambience + King's wake lines

Made in the cloud through the ElevenLabs proxy key (2026-12-22). Nothing here needs the key.

## Ambience (assets/audio/, WAV 44.1 kHz mono 16-bit, already levelled)
| key | what | length | level |
|---|---|---|---|
| `amb_field_wind` | Fight 1. Low gusty wind over grey grass with dry grass rustle. No birds, no insects, no voices. Seamless loop. | 28.0 s | -24 LUFS, peak -3 dBFS |
| `amb_field_rain` | Fight 2 (Hand of Heaven). Steady rain on grass with drops ticking on metal, one distant thunder roll at about 7 s. Seamless loop. | 28.0 s | -23 LUFS, peak -6.8 dBFS |
| `amb_field_thunder_1`, `amb_field_thunder_2` | Optional distant thunder one-shots to play at random (15-40 s apart) over the rain loop, if you want the thunder less regular. | 8.0 s | -24 LUFS |

Loops are cut with a 2 s equal-power crossfade of the tail into the head, so the file end runs straight into its start (checked: no step or level jump at the joint when played twice). Same level range as `amb_c4_counting` (-23.8 LUFS). Swap rain at the Hand of Heaven transition (a 1-2 s crossfade reads best with the storm coming in).

## King's wake lines (assets/audio/voice_death_wake_gideon_*.mp3)
Pattern like `death_wake_behemoth_0/1/2`: entries in `wake_lines.json` in the same shape as story.json after_death / voice_script.json (voice `king`, source `after_death`). No name is spoken, so they are safe in co-op.
- `death_wake_gideon_0`: "Killed by the same old knight, twice now. Once up there, once down here. Heaven must be so proud of him."
- `death_wake_gideon_1`: "Heaven sent its knight into my house to kill my guest. How rude. His door is still open... return the favour."
- `death_wake_gideon_2`: "{count} times on that grey field. The old man must think Heaven is finally smiling on him." (recorded as "So many times ...", like behemoth_2)

Voice: King PzbOnG7KhDcFjF26UQHP, eleven_v3, default settings (same as the other King takes). Every take transcribes word for word (scribe_v1), tags not spoken, -19.6 to -19.8 LUFS (the existing King takes sit at about -19.4). Alternate takes in `takes/*_alt.mp3`.

Lore check (Story Bible): Gideon killed Ajvar on earth and Heaven sent him down to finish the job, so "twice now / once up there" holds on the first wake. Line 1 says the door is still open, which holds under the default death rule (wake in the Hall, door stays open). It does not say "from the start", so it stays true if the restart switch is flipped.
