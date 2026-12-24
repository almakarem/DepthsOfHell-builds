# The Warden fight (AMSA 2026-12-24 12:22Z: "you should start working on the Warden fight as well")

The fight is no longer on hold. The design was agreed with AMSA (2026-12-08, redesigned 2026-12-14). The Story Bible extract is below and is the source of truth. Build it in full, then swap the real Warden Unbound into the Whole Knight's Split, which uses a stand-in Warden half today.

Base: `story-systems` 62fac421, which has the WK fight, the Pit art, Eclipse, the Twilight Oath and WK sounds. Game branch `warden-fight`, with one worktree and branch per worker on E: (E:\DoH_work\<worker>\), as for the WK round. All agents run at xhigh. No merge without AMSA's card tap in this thread.

## PC load (now)
AMSA is playing on the PC. Blender WORK is allowed: rigging, modelling, gate stills and contact sheets. FILM renders are not: no showcase films, no long Cycles or Eevee sequences until the coordinator says AMSA is asleep. Heavy jobs run only when memory allows:
- Godot: one WK/Warden run at a time through glock.sh, with godot.prio set to thread=wk;
- wkguard v2 / `wkgodot`;
- BelowNormal priority;
- hiddesk.sh for any windowed run.
Blender takes turns with the other threads through bl_fair.sh, and the story-scenes renders go first when renders are allowed.

## What exists to reuse (check and report)
- The Pit arena and its art (wk-pit-art, merged). The Warden fights in this arena. Phase 4's "the floor drops a level" happens here too.
- Burden, the mages' mana drain and the meters from the WK fight. Reuse them, don't fork them.
- The stand-in Warden half in the WK Split: Chain Hook, Trophy weapons stuck in the floor with their hum, Judgement, Fallen Oath, and its sounds (wk_chain_hook, wk_chain_haul, wk_trophy_hum, wk_fallen_oath). Lift what fits into the real kit, and make the Split use the real kit at the end.
- Gideon's restart rule and death flow (gideon-fight-int: normal death, wake in the Hall, the next entry starts from bar 1). Use the same rule here. The Pit is in the Hall, so re-entering the Pit starts at phase 1.
- KeeperChains (story systems): the Warden's chain is Guardians, then bosses, then rematches, then cursed rematches, then him. Beating him finishes step 5.
- AMSA's Tripo Warden body (Hall keeper, assets/characters/npc/warden/, fitted on stock Mage clips) and the Warden's existing Hall voice. Report the voice id from the voice data.
- The beaten bosses' weapons for Trophy Throw: Behemoth's cleaver, Verrier's sceptre, Luvart's halo scythe and Olivier's Balance. Report which ones have in-game models. Use the real models, never placeholders.

