# Circle 4 (Greed) build brief

Owner thread: "Build Circle 4 (Greed)". Source of truth for design: Google Doc "Depths of Hell", tab Story Bible / Boss Fights, sections "Circle 4: Greed, Olivier", "Circle 4 floors, mobs and Guardians", "Circle 4 Guardians (Greed)" (approved by AMSA 2026-12-15). The text below copies them.

## Goal
Olivier becomes part of a real run: after Luvart (3-6) the player descends into Circle 4, plays floors 4-1..4-5 (mobs, 5 Guardians, Guardian chest/key/altar rules as in C1-C3), then fights Olivier in the Counting House on 4-6. He drops the Fifth Circle key, Olivier's Balance and boss gem Compound Interest (drop-only, low rate, never in Solomon's shop, like the other boss gems).

## Branch / worktree
- New worktree Documents\Projects\DoH_c4, branch `circle-four` from `tripo-rigs` (7e41a688 or later). Merge tripo-rigs in as it moves.
- Floor indices follow Circle 3 (12-17): Circle 4 = 18-23 (FOURTH_CIRCLE 18, COUNTING_HOUSE 23 = new LAST_FLOOR). Check everything that assumed LAST_FLOOR = 17 (chapel end card, Infinite start, journal, map, saves).

## Floors
1. 4-1 Gilded Gate: entry hall knee-deep in tarnished coins (coin drifts slow you a little, kick up coins and noise).
2. 4-2 Hoarders' Vaults: stacked treasure, misers roll huge weights down lanes (hazard).
3. 4-3 Wasters' Market: stalls of burning spent goods; wasters fling gold.
4. 4-4 Debtors' Prison: cells and chains (leave a hook for Kara's free-a-prisoner task; another thread builds sealed rooms/quests).
5. 4-5 Counting House: the run up to Olivier's arena.
6. 4-6 Olivier's arena (Counting House), wiring the existing Olivier r2 fight (all mechanics already in tripo-rigs) into the floor flow instead of the test spawn.
Look: tarnished gold + verdigris + grime, no clean holy light, no self-lit characters ([[visual-style-rules]]). Ground/walls/props per theme in Blender on the PC (tools/prop_models style), music: reuse the Circle 4 slot if one exists, else menu-safe placeholder and say so.

## Mobs (bodies: the new Tripo bases when the rig thread lands them; stand-ins until then)
- Miser: hunched robed man with a sack; pushes weights. (MB2 robed man + sack)
- Waster: brute that throws coins. (MB5 brute)
- Debt Collector (O-M1) and Beggar Soul (O-M2): models exist. Beggars harmless; killing them gives Blood (StoryTally) and crystals.
- Coin Hound: gilded hound. (MB8)
- Gilded Skeleton: skeleton crusted in gold. (MB1)
- Ledger Imp: steals crystals and runs; catch it. (MB10)
- Usurer: caster whose curse makes damage grow with interest. (MB2/MB3 caster variant)
- Gold Mimic: a chest that bites. (X2 Reliquary Mimic gilded, or a Blender model)
Data-driven bodies (mob_models.json) so the Tripo bases drop in without code changes. Elites/Sins/affixes as in other circles.

## Guardians (stand-in bodies now; Tripo bodies + own rigs later, after AMSA approves the credits)
Berserk at low health as usual. Each with movesets in the FirstGuardian pattern ([[guardian-movesets]]), telegraphs, sounds, VFX in the circle's colours.
1. The Tallyman: gaunt clerk, giant abacus staff + quill. Tally: counter above him counts your hits; on the 10th he answers with Settle Up, a big slam whose damage grows the faster you hit. Attacks: Abacus Sweep (wide swing), Bead Shot (fan of 3 beads), Ink Line (straight ink trail that slows), Audit Stamp (targeted ground stamp). Berserk: counts to 5.
2. The Avarice Twins: thin miser with a hook + fat waster with a sack of gold. Twin rule: if one dies, the other must die within 8 s or the first gets back up at half health. Miser: Hook Pull (drags you), Hoard Shield (guards his twin). Waster: Gold Hurl (arc of coins), Spill (coin patches that slow). Together: Tug-of-War, a chain spun between them you jump/dodge through. Berserk: survivor gains the dead twin's moves.
3. The Golden Calf: four-legged gold idol beast. Shed coins: every charge leaves coins that slow; gold you pick up feeds the Gilt Knight (link the circle's Guardians). Attacks: Idol Charge (long, breaks walls), Gore (horn toss), Gilded Stomp (shockwave rings), Worship (nearby mobs kneel and heal it until you break them). Berserk: double charge bouncing off walls.
4. Madame Usury: elegant moneylender caster. The Loan: at the start she offers +40% damage; accept and she takes back 2x the HP mid-fight; refuse and she fights harder. Attacks: Interest Bolts (grow with each bounce), Signed Contract (binding circle you must leave), Collection Hands (grab from the floor), Foreclose (shrinking safe zone). Berserk: a second Loan, forced.
5. The Gilt Knight: heavy gold armour, gold mace + tower shield. Weight of Gold: hits harder the more gold (Soul Crystals + Calf coins) you carry; spend crystals in the shop first to weaken him. Attacks: Mace Combo (3 hits), Shield Bash, Gold Leaf (cone that gilds the floor and slows), Melt Down (lunge with molten gold). Berserk: armour cracks, faster but takes more damage.
Weapons/props (abacus staff, quill, hook, iron box, gold sack, contract scroll, mace, tower shield) are modelled in Blender, as for the other Guardians.

## Also
- Infinite: add Circle 4 (and Circle 3 if cheap; it was left out) to generated floors, Olivier lair in rematches/Infinite.
- Co-op: host-authoritative like other circles; test the new hazards and Guardian rules in co-op tests.
- Dev console: `floor 4-x`, `guardian <id>`, `lair olivier` etc. as for C3.
- Tests per system; full suite before reporting ready.

## Rules
- NO Claude attribution in git (no Co-Authored-By, no Claude contributor).
- Commit and push as you go (Windows Update can restart the PC). Heartbeat + status in handoff\c4_status.md; long jobs through the wrapper with timeout + .done/.failed.
- Godot slots: share fairly with the rig thread's workers.
- Self-review with an independent reviewer subagent before reporting a milestone READY; check models in close-up at the game camera; no stock white rings/flashes in themed fights.
- No tester build until the whole circle is done (one final build).
- Do NOT spend Tripo credits; Guardian bodies wait for AMSA's yes in this thread.
