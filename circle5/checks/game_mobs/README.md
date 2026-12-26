# Circle 5 game mobs (c5mobs): branch c5g-mobs

Worktree `E:\DoH_Projects\DoH_c5g_mobs`, branch `c5g-mobs` (c5flow merges it into circle-five).
Head at writing: see the READY line in `handoff\c5_merge_queue.md`. Status (02:00Z 12-26): READY `c5g-mobs` c708ffd7 pushed; HARD RULE 2 parse check clean (p5, 01:48Z: whole-worktree headless import with the c5 APPDATA, rc 0, 0 parse/compile errors). Headless only: no in-game frames yet (no-render rule).

## What it adds

The Fifth Circle's eight mobs: their rules, looks, numbers, codex pages, elite rows 5-1..5-5 and sounds. Plus three bodies for other workers.

| mob | script | body (look) | what it does |
|---|---|---|---|
| Brawler | `brawler.gd` (Wrathful) | MB5 brute, `mb5_c5_brawler.jpg` | Fights with a haymaker (cone) and a two-fisted slam (mud thrown up, a shake). Its head-down charge leaves it dazed if it hits a wall. |
| Gnasher | `gnasher.gd` (Wrathful) | MB6, `mb6_c5_gnasher*.jpg` | Leaps on the spot where you stood. If it lands on you, it clings to your back (LatchHold "ride") and bites. A dash, 3 blows, 25% of its HP or a stun shakes it off. |
| Mire Hound | `mire_hound.gd` (Wrathful) | MB8, `mb8_c5_hound.jpg` | Runs in packs of 3-5. The first to see you bays and the pack comes. They fan out and lunge one after another, and each fallen packmate makes the rest quicker. |
| Wrath Knight | `wrath_knight.gd` (Wrathful) | MB4, `mb4_c5_knight*.jpg` + heat mask | Heats with every blow he takes: his plates glow, embers fly and he hits harder (elite and buff damage are kept). White-hot, he charges once, then vents. He can carry c5story's holy shard. |
| Mud Imp | `mud_imp.gd` (Wrathful) | MB10, `mb10_c5_imp.jpg` | Keeps its distance and throws a mud ball (a shot) or a lob of three. Each hit adds Stain and slows, and the splats leave slicks. A hero on dash i-frames is skipped. |
| Sullen Drowned | `sullen_drowned.gd` (MiredSoul) | X8, `x8_c5_drowned.jpg` | Lies unseen under the water until you come near, then grabs and drags you in: drowning ticks plus Stain. A dash, blows or a stun break the grip. It sinks and comes up somewhere else round you. Struck down while sinking, it stays dead. |
| Sullen Cantor | `sullen_cantor.gd` | MB2, `mb2_c5_cantor*.jpg` | Stands sunk to the shoulders. Its hymn slows you and calls the Sullen Hands under you (c5flow's `Hands.at`). It swipes when you come close. |
| Mire Leech | `mire_leech.gd` | its own rig (c5leech3, gate B, clips at 60 fps) | Crawls toward you. Its lunge is a plain dash. Its latch (own/Latch, a short cone) holds you like the Maw's chew: rooted while it drinks (heals on your blood, adds Stain). Any key press counts toward breaking free (6 presses of attack, dash or dodge), as do 3 blows or a stun; otherwise it lets go after 3.5 s. |

**Shared code**
- `fifth_mobs.gd` (FifthMobs): the Stain and Hands calls, the 3D muck looks, DashWatch, and `dodging()`, which sees a guest's dash on the host through the dash his PC relays.
- `latch_hold.gd` (LatchHold): the ride, ground and mash holds.
- `wrathful.gd` (Wrathful): their blows land on mobs too, a mob they hurt holds a grudge, and they pick fights when the hero is far. The numbers come from `wrath.json` "infighting".

**Bodies for other workers**
- Argenti (c5cross): the MB4 tabard mesh in his own paints, `mb4_c5_argenti*.jpg`.
- The Drowning Soul (c5flow): `om2_c5_drowning.jpg`.
- The Sullen Hand: `sullen_hand_body.gd`. Its forearm body is cut from MB6 by `c5_hand_body.py`, which waits for gates A and B. Until then a hand shows as the mud alone (boil, tar flung up, swirl), never as plain shapes.

**Data**
- `data/mobs.json`: 8 entries.
- `mob_models.json`: bodies, paints and roughness maps (body key "rough"). `MobModels.entry()` always wins over the KayKit keys while the Tripo glb is present.
- `codex.json`: 8 pages.
- `elites.json`: rows 5-1..5-5.
- `sounds.json`.
- 45 levelled SFX takes in `assets/audio/c5_*.wav` (from audio_out/mobs).

**Co-op**
- Everything runs host-authoritative.
- A guest's copy of a latched mob has no body.
- A risen Drowned can be hit on a guest's PC.
- A guest's mash presses come in through his relayed `acted`.

## Paints (`paints/`, texture atlas previews: base left, Fifth Circle paint right; not renders)

Mud and tar are caked from the feet up, wet at the soles, with a lighter dried crust under a ragged tide line, drips and splash. Brown-green muck with a wet sheen (roughness maps).

Round 2 (0c4f1aea) fixed two faults:
- Stray faces whose uvs cross the whole atlas drew a hard olive band across the Brawler's belt and chest. They are now skipped for every body.
- The mud now keeps more of each body's own folds (42%; the Drowned 55%) so it doesn't read as flat paint.

Luma stays within -17%..+9% of each base.

## Tests

Group `c5_mobs_solo`, in `tests/c5_mobs_tests.gd` (groups `c5_mobs_solo` and `c5_mobs_coop`; found by FifthCircleTests):
- Every mob spawns in its Fifth Circle look, attacks and lands a hit.
- Wrathful blows hurt the mob beside them, which turns on the attacker; `rush()`.
- The Gnasher clings, bites and slows. A dash, blows or a stun shake it off, and killed on your back it drops as a corpse.
- The Knight:
  - heats and glows, and hits harder hot;
  - charges once (a blow mid-charge does not re-arm it), then vents;
  - carries the shard and drops it when he dies.
- The Imp's mud stains.
- The Drowned:
  - lies hidden, rises, grabs, drags, drowns and stains;
  - lets go under a stun;
  - sinks when hit hard and comes up somewhere else round you;
  - killed while sinking, stays dead.
- The Cantor stands sunk; its hymn slows you and calls a hand that seizes you.
- The Leech:
  - latches, drinks, stains and holds you in place;
  - real key presses break it free (a single dash press does not);
  - you walk again at once, not slowed;
  - killed or stunned mid-hold, it lets go.

Group `c5_mobs_coop`, on a guest's hero: a Gnasher rides him and his dash throws it off, a Drowned drags him, and a Leech drinks from him while he mashes attack on his PC and breaks free.

Waits count game time, so a busy PC playing physics slower than the clock does not fail them.

Results:
- `c5_mobs_solo` m4 (4c2bc9c1, 00:48Z, BelowNormal, the game ran at 36% of the clock): ALL TESTS PASSED, 73 ok, incl. "every game script compiles".
- The suite's C5 groups s3 (`--only=fifth_circle,c5_`, on c708ffd7 = 4c2bc9c1 + circle-five b3cf2405, 01:48Z, CPU 81%): 202 ok, 3 FAIL, 0 SCRIPT ERROR, every game script compiles.
  - `c5_mobs_solo` and `c5_mobs_coop`: every check ok (on the guest: the Gnasher rides and is dashed off, the Drowned drags, the Leech drinks and he mashes free).
  - `fifth_circle_bodies`: ok, incl. "22 Circle 5 bodies and stand-ins with a mob_models body wear it, never mobs.json's KayKit model".
  - FAIL (expected): e2e "every Circle 5 body on the way is its own with checked clips": my 9 bodies have no `data/c5_checked.json` entry yet. Their body and clips glbs are byte-identical to next-build's (md5s in my notes); entries are main's word, added by c5flow.
  - FAIL x2 (not this branch): c5flow's `fifth_circle_coop` "Bob pulls it out ..." / "and it is gone from Bob's screen". It fails the same way on c5gua's t9 run, whose branch has none of this code.

## Reviews

**First independent Opus review (code):** 12 findings, all fixed in 6bf53276:
- the Drowned corpse rising again;
- an attack-token leak when the Drowned sank;
- the Knight's charge re-arming, and his heat wiping elite damage;
- a latched corpse keeping its collision;
- the latch slow outlasting the hold;
- i-frames ignored by the Leech and the Imp;
- two guest-copy collision faults;
- two weak tests.

**Second independent Opus review (the Leech and fix diff):** 6 findings and 3 test gaps, fixed in 4c2bc9c1:
- dash presses never counted toward the Leech's mash while rooted;
- a guest's dodge was invisible on the host;
- the slow lingered after breaking free;
- a bite that drew no blood still stained and healed;
- the tests now press real keys and cover the Leech killed or stunned mid-hold;
- the co-op test now needs the guest's mash presses.

One finding is left as is: Non Serviam gains Defiance from a hold's root refreshes. The Maw does the same, and a BossGems throttle rule is that gem owner's call.

## What I looked at myself

- Every repaint as a full-size atlas, base against paint. Close crops of the Brawler band before and after: the band was found and fixed.
- Each reviewer finding against the code, before fixing it.
- The Leech gate B clips: names and lengths are the same in c257df14 and f1170488, the build that went into circle-five.
- `c5_wire`: every animation each mob uses exists in its own base's clips ("missing clips none" for all 10 bodies).
- Every test log line by line.

## Open faults / waiting

- **No in-game frames yet (no-render rule, AMSA at the PC).** The stills job `jobs/shots1.sh` is queued for the render window: the s1 lineup and s2 attack peaks at zoom 8/12 and front/three-quarter, including Argenti, the Drowning Soul and the Leech's Latch, Drain and Coil. Its resume command is in `c5_status.md`. To judge there: the Brawler paint, the Cantor's sink depth, Argenti's +9% luma.
- **The Sullen Hand body.** `c5_hand_body.py` built its glbs (kept out of the game tree) but fails both gates by the numbers: gate A wrist flex stretch 14.3, gate B Rise/Grab/Sink stretch ~30. The cut forearm needs real rig work in Blender with gate renders. Until then hands show as effects only.
- **The Gnasher** pounces and clings on MB6's Rend clip; its own Leap and Cling clips are deferred.
- **The in-game Leech take** (latch and drain hold in motion) needs a take job of its own in the render window.
- **Notes for other owners:**
  - `hands.gd` (c5flow): the warn timer's lambda captures `by`. A Cantor freed inside the warn window prints the engine line "Lambda capture at index 7 was freed"; it is harmless, and `weakref(by)` would quiet it.
  - C3 `MiredSoul`: on a guest, a risen soul stays untargetable. The same fault is fixed in my Drowned.
