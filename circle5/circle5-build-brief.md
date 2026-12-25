# Circle 5 (Wrath) game build brief

Owner thread: "Build Circle 5 (Wrath)". AMSA 2026-12-25 17:07Z: "finish circle 5 and all the animations, polish everything and make sure everything is properly done"; "In regards to all the issues fix them don't come back to me asking me if it is okay or not"; "collect all of the things we will do and merge all of them tomorrow morning". So: build the whole circle into the game, fix what you find without asking, and have it ready to merge on the morning of 2026-12-26 (Riyadh). Design source: Google Doc "Depths of Hell" (Story Bible "Circle 5: Wrath, Gressil" and Boss Fights "Circle 5 Guardians (Wrath)" + "Gressil", approved by AMSA 2026-12-24). The design text is copied below.

## Goal
After Olivier (4-6) the player goes down into Circle 5, plays 5-1..5-5 (mobs, the 5 Guardians, the usual Guardian chest/key/altar rules), rides the Crossing at the end of 5-3, and fights Gressil in the Mire on 5-6. He drops the Sixth Circle key, the Filth Aspergillum (wand) and the boss gem Defile (drop-only, low rate, never in Solomon's shop).

## Branch / worktree (on E:)
- Game branch `circle-five` from the newest `next-build` tip (the build thread's branch; the build goes first on the PC). Merge in `c5-floor` (approved swamp look, AMSA 2026-12-25 11:46Z) and each `c5-rig-*` branch once its clips pass my check. Keep merging next-build in as it moves, so the morning merge is clean.
- Floor indices follow Circle 4 (18-23): Circle 5 = 24-29 (FIFTH_CIRCLE 24, MIRE 29 = new LAST_FLOOR). Check everything that assumed LAST_FLOOR = 23 (Olivier end card moves to 5-6, chapel/Hall exits, Infinite start, journal, map, saves, the 4-6 portal).

## Bodies (all on AMSA's PC, no Tripo credits)
- Own rigs + clips: Gressil, the Washer, Ragnar, Phlegyas, the Cantor, the Mire Leech, the Fury (one body, three looks: Alecto, Megaera, Tisiphone, each with her own hair, weapon and colour, repainted in Blender).
- Mobs on the existing Tripo bases with mud-caked looks (as the Circle 4 mob variants): Brawler (MB5 brute), Gnasher (MB6 lean wanderer), Mire Hound (MB8), Wrath Knight (MB4), Mud Imp (MB10), Sullen Drowned (X8 Mired Soul), Sullen Cantor (MB2 robed man, head and shoulders above water). Argenti, the Drowning Soul and the Sullen Hands reuse existing bodies. No old/Classic looks.
- Blender props: the skiff (high prow), the pole, the Signal Tower, braziers/signal fires, bells, the giant wing, Guardian weapons (Washer paddle + shroud, Ragnar axes, Phlegyas pole, Cantor bell, Furies torch/whip/sickle, Gressil aspergillum).
- Medusa's head is an effect: a huge face of black water rising out of the Styx.

## Design (copied from the Google Doc, Story Bible)
## Circle 5: Wrath, Gressil
Gressil, Third Prince of Thrones and Demon of Impurity, holds the Styx, where the wrathful brawl in the mud and the sullen lie drowned beneath it. His mirror, look, fight and phases are in Boss Fights, along with the kits of the circle's five Guardians.
- Last words: "Scrub all you like. The child saw the horns." It leads into his journal (the horns and Talitha's drawing) and into meeting her right after.
- Weapon: the Filth Aspergillum, a holy water sprinkler that flings filth. As Ajvar's weapon it is a wand whose shots splash and Stain enemies.
- Drops: the Sixth Circle key, the Filth Aspergillum (wand), boss gem Defile (your hits leave filth puddles that slow enemies and cut their healing).
- Seat gift: Unwashed. If Ajvar takes it, he can never be Stained again, and enemies that hit him get Stained.
### Circle 5 floors and circle rules
The floors follow Dante's walk through the Styx (Inferno, Cantos 7 and 8): a black stream pours into the marsh, the wrathful fight in the mud, the sullen gurgle a hymn under it, a tower lights signal fires, and the angry boatman Phlegyas rows across.
Floors:
- 5-1 The Fouled Spring: a boiling black spring running down into the marsh, the first thing Gressil made dirty. The mud starts here.
- 5-2 The Brawling Flats: open mud where wrathful souls fight each other.
- 5-3 The Signal Tower: a ruined tower and jetty. Lighting its fires calls the boatman.
- The Crossing: at the end of 5-3, Phlegyas rows Ajvar across in a short boat ride of about 2 minutes, and Ajvar defends the boat from souls climbing aboard. It is a set piece, not a full floor. If Phlegyas was spared he rows, grumbling; if he was finished, Ajvar poles the boat himself, a slower and harder ride. Midway, Filippo Argenti (Dante's wrathful knight) climbs out of the mud and grabs the boat; Ajvar knocks him off and the other souls tear him apart. The water has to look right before it goes in, so it builds on the game's liquids overhaul.
- 5-4 The Sullen Choir: boardwalks over deep water, where bubbles rise and a gurgled hymn comes from below.
- 5-5 The Sinking Isles: the last islands before the Mire. The water slowly rises, the circle's first soft timer.
- 5-6 The Mire: Gressil's arena.
Circle rules (each one teaches one of Gressil's three systems, the way Circle 4's coins teach Olivier's Scales):
- Mud and Stain: mud slows you and stacks Stain, which lowers healing. Rare clean pools wash it off.
- Infighting: wrathful mobs hit anything near them, each other included, so packs can be pulled into each other.
- Hands below: bubbles in deep mud mean a hand is about to grab your legs for a second.
- Rising water: on 5-5 only.
- No Rage rule for the player: Stain already cuts healing. Rage belongs to one of the circle's Guardians instead.
### Circle 5 mobs
Two families live in the Styx. The wrathful fight on top of the mud and hit anything near them, each other included. The sullen stay under it and drag you down. Most are new looks on the Tripo bases. Every body gets close-up checks and every effect a review before it ships, so nothing looks cheap.
Wrathful:
- Brawler: a big mud-caked soul who punches and headbutts (brute base).
- Gnasher: a lean soul who leaps on you and bites, and holds on until you shake it off (lean wanderer base).
- Mire Hound: mud-caked hounds that hunt in packs (hound base).
- Wrath Knight: a heavy knight whose armour glows hotter the more you hit him, until he charges. The circle's big heavy (knight base).
- Mud Imp: throws mud balls that add Stain (imp base).
Sullen:
- Sullen Drowned: rises out of deep water, grabs you and drags you under, then sinks and comes up somewhere else (Mired Soul body).
- Sullen Cantor: a drowned choir singer with only its head and shoulders above the water. Its hymn slows you and calls the hands (robed man base).
- Mire Leech: a giant leech that drains health and adds Stain (its own new Tripo body).
- Sullen Hands: the hands that grab from the bubbles. A floor hazard that Gressil's fight uses too (cut from an existing body's arm).
Harmless:
- Drowning Soul: a soul sinking in the mud, like Circle 4's Beggar Soul. Hold a button to pull it out for Humanity, or kill it for Blood. It sets up the moment in Gressil's fight where a drowning soul is pulled out with a spring.
### Circle 5 Guardians
Their kits are in Boss Fights.
- 5-1 The Washer: a washerwoman scrubbing a stained shroud; at full Stain she wraps you in it, and she fouls the clean pools.
- 5-2 Ragnar, the Infernal Berserker: Rage fills from every hit he gives or takes, then Frenzy; back off to cool him.
- 5-3 Phlegyas, the Boatman: signal fires mark where his skiff rams next. Spared, he rows Ajvar across; finished, Ajvar poles the boat himself.
- 5-4 The Cantor of the Sullen: the choir's hymn sets the beat for the grabbing hands; kill the singers and he surfaces.
- 5-5 The Furies: three sisters who avenge each other on sinking islands, and call up Medusa's head at low health.
### Circle 5 story moments
- Memory room: Talitha's birth. Its torn page is where her name comes from: "Little girl, get up."
- Ruth's scene: the banns.
- Merchant quest 5, A Fallen Feather: a giant pale wing lies half-sunk in the mud of the Sullen Choir (5-4), filthy except for one clean feather. The hymn stops while Ajvar pulls the feather out, a quiet hint that the wing was Lucifer's own. His voice slip comes right after this quest.
- Meeting Talitha: after Gressil, a short film in the Merchant's back room, like the memory rooms. "You took so long. Grandpa said you would come." Players who missed Glimpses 1 to 3 only hear humming behind the shut back door, a hint for the next run.
- Gressil's journal: the horns and Talitha's drawing.
- Holy shards: the seed picks the circle's 3 spots from these hiding places: a beam of light on top of the Signal Tower (5-3), inside a drowned bell in the Sullen Choir (5-4), carried by a glowing Wrath Knight, and under a boulder pushed aside on the Sinking Isles (5-5).
- Sealed rooms (chain seals): the braziers are Phlegyas' signal fires, the bell sequence plays the drowned hymn, the offering is an urn of clean water that spills if Ajvar gets Stained, and the escort is a Drowning Soul pulled from the mud.
- Unwept: here they sit sunk to the shoulders in the mud.

## Guardians and Gressil (copied from Boss Fights)
### Circle 5 Guardians (Wrath)
Approved by AMSA 2026-12-24. Berserk at low health as usual. They get harder floor by floor.
### The Washer
Look: a hunched washerwoman, from the old tales of the Washer at the Ford, who has scrubbed the same stained shroud in the black spring for centuries.
- Shroud: her hits stack Stain. At full Stain she wraps you in the shroud (a big grab) unless you have washed in a clean pool, and she fouls the pools one by one. A small taste of Gressil.
- Attacks: Wet Sheet Lash, Beater Slam (her washing paddle), Shroud Throw (blinds and slows), Boil Over (scalding steam from the spring).
- Berserk: she fouls every pool at once.
### Ragnar, the Infernal Berserker
Look: from the original design doc, a berserker cursed with eternal bloodlust, swinging two enormous axes.
- Rage: his meter fills whenever he hits anything and whenever he is hit. At full he goes into Frenzy, faster and unstaggerable. Backing off and dodging for a while cools him down. Wrathful mobs in the room feed his Rage when he hits them.
- Attacks: Twin Axe Whirl, Leap Smash, Headbutt Grab, Soul Throw (picks up a wrathful soul and hurls it at you).
- Berserk: Frenzy never ends.
### Phlegyas, the Boatman
Look: Dante's furious ferryman of the Styx, with a long pole and his skiff.
- Signal Fires: the tower's fires flare to show the water lane his skiff will ram down next.
- Attacks: Pole Sweep, Pole Vault (lands on you), Skiff Ram, Tow Hook (drags you into the water).
- Berserk: he sets the skiff alight and rams with a fire trail.
- After the fight: spared, he rows Ajvar across, grumbling. Finished, Ajvar poles the boat himself, a slower and harder ride (the Crossing, in Story Bible).
### The Cantor of the Sullen
Look: a huge drowned choirmaster who never fully rises from the mud.
- The Hymn: the choir's singing sets the beat, and the hands grab on the beat. Killing the singers breaks the hymn and he surfaces, open to hits.
- Attacks: Bubble Burst, Drag Under, Mud Wave, Choir Call (more singers).
- Berserk: he rises all the way out of the mud, huge and slow.
### The Furies
Look: Alecto, Megaera and Tisiphone, the three sisters of vengeance. They share one body with three looks, each with her own hair, weapon and colour, so they read apart at a glance.
- Vengeance: whichever sister you hit, the other two punish you for it. Killing one makes the others stronger, so damage has to be spread.
- Sinking Isles: each holds an island, and the islands sink one at a time as the water rises.
- Medusa: at low health they call up Medusa's head, a huge face of black water rising out of the Styx (an effect, not a model). Turn your back on it, because attacking toward it turns you to stone for a few seconds.
- Step up: the next step after Circle 4's Twins, with three bodies and three rules at once.
### Gressil
Third Prince of Thrones, Demon of Impurity
- Tier: 3 (three systems at once).
- Circle: 5, Wrath. The Styx, where the wrathful brawl in the mud and the sullen lie drowned beneath it. Here it becomes the Mire.
- Mirror of Ajvar: Gressil believes nothing can ever be washed clean. Ajvar believed he could wash Hell off and live clean on earth. "You wore a man's skin for centuries. Did it ever feel clean?"
- Look: a tall, thin Throne whose once-white robes are soaked black from the hem up, matted wings dripping tar, a cracked porcelain face leaking filth. His weapon is an aspergillum, the holy water sprinkler, that flings filth.
- Effects look: the filth is black tar with an oily sheen and brown-green muck, and his white porcelain face keeps cracking. Clean water is the only clear, bright thing in the whole circle, so at a glance bright means safe and dark means danger.
- Arena: a black swamp under a low ceiling, wrathful souls brawling in the mud, bubbles where the sullen lie.
### Mechanics
- Stain: his hits and the mud stack Stain, which lowers your healing. Clean springs wash it off, but he fouls them one by one.
- The Wrathful: brawling souls attack anything near them, him included. Lure them into him.
- The Sullen: hidden hands under the mud grab your legs. Watch for bubbles.
- Wash or be washed: a clean spring cleanses you, or its water thrown on his mask cracks it for heavy damage. Always yourself or the fight. Pulling a drowning soul out with a spring raises Humanity.
### Phases
- The Stain: aspergillum swings, Filth Spray, Mire Tide.
- Wrath: he drives the brawlers into a rush and drags you under with a Drown grab. The mud rises.
- Nothing Is Clean: the mask shatters, the arena becomes mire, he fouls every spring but the last. That last spring is your one big chance to wash him. Soft time limit: the mud keeps rising until only islands remain.
### More attacks
Six more moves on top of the phase moves, so he is harder than Olivier. Each one can be switched on or off, so any extras can move to his cursed altar rematch instead.
- Sprinkle Combo: three aspergillum swings; the last one flings a fan of filth that leaves Stain puddles.
- Baptism of Filth: filth rains down on marked circles across the arena.
- Tar Wings: his wings fling tar feathers in a ring that stick to the floor and slow you.
- Fouling: he plunges the aspergillum into a clean spring to foul it. Hit him during it and the spring stays clean, so it is also your opening.
- Unclean Touch: a quick palm strike that doubles the Stain you carry.
- Sink and Foul (phase 3): he sinks into the mire and comes up under a spring. Bubbles show where.
Drops: the Filth Aspergillum (a wand whose shots splash and Stain enemies) and the boss gem Defile (your hits leave filth puddles that slow enemies and cut their healing).

## Effects, music, voices
- Effects: black tar with an oily sheen and brown-green muck; Gressil's white porcelain face keeps cracking; clean water is the only clear, bright thing (bright = safe, dark = danger). Each Guardian's attacks in its own colour, from the body part that casts, 3D in the world, readable at zoom 8; no stock white rings. Water uses the liquids presets marsh + styx (scripts/world/liquids.gd).
- Music (6): the marsh loop, the Sullen Choir loop with the drowned hymn under it, the Crossing, Gressil's three phases. Voices: Gressil, the Washer, Phlegyas (grumbling while he rows), the Cantor's gurgled hymn, the Furies (three voices, sometimes together), Ragnar roars, Argenti screams. Write the requests (lines, efforts, music briefs) to builds circle5/audio_req/<id>/; the cloud thread makes them (ElevenLabs) and pushes circle5/audio_out/. AMSA said not to ask him, so the thread picks the voices.

## Also
- Co-op: host-authoritative as in the other circles (Stain, rising water, the boat ride, Guardian rules); test them in co-op.
- Dev console: floor 5-x, guardian <id>, crossing, lair gressil, as for Circle 4.
- Infinite: add Circle 5 floors + Gressil lair after the main flow works.
- Tests per system; the full suite before reporting READY; a headless parse check before every push.

## Rules
- NO Claude attribution in git. Commit and push as you go.
- Review takes and stills on Forward+ D3D12 (what AMSA plays), windowed runs through hiddesk.
- Close-up checks (shoulders, arms, armpits, hands, knees) on every clip before it goes into a pack; compare after against before. An independent reviewer subagent before READY.
- Build first on the PC; memcap, Blender queue via block.sh (rank 3), no own queue tricks.
- No Tripo credits. Merges into next-build only in the morning merge (the build thread collects them).