## Workers (4, xhigh, own branch + worktree each)
1. **warden_body** (Blender, branch `warden-body`). Use AMSA's skill `tripo-blender-godot-rig-anim`. Give the Tripo Warden body our own rig (gate A: shoulders, armpits, elbows, knees, the tabard as hinge/spring cloth, keys and chains as springs). Model **Duskbinder** in Blender: a huge iron mace head with dull hellfire in its cracks (not bright, not self-lit on the body), a grip, and a LONG chain made of real interlocked 3D links. Clips (gate B), 60 fps:
   - idle (mace carried UP and ready on the shoulder or held high, never resting on the floor), heavy walk with big arm swing, run, turn;
   - Broken Oath (3 swings, the third held very long), Dusk Quake slam, Pit Charge (the ONLY move where the mace drags: that is the bible's design), Chain Hook (throw, pull, then a slow overhead), Shackles cast, Iron Rain call, Flail Orbit spin (growing circle), Ember Rise, Trophy Throw (hurl), hook-back (chain sweep), Crater slam, Sinking Step (sink, then rise under the hero);
   - The Pit Swallows, the Unbound transition (visor flare, no helm off), Snuff the Torches, Blood Tithe (drinks from the chained souls), Fallen Oath combos (mace and chain together);
   - hit react, stagger, defeat (he kneels and survives, no death collapse), talk idle.
   Arm-fix gates, joint caps, face/prop occlusion and the attack-silhouette page at the game camera, facing it and at front-left and front-right too. Check close-ups of shoulders, armpits, hands and knees on every clip's extreme frames before reporting READY. The Hall keeper moves to the new rig (idle and talk), with a before/after.
2. **warden_fight** (game code, branch `warden-fight`). Build the whole kit from the bible, every attack data-switchable per phase:
   - always on: Burden, Hollow Hunger, Quake breaking casts (the mana is still lost), Binding Chain on casts over 0.6 s, Unhallowed ground, torchlit circles, very high poise;
   - bar 1 with 3 notches: P1 Jailer, P2 Lockdown (+ Trophy Throw), P3 Gravity + The Pit Swallows;
   - bar 2: Warden Unbound with Dark of the Pit, Snuff the Torches (~60%), Blood Tithe (~30%) and Fallen Oath (<25%; some swings flash white = Gideon's old parry tells);
   - Trophy Throw uses ONLY bosses beaten in this run, each with its own mechanic. Stuck weapons are obstacles until he hooks them back. If none are beaten, he skips Trophy Throw;
   - death = full reset; the quest gate; a dev console command to start the fight and jump to phase and bar;
   - drops: Duskbinder (1.0 on the first win, then the normal boss rate) and Iron Gate (0.5), the same pattern AMSA approved for Gideon (Dawnbreaker, Sun Sigil 0.5);
   - after-fight talk; he survives and stays in the Hall.
   Run on a stand-in body until warden_body lands, then swap. Last step: the WK Split's Warden half becomes the real Warden Unbound (his body, phase-4 kit and Fallen Oath), keeping the Split's 10 s rule, combos and wipes.
3. **warden_fx_items** (branch `warden-fx`):
   - VFX for every attack: darkness, weight and dull hellfire, never clean holy light;
   - **Iron Gate** gem: while active you can't be knocked down. Make its effect and a GIF;
   - **Duskbinder** as a hero weapon: model on the floor, in the hand and in the bag, stats, and a heavy two-handed chain-mace moveset that is slow, breaks guard and knocks down. Reuse the Twilight Oath's chain tech. Carry rules: held up, ball never trailing, judged ON SCREEN at the game camera facing it.
4. **warden_audio** (branch `warden-audio`):
   - SFX from library layers, as the WK did (mace whoosh and impact, quake, chain lash and haul, shackles, cage drop, ember rise, the floor collapse, torches snuffed and relit, the Blood Tithe drink, visor flare);
   - wire his voice lines. I make the spoken lines from the cloud: push `audio_req/warden_voice.json` (ids + text below + his existing voice id) to this builds branch, and I return the takes. The voice keeps his Hall voice; the fight voice fx can match the WK "Pit throat".

## Draft voice lines (mine, AMSA may change; he hints at Gideon "as if he were a different man", never says "Ajvar")
- shout_aggro_0: "The Pit keeps what it holds."
- warden_engage_0 (first time): "I knew a man who fought you for sixteen days. He walked away. I stayed."
- warden_phase_lockdown_0: "No one leaves the Pit unchained."
- warden_phase_gravity_0: "Feel how heavy you've become."
- warden_trophy_0: "You remember this one?"
- warden_pit_swallows_0: "Down. All of it."
- warden_unbound_0: "I have no prayer. I have the dark."
- warden_snuff_0: "Put out the light."
- warden_tithe_0: "The chained pay the tithe."
- warden_fallen_oath_0: "I swore an oath once."
- warden_hero_death_0: "Down you go. Again."
- warden_defeat_0: "Enough. We rode together once, he and I. Same order, same oath. He kept the oath. I kept the rest."
- warden_hall_after_0: "His name was Gideon. Mine... I don't use it anymore."

## Rules (all standing)
- Before reporting READY, check close-ups yourself (shoulders, arms, armpits, hands, knees). Compare after against before on anything already merged. Passing tests is not enough.
- Weapons are held UP and ready, never tipping or trailing on the floor. The one exception is the Pit Charge drag, which is designed to drag.
- VFX: the origin is the body part that casts; real 3D in the world; chains are real 3D link meshes, not cards; rings carry his own colour (never white outlines); subtle telegraphs; nothing self-lit on characters; it must read clearly at zoom 8.
- No hexagram, pentagram, cross or other occult or religious symbols in any VFX or decal.
- No old or Classic look options and no look switches.
- Really good, not PERFECT: fix what shows in game.
- Git author TheAMSA <10278112+almakarem@users.noreply.github.com>, no Claude attribution anywhere. Strip .import/.uid noise before any merge.
- Review packs go to this builds branch under `warden/<piece>/` as full-size crops plus a README. I check them, then Fable checks the finished piece. I send AMSA the video when film renders are allowed. Merge only on AMSA's tap.

---
## Story Bible extract: The Warden of the Pit, Hell's knight
Gideon's dark mirror, and just as hard. Gideon is light and lightning: fast, from the sky, and the shadows are safe. The Warden is darkness, weight and hellfire: slow, from the Pit below, and the light is safe. Two health bars: the first has three notches for three phases, the second is a full bar for the fourth phase. Dying anywhere restarts from the very beginning, every time. He is the last step of his own keeper quest line.

Who he is: Gideon's shadow, the evil side of him: the part of Gideon that killed Ajvar and walked away from the family, kept in Hell as Heaven's price for sending Gideon down. His old name is Noedig, Gideon spelled backwards. In his talks he hints that he knew Gideon, that they were of the same order and travelled together, as if he were a different man.

Look: his Hall model as he is: heavy plate the colour of old soot and dried blood, a closed horned helm with an ember visor slit, a dark red tabard with the key-and-chain emblem, keys and chains. He keeps the helm on for the whole fight.

Weapon: Duskbinder, a huge iron mace on a long chain, the opposite of Dawnbreaker, its head wreathed in dull hellfire. Every hit is slow, heavy and very readable, but it breaks guard, drains stamina even through a block, and knocks you down.

Arena: the Pit, a lower floor of the Hall with the same shape but much bigger, like its basement: torches on chains, chained-soul posts, cages, and his gate at the far end.

### Always on
Burden (Gideon's Sickness flipped): near him you grow heavier. You move slower, your dodges get shorter and stamina comes back slower. It drains when you back off; holy shards and high Humanity slow it.

Hollow Hunger (for mages): inside Burden range your mana stops regenerating and drains. The drained mana feeds Duskbinder, so his next slam hits harder and wider.

Quake: every heavy slam sends a tremor through the floor. On the ground when it lands, you stumble and any cast is broken, and against him a broken cast still costs its mana. Dodge or jump the tremor.

Binding Chain: start a long cast (over about 0.6 s) and a chain lashes at you with a short tell. Dodge it and your cast is cancelled; take it and you are rooted and lose more mana. Quick casts are never interrupted.

Unhallowed ground: your Blood and Curse grow stronger but healing is cut, and the floor his hellfire scorches burns you.

Light feeds the caster: inside the torchlit circles mana regenerates normally and casts can't be interrupted.

Very high poise, like Gideon.

### Bar 1, phase 1: The Jailer
Broken Oath: three mace swings; the third is held very long to punish an early dodge (the twin of Oath Combo).
Dusk Quake: a slam that sends rings of shockwave with one gap to dash through (the twin of Dawn Arc).
Pit Charge: he charges dragging the mace; the furrow is burning tar that slows and burns.

### Bar 1, phase 2: Lockdown
Chain Hook: pulls you in, straight into a slow overhead swing you must dodge late.
Shackles: chains burst from the floor and root you; mash free before the mace lands.
Iron Rain: cages drop from the dark; break out before he reaches you.
Flail Orbit: he spins Duskbinder on its chain in a growing circle; step through on the right beat.
Ember Rise: hellfire bursts up through the floor cracks in lines (the opposite of holy rain).
Trophy Throw (from phase 2 on): he hurls the weapon of a boss you have beaten in this run, and each one lands with its own mechanic. Behemoth's cleaver sticks where it lands, then chops a line toward you twice. Verrier's sceptre plants itself and lays an Edict zone where you can't dodge for a few seconds. Luvart's halo scythe circles the arena edge as a spinning ring that tightens inward. Olivier's Balance lands as a giant scale: the pan you stand on sinks and slows you, and the other pan flings coins. Later Princes add theirs. Stuck weapons stay on the floor as obstacles until he hooks them back with Duskbinder's chain, and the chain sweeps the floor on its way back.

### Bar 1, phase 3: Gravity
Crater: where the mace lands it leaves a gravity well that pulls you in for a few seconds (the twin of the stuck hammer).
Sinking Step: he sinks into his own shadow and rises under you; the only warning is a dark pool at your feet (the twin of Thunder Step).
The Pit Swallows (wipe): the floor collapses and only the chained islands hold, where the chains still glow (the twin of Final Judgement).

### Bar 2, phase 4: The Warden Unbound
No prayer and no helm off: his visor flares, the floor drops a level, and the second bar fills in red under a new name.
Dark of the Pit: the arena goes black and only small torchlit circles are safe (the reverse of Sword of Heaven).
Snuff the Torches (wipe, about 60%): his shadows creep to put out the three torches; relight them before the dark takes the room (the twin of Ground the Storm). Mages lose their safe circles first.
Blood Tithe (wipe, about 30%): he drinks from the chained souls round the arena to heal fully; break their chains in time or the fight is lost (the twin of the Unbroken Prayer).
Fallen Oath (below 25%): mace and chain together, Burden builds twice as fast, and some swings flash white, Gideon's old parry tells coming back as he remembers who he was.

Drops: Duskbinder (mace) and the boss gem Iron Gate (while it is active you can't be knocked down). Beating him finishes his quest line; he survives and stays in the Hall.

Keeper chain: beat Guardians, then bosses, then rematches, then cursed rematches, then him. Rewards: trophies, more of the Pit opened, the floor where Gideon's sealed door spawned, and at the end his own fight.

Endings: in Way Out, the Whole Knight rises with the freed souls. In Throne, the Warden serves the Hollow. In Crown, he chains himself in the Pit forever.
