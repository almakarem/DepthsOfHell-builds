# Eclipse: the Whole Knight's boss gem

Branch `wk-eclipse-gem` (DoH_wk_eclipse). Skill gem, drop-only, from the Whole Knight alone. The coordinator's default, until AMSA decides: the first win of a save drops it for sure (`first_win_chance` 1.0 in data, plus a story flag that survives save and reload). Later wins (once a rematch exists) roll 8%, like the other boss gems' 8-10%. The Twilight Oath stays a sure drop.

## Files
- `eclipse_gem.gif`: the showcase, made like the other boss gems' (tools/fx_capture.tscn `--skill=eclipse`, BossGemCapture stage, 60 fps game time, every 3rd frame, played at 20 fps). A pack of six mobs and one big one stand round the hero. He casts, the twilight turns through them, and it ends.
- `gif_sheet.jpg`: every 8th GIF frame, with its time.
- `eclipse_cast_closeup.gif`: the cast up close (zoom 4.6, the view lifted 1.4 m, 30 fps). His whole body, with room over his head for the dark sun: the crouch, the hands raised to the sun, the fling as the twilight lands.
- `eclipse_gem.mp4`: the video at the game camera (z12, 30 fps, sound). It starts with a title card. Part 1 is out on a floor (the Witch's Larder): a skeleton pack closes in, he casts, the light Sickens them and the dark Burdens and drinks them, then it ends. Part 2 is in the Whole Knight's Pit: first the Twilight works against him (Sickness in the light, Burden in the dark). He casts in the light and the cast isn't broken. Dawn drains his meters, heals him and makes his blows land harder. Dusk quickens him and feeds his mana. Then it ends and the Twilight works against him again.
- `contact_sheet.jpg`: one tile per beat of the video, with its time.
- `still_larder_z12.jpg`, `still_larder_z8.jpg`, `still_pit_dawn_z12.jpg`, `still_pit_dusk_z12.jpg`: single frames at the game camera, on the Witch's Larder's purple floor (zoom 12 in play, and zoom 8 on the undimmed floor) and in the Pit.
- `gate_<setup>_<view>.jpg`: gate B on Ajvar's in-game body, in Godot (tools/boss_gems/eclipse_gate.tscn). Every frame of the cast at 24 fps (the windup, Eclipse_Cast to its end, and on into the idle), from the front, the side and the game's angle, for three setups: `sword_and_shield_round` (a one-handed sword and an ordinary round shield), `twilight_oath` (the Oath's flail and sun shield) and `greatsword` (a two-hander, held in his right hand). The effect is left out so the body reads. Round 3: bigger tiles, cropped to the whole move, so every weapon tip is in frame.
- `gate_<setup>_fling.jpg`: round 3. Only the fling and the settle into the idle, one row per frame (front, side, game), large, labelled with the fling's weight and its angle under level.

## What it does
Cast 0.8 s, then its own clip (Eclipse_Cast; the twilight lands 0.4 s in). Cooldown 18 s, 24 mana, lasts 6 s (+0.2 s a level).

**Anywhere but the Pit.** A twilight 4.5 m round the hero walks with him. Its light half starts where he aims, and it turns 60 degrees a second, so every enemy round him gets both halves.
- **Light half:** enemies in it are Sickened. Their blows on him land 25% softer (Guardians and bosses 12%), and his blows on them land 20% harder (+1% a level).
- **Dark half:** enemies in it are Burdened and slowed 35% (Guardians and bosses 15%). Every 0.5 s the dark drinks them: a blow of 15% weapon damage (30% a second, +10% a level), half of it healed back to him.

**In the Whole Knight's Pit.** It turns his Twilight for the hero, and none of it builds while it lasts. His Sickness and Burden drain at 4 stacks a second.
- **Dawn (the light):** healing x1.25 instead of cut, a heal of 1.5% of max health a second, and +20% damage.
- **Dusk (the dark):** +20% move speed, +5 mana a second instead of the drain, and 6% of every blow drunk back as health.

## The look (rounds 2 and 3)
No star sigils anywhere: the Eclipse draws everything itself with its own shaders.
- **The floor out of the Pit:** the light half is warm, gold-lit ground with slow sun rays. The dark half is cold, deep violet to black, with wisps curling through it and dark smoke rising off it. Between them is a hot gold-white seam with a dark lip. The rim is gold over the light and violet over the dark, marked inside with plain ticks (every third mark) and dots. Round 3 took out the crosses and the X/Y marks that read as runes. The halves differ by value, so they read on the Larder's purple floor at zoom 8 and 12.
- **At his feet:** the eclipse itself, a sun disc with the moon cutting across it and short rays. It grows on the floor through the windup (the Eclipse's own windup, not the stock cast effect). It flares out to the field's edge at the burst.
- **Over his head:** the 3D dark sun with its corona. During the cast, ten streaks of light rise from the floor's eclipse into it, each with a pulse running up it. These replace the old flat sprites.
- **On enemies:** a gold sun-ring with rays under the Sickened. A ring of dark chain links on a pool of violet, with dark smoke rising, under the Burdened. One SICKENED and one BURDENED word per cast, over the enemy farthest out in each half, 0.45 s after ECLIPSE so they don't pile up. Round 3: BURDENED is ice-white with a dark outline (it was a pale lilac that sank into the purple floor).
- **The drain (round 3):** a soft blood-red thread from each Burdened enemy, with a dark backing and soft (antialiased) edges. It is widest and brightest at the enemy, so it reads as a pull out of them even in the dark half. It sags a little, and it fades out completely by 55% of the way to him. No red reaches his body, even from an enemy straight in front of him (round 2 still left a thin red line over his legs there).
- **In the Pit:** the DAWN/DUSK words are bright with a dark outline (DUSK is a light coral, no longer a dark red).

## Gate B on Ajvar (rounds 2 and 3)
The cast was run in Godot on his real body: Player.dress, the weapon from the game's own hands and swing pose, and the retargeted Eclipse_Cast. It was shot every frame at 24 fps from the front, the side and the game's angle, for three setups. Every Eclipse_Cast frame was checked as a near-full-size close-up of the shoulders, elbows, hands, head and horns, in the game view and the side view, with the front view where the other two overlap. No clipping was found in any setup:
- **The overhead moment:** the blade, the round shield, the Oath's flail and sun shield, and the greatsword all stay clear of the horns. From the game's angle, a sword hand, the flail handle or the greatsword's hilt passes in front of a horn, but the side and front views show it 0.15-0.35 m away.
- **The crouch:** the blades and the flail sit in front of his face with a clear gap. The shields sit in front of his chest.
- **The fling (round 3):** the clip's own end threw both arms out dead level with straight elbows and held them there for half a second. From the game's camera that read as a T-pose. A new layer on the hero's skeleton, EclipsePose (scripts/player/eclipse_pose.gd), now redraws it as a real fling. It runs right after the PoseLayer, so the hand grip, the springs and the correctives still act on it. The arms sweep out and down to 38 degrees under level, a little behind the shoulder line, with the elbows soft (bent about 27 degrees). The chest opens and the head tips up to the dark sun. It holds for 0.17 s, then the arms sink toward the idle's hang (72 degrees) as the clip ends. Only Eclipse_Cast uses it.
- **On Ajvar, his hands don't meet overhead:** he raises them in a V, about shoulder-width apart, which reads as lifting them to the sun. He holds the greatsword in his right hand only, with his left hand open to the sun.
- **The end of the clip and the blend into the idle (round 3):** two takes caught a flick here, and both are fixed:
  - r6: in the clip's last 0.14 s the fling handed back to the clip's level end, so the blade (and the flail and the sword) swung back up to flat for two frames before the idle took it down again.
  - r7: holding only the arms' aim through the crossfade let the hand's own rotation follow the idle under it, so the blade tipped about 25 degrees above level on the way.

  Now the whole arm (upper arm, forearm and hand), as drawn on the clip's last frame, holds for 0.18 s while the idle crossfades in under it. Then each bone turns straight to the idle's pose over 0.18 s, so the weapon goes the short way from its angle at the end of the fling to the idle's. A cast cut short eases out the same way, in 0.15 s. Two tests guard it. The hands may not go more than 2.5 cm past the idle's own carry on the way. The weapon hand's turn must stay within 8 degrees of that short way.
- **The greatsword's hold and sink (round 3, after review of r8):** on the greatsword alone, the blade kept turning in his hand through the hold and then swung round behind his legs as the arms sank. The greatsword is the one setup with a two-handed grip, where his left hand takes the hilt. The game turned that grip back on the moment the cast released him, mid-clip, and its reach twisted the holding hand. Now the grip stays off while the fling has his arms and comes back once it has let go. His left hand then reaches up and takes the hilt over about 0.2 s, smoothly. The greatsword now holds still through the hold, like the other two, and the blade stays in front of him through the sink and into the idle. The sword-and-shield and Oath frames are pixel for pixel the same as before.
- **The windup before it** is the stock gem windup, which every gem plays. It holds the greatsword upright just in front of his face, and the round shield in front of his face with the blade behind it. Both are close, with no clipping.

## Balance
Against the other boss skill gems: Forced Ascension costs 26 mana on a 14 s cooldown and hits a 4.5 m ring for 180%. Great Seal costs 20 mana on a 10 s cooldown, for 160% and Condemned. Eclipse costs about the same (24 mana) but has a longer cooldown (18 s), and it is a support skill. It deals much less damage: over its 6 s an enemy spends about 3 s in each half. That is about 90% weapon damage drunk, 45% of it healed back, 3 s slowed, and 3 s at -25% damage dealt and +20% damage taken. Its reach is Ascension's (4.5 m). Its 6% lifesteal is Gluttony's. In the Pit it is the answer to the Twilight for 6 s of each 18. It is strong there by design, since it is that fight's own gem.

## Tests (tests/eclipse_gem_tests.gd: wk_gem_drop, wk_gem_cast, wk_gem_fling, wk_gem_pit, wk_gem_aura, wk_gem_end)
Round 3, `--only=wk_gem_,boss_gems,swing_poses,held_stow,player_attacks` (all six Eclipse groups, every boss gem's own tests, and the hero's weapon-pose, stow and attack tests, since the fix touches the shared swing pose; story-systems 2b0e1cd2 is merged in), on the branch head ec1c9526: 247 ok, 0 FAIL, ALL TESTS PASSED. Every capture in this pack comes from that same commit (take r9).

New in wk_gem_fling, on each of the three gate setups:
- The two-handed grip stays off while the fling has his arms: 0.07 at most on the greatsword (the first frame after the let-go, as the grip starts back), 0 on the others.
- The weapon hand holds still through the hold, over 8-9 frames: it turns 3.7-4.2 degrees (the limit is 5), and a blade's tip moves 4 cm (the limit is 10). This is the same on all three.
- On the greatsword, after the let-go his left hand takes the hilt again. The grip returns to 1.00. The left arm's biggest step in a frame is 1.6 cm, and its biggest change of step is 0.7 cm (the limit is 4 cm; a pop or snap would be tens).
- A blade's tip stays in front of his hip plane from the fling through the let-go into the idle: at least 0.76 m in front on the greatsword and 0.68 m on the sword.

Round 3's earlier checks in wk_gem_cast:
- EclipsePose sits right after the hero's PoseLayer.
- On the drawn body, the arms are flung out and down: 38 degrees under level, with the elbows bent 27 degrees.
- The hold lasts 0.17 s, and then the arms sink toward the idle.
- On the way into the idle, the hands go 0.0 cm past the idle's own carry (the limit is 2.5 cm).
- The weapon hand turns the short way from the fling's end to the idle's, 0 degrees off it at worst (the limit is 8).
- The drain is a soft thread, strongest at the enemy and gone 55% of the way to him.

Round 2 runs, on 72b0014d: 183 ok, 0 FAIL, 0 errors, ALL TESTS PASSED. At d8007ba2 the result was the same: 183 ok, 0 FAIL, ALL TESTS PASSED. Round 1 (f02aaa2d) gave 180 ok. The new checks are round 2's look checks: the floor is drawn by the Eclipse's own shader, with wisps in the dark; the Sickened and Burdened marks differ; each half's word shows once a cast; and no painted rune-circle sheets are used.
- **wk_gem_drop:** it drops only from the Whole Knight. The first win of a save drops it for sure. Later wins roll 8% (checked over many rolls). The flag survives a JSON save and reload. No other boss and no floor loot drops it.
- **wk_gem_cast:** a real 0.8 s windup. Eclipse_Cast plays. The twilight lands at the caster 0.4 s into the clip.
- **wk_gem_pit:** in the Pit, Sickness and Burden don't build while it lasts and drain. Dawn heals and hits harder. Dusk quickens him and feeds his mana. The light doesn't break the cast.
- **wk_gem_aura:** out of the Pit, the turning twilight Sickens enemies in its light (their blows on him softer, his on them harder) and Burdens, slows and drinks enemies in its dark.
- **wk_gem_end:** at the end the field fades and every mark comes off. It also ends if he falls. A co-op teammate's Eclipse is only drawn and changes nothing.

Earlier, wider runs on this branch: `wk_,boss_gems,sound` gave 303 ok and 1 FAIL. The failure was the sound duck timing (-1.8 dB against < -2.0), a flake: it passed in the next run at -4.5 dB. `story_,sound` gave 302 ok and 2 FAIL. Both (unwept: the door opens / the floor remembers it) are story-systems' own baseline and not this branch's.
