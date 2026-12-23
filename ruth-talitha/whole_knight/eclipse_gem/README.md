# Eclipse: the Whole Knight's boss gem

Branch `wk-eclipse-gem` (DoH_wk_eclipse). Skill gem, drop-only, from the Whole Knight alone. The coordinator's default, until AMSA decides: the first win of a save drops it for sure (`first_win_chance` 1.0 in data, plus a story flag that survives save and reload). Later wins (once a rematch exists) roll 8%, like the other boss gems' 8-10%. The Twilight Oath stays a sure drop.

## Files
- `eclipse_gem.gif`: the showcase, made like the other boss gems' (tools/fx_capture.tscn `--skill=eclipse`, BossGemCapture stage, 60 fps game time, every 3rd frame, played at 20 fps). A pack of six mobs and one big one stand round the hero. He casts, the twilight turns through them, and it ends.
- `gif_sheet.jpg`: every 8th GIF frame, with its time.
- `eclipse_cast_closeup.gif`: the cast up close (zoom 3.4, 30 fps): the crouch, the sun darkening over his head, the hands meeting, the fling as the twilight lands.
- `eclipse_gem.mp4`: the video at the game camera (z12, 30 fps, sound). It starts with a title card. Part 1 is out on a floor: a skeleton pack closes in, he casts, the light Sickens them and the dark Burdens and drinks them, then it ends. Part 2 is in the Whole Knight's Pit: first the Twilight works against him (Sickness in the light, Burden in the dark). He casts in the light and the cast isn't broken. Dawn drains his meters, heals him and makes his blows land harder. Dusk quickens him and feeds his mana. Then it ends and the Twilight works against him again.
- `contact_sheet.jpg`: one tile per beat of the video, with its time.
- `gateB_front.jpg`, `gateB_side.jpg`, `gateB_game.jpg`: every frame of the Eclipse_Cast clip (24 fps) from the front, from the side and from the game's angle. Gate B found two faults, both fixed: the shield went through the helm at the overhead meet, and the sword tip went through the floor on the way back to idle.

## What it does
Cast 0.8 s, then its own clip (Eclipse_Cast; the twilight lands 0.4 s in). Cooldown 18 s, 24 mana, lasts 6 s (+0.2 s a level).

**Anywhere but the Pit.** A twilight 4.5 m round the hero walks with him. Its light half starts where he aims, and it turns 60 degrees a second, so every enemy round him gets both halves.
- **Light half:** enemies in it are Sickened. Their blows on him land 25% softer (Guardians and bosses 12%), and his blows on them land 20% harder (+1% a level).
- **Dark half:** enemies in it are Burdened and slowed 35% (Guardians and bosses 15%). Every 0.5 s the dark drinks them: a blow of 15% weapon damage (30% a second, +10% a level), half of it healed back to him.

**In the Whole Knight's Pit.** It turns his Twilight for the hero, and none of it builds while it lasts. His Sickness and Burden drain at 4 stacks a second.
- **Dawn (the light):** healing x1.25 instead of cut, a heal of 1.5% of max health a second, and +20% damage.
- **Dusk (the dark):** +20% move speed, +5 mana a second instead of the drain, and 6% of every blow drunk back as health.

## Balance
Against the other boss skill gems: Forced Ascension costs 26 mana on a 14 s cooldown and hits a 4.5 m ring for 180%. Great Seal costs 20 mana on a 10 s cooldown, for 160% and Condemned. Eclipse costs about the same (24 mana) but has a longer cooldown (18 s), and it is a support skill. It deals much less damage: over its 6 s an enemy spends about 3 s in each half. That is about 90% weapon damage drunk, 45% of it healed back, 3 s slowed, and 3 s at -25% damage dealt and +20% damage taken. Its reach is Ascension's (4.5 m). Its 6% lifesteal is Gluttony's. In the Pit it is the answer to the Twilight for 6 s of each 18. It is strong there by design, since it is that fight's own gem.

## Tests (tests/eclipse_gem_tests.gd: wk_gem_drop, wk_gem_cast, wk_gem_pit, wk_gem_aura, wk_gem_end)
Final run, on the branch head (f02aaa2d, which has story-systems 2b0e1cd2 merged in): `--only=wk_gem_,boss_gems`. 180 ok, 0 FAIL, 0 errors, ALL TESTS PASSED. That run covers all five Eclipse groups and every boss gem's own tests.
- **wk_gem_drop:** it drops only from the Whole Knight. The first win of a save drops it for sure. Later wins roll 8% (checked over many rolls). The flag survives a JSON save and reload. No other boss and no floor loot drops it.
- **wk_gem_cast:** a real 0.8 s windup. Eclipse_Cast plays. The twilight lands at the caster 0.4 s into the clip.
- **wk_gem_pit:** in the Pit, Sickness and Burden don't build while it lasts and drain. Dawn heals and hits harder. Dusk quickens him and feeds his mana. The light doesn't break the cast.
- **wk_gem_aura:** out of the Pit, the turning twilight Sickens enemies in its light (their blows on him softer, his on them harder) and Burdens, slows and drinks enemies in its dark.
- **wk_gem_end:** at the end the field fades and every mark comes off. It also ends if he falls. A co-op teammate's Eclipse is only drawn and changes nothing.

Earlier, wider runs on this branch: `wk_,boss_gems,sound` gave 303 ok and 1 FAIL. The failure was the sound duck timing (-1.8 dB against < -2.0), a flake: it passed in the next run at -4.5 dB. `story_,sound` gave 302 ok and 2 FAIL. Both (unwept: the door opens / the floor remembers it) are story-systems' own baseline and not this branch's.
