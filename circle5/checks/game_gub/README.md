# Circle 5 Guardians 5-4 and 5-5 (c5gub)

Game branch `c5g-gub` (worktree `E:/DoH_Projects/DoH_c5g_gub`). It carries the circle-five scaffold merges (66b61b98, 3fd79d89) and the rig and prop drops it builds on.

Try them with the dev console: `floor 5-4` (the Cantor, floor 27) and `floor 5-5` (the Furies, floor 28), or `guardian cantor` / `guardian furies`.

## 5-4: the Cantor of the Sullen (1650 hp)

He stands sunk to the chest in the mud of his room. His choir of three drowned singers sings the hymn (`music_sullen_choir`, 64 bpm, one beat every 0.94 s).

- **The hymn beat.** Every other beat, drowned hands come up under each hero. They are warned two beats ahead with a cross-hatched circle in his verdigris, and black bubbles boil where each hand will come. On the beat the hand bursts up, holds the hero for 1 s, hurts a little and adds a Stain. With a full choir a second hand leads a hero who is running. Berserk: a hand on every beat.
- **The singers.** While any singer lives, the hymn shields him (THE HYMN SHIELDS HIM). When the last one falls, THE HYMN BREAKS: he surfaces to the waist for 9 s and takes full damage. Then he sinks back and uses Choir Call to bring his singers back.
- **His moves:**
  - Bubble Burst: rings of bursting black bubbles.
  - Drag Under: a hand drags the hero toward him.
  - Mud Wave: a crest of muck rolls out in an arc.
  - Toll: his bell swings in a wide arc.
  - Choir Call: brings his singers back.
- **Berserk at half health.** HE RISES FROM THE MUD: he comes all the way up, 15% bigger, slower and harder-hitting.
- **The Fallen Feather** (c5story) hushes the hymn: no beats and no hands while it holds.

## 5-5: the Furies (Alecto, Megaera, Tisiphone; 640 hp each)

The three sisters share one body in three looks. Each has her own paint, colour and weapon:

- Alecto: the torch. Brand, and a thrown fire. Her torch burns in her hand: the game's flame, at the flame point inside the torch's iron cage. It moves with her hand, and it is doused (a hiss and a puff of smoke) when she falls.
- Megaera: the whip. Lash, and a coil that holds.
- Tisiphone: the sickle. Reap, and a leap.

Their snake locks swing on springs. The two front locks cannot sink into her chest, and no lock can pass through her hands. Other characters' hair is unchanged: the Furies opt in through their `mob_models.json` entries.

Each sister holds her own isle in the Styx and keeps to it on a leash: she chases only a hero who comes within 5 m of her shore. If the hero is further off, she holds the edge of her waters on his side and strikes from there with whatever reaches: Alecto's fire, Megaera's whip, Tisiphone's leap. No sister stands idle while another fights.

- **Vengeance.** Strike one sister and the other two grow in wrath against you. At full wrath they come for you (VENGEANCE).
- **When a sister falls,** the others are empowered: more damage, faster, quicker to strike, and enraged.
- **Alecto is the last to die.** Struck down while a sister still fights, she only falls; she dies when the last sister does.
- **Sinking Isles.** As their health together drops past 75%, 50% and 25%, the Styx rises (c5flow's FifthRules water). The next isle sinks and every isle left shrinks. A fallen sister's isle sinks with her, and that counts as one of the steps. At least one isle always stays dry. When the fight ends, the water drains.
- **Medusa.** Once their health together is below 40%, Medusa's face of black water rises behind the fight, away from the camera, with a crown of water-snakes. A pale fan on the floor shows each hero where her gaze lies.
  - Attack, cast or use a gem while facing her: TURNED TO STONE for 3 s. You stand grey and still, and a heavy's charge or a cast is lost.
  - After that, you have 2.5 s of grace.
  - She sinks back after 12 s, and comes again every 34 s while they live.

## Co-op

The host runs both fights. Guests see the beats, hands, singers, surfacing and rising, the isles and water, the sisters' falls and Medusa (e_gfx), and Alecto's burning torch. Hands, stone, Stain and drags are forwarded to the guest's own PC.

## Tests

`tests/c5_gub_tests.gd` has 10 groups: `c5_gub_cantor`, `c5_gub_hymn_beat`, `c5_gub_singers`, `c5_gub_furies`, `c5_gub_vengeance`, `c5_gub_isles`, `c5_gub_medusa`, `c5_gub_fury_hair`, `c5_gub_fury_torch` and `c5_gub_coop`. Results are in the handoff notes, `handoff/c5_c5gub_20261225.md`.

## Not in yet

- **Own clips.** The Cantor's and the Furies' own clips (`cantor_clips.glb`, `fury_clips.glb`) come from the rig workers (NEEDs in `handoff/c5_contracts.md`). Until they are in, no clip plays on either body and the bones stay at rest. No stock Rig_Medium clip from the glbs ever plays on them.
- **Bodies.**
  - The Cantor wears c5-rig-cantor 2e919553 (gate A).
  - The Furies wear c5-rig-fury 45bcfb08 (WIP, gate A in progress).
  - On a player's run, a body comes only as its own body (Wrath.own_body: its mob_models entry and glb), never the mobs.json KayKit look.
- **The singers.** They are c5mobs' Sullen Cantor once its def and body are in. Until then, on a player's run there is no choir, and the hymn (and its hands) waits. Dev and test runs use a stand-in singer.
- **The review stills** wait for the render window (no rendering while AMSA is at the PC).
