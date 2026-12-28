# Infinite stack on next-build ef955360 (-ef), for review (12-28)

Six commits, one on top of the other, with no merge commits. The base is next-build ef955360, and the tip is inf-guardpick-ef b864f765. Each commit's tests are in the same commit.

The diffs in this folder all leave out `*.import` and `*.uid` files (the stack commits none of them anyway):
- `full.diff` is `git diff ef955360 b864f765`.
- `N-<sha>.diff` is each commit against its parent.

The only in-between commit in the chain is 707ea4a3, the Olivier commit under inf-olivier-ef. There are no other unnamed commits.

## 1. What each commit does

| # | commit (branch) | what it does |
|---|---|---|
| 1 | e7892c05 | **Flagellant zeal timer holds the mob by weakref.**<br>This is next-build's own bug, from e35eae73 (Third Circle). When a mob was freed while driven, its timer lambda logged `Lambda capture at index 0 was freed`. The stack makes this frequent, because Infinite frees each segment behind the hero.<br>The commit stands alone, so it can be cherry-picked onto next-build by itself. It adds a check to third_circle_mobs. |
| 2 | 6299f619 (infinite-c34-ef) | **c34 (infinite-c34 5e61474f).**<br>Infinite plays the Third and Fourth Circle looks as their floors. A run from a Third or Fourth Circle save starts in 3-1 or 4-1's look.<br>The floors' skeletons wear their circle's Tripo skeleton in the floor's variant (`MobModels.wear_floor`, `wear_skeleton`, `skeleton_for`, `look_floor`). That covers Grave Call's risen, the rift skeleton and the Risen Ossuary's dead.<br>No old KayKit skeletons appear in summons or rifts. New groups: infinite_bodies and ossuary_bodies.<br>The conflicts with next-build are in section 2. The commit also fixes the ossuary_bodies race (section 4). |
| 3 | 707ea4a3 | **Olivier (inf-olivier ece86b18).**<br>Adds Olivier's lair at Behemoth-size numbers, with his drops laid in a ring clear of the way on.<br>Every lair boss gets a cursed rematch at the run's level: Threat-level crystals and gear, and no story count.<br>There is one kill rule for every kill in Infinite: no story progress (`kill_writes_story`).<br>New groups: infinite_olivier and infinite_rematches. The commit also fixes the cursed-drops filter in the test (section 4). |
| 4 | 70f9d226 (inf-olivier-ef) | **Rematch test only.** It now says where each of the cursed form's rewards went: on the floor, in the hero's bag, or MISSING. No game change. |
| 5 | 412d6c19 (inf-luvart-ef) | **Luvart (inf-luvart 407d6a6f).**<br>Adds Luvart's Infinite lair, with its portal in deeper gold and blue.<br>Co-op guests now see the same fight on all four bosses:<ul><li>each phase's look rides on the boss's row (Behemoth, Verrier, Olivier, Luvart);</li><li>boss words, voices and callouts reach the guest;</li><li>Luvart's nave (pews and chandeliers) and her incense clouds show on the guest's screen;</li><li>each guest has their own Possession (**a gameplay change for guests, section 5**).</li></ul>New groups: infinite_luvart, coop_inf_lair and coop_boss_phases. |
| 6 | b864f765 (inf-guardpick-ef) | **Story-only Guardians never come up as a segment's Guardian.**<br>`GameData.load_test_mob` now records what it adds in `GameData.test_mob_ids`. `InfiniteRun.guardian_pool()` leaves those ids out of the segment pick and the console's random `guardian`.<br>`guardian <id>` still takes any Guardian by name.<br>The ids filtered today are whole_knight, wk_warden, gideon and gideon_hoh. None of them is in mobs.json, so no normal Guardian can be filtered.<br>Luvart stays out of the random lair pick. New group: infinite_guardpick. |

Commits 3 and 5 also had small conflicts with each other and with c34, in the scenario lists, test group lists, LAIR_COLORS and net_probe's row keys. Both sides are kept in each case; the commit messages list them.

## 2. Conflict resolutions against next-build (commit 2, 6299f619)

Next-build had already put the skeleton mobs' skel_minion body on the same old KayKit skeletons that c34 replaced:
- 0964ca7a "Grave Call, rift skeletons and the Hall choir wear the new bodies"
- f957d9e1 "Boss rooms, the way down and map spawns (AMSA's 2026-12-25 playtest)"

The rule used: **where both do the same thing, next-build's way is kept, and c34's per-circle skeleton and floor variant are layered on top.** Next-build's work is newer and came from AMSA's 12-25 playtest. c34's work dates from 12-23.

### Kept from next-build (0964ca7a, f957d9e1)

- **Grave Call ally** (grave_ally.gd):
  - What it keeps from next-build:
    - the skel_minion body;
    - the grave-green tint with its glow, `tint(Color(0.7,0.95,0.85), Color(0.1,0.55,0.35), 0.7)`;
    - the rise from `SINK = 1.8` m under the floor over `RISE * 0.85`;
    - the run as `Running_C` at `GraveAlly.run_rate`;
    - the crumble down to `-SINK`.
  - What c34 adds on top:
    - the floor's variant (`wear_floor`, `look_floor`; in Infinite, the look of the segment it stands in);
    - the slash timing (`Enemy.HIT_FRAC`);
    - the KayKit body only for `--kaykit` before-stills (`MobModels.kaykit_only`).
- **Rift skeleton** (platform_mob.gd):
  - From next-build: it trots, `Running_A` at `GraveAlly.run_rate`.
  - From c34: its circle's skeleton in the floor's variant (`wear_skeleton(floor_index)`), and it stands in Idle at speed 0.
- **Risen Ossuary's dead** (room_event.gd `_build_ossuary`):
  - From next-build: they are laid out the way `DungeonBuilder.remains` lays one, with `lay_dead("Death_A")`, the dust tint (0.82, 0.78, 0.72) and the name "Remains".
  - From c34: the circle's skeleton (`skeleton_for`) in the floor's variant.
  - The Damned Minion lies bare-handed, as in next-build's remains. A later circle's skeleton keeps what it wears: the Skeleton Warrior's helm and pauldron, and the Second Circle collar. (A first try dropped that collar; it is fixed.)
- **The bones prop** (dungeon_builder.gd) is now **next-build's lying skeleton** (`DungeonBuilder.remains`), not c34's bone heap. This is the one place where c34's own look is gone, not layered:
  - c34 (2cb5e8a9) used AMSA's bone_heap set piece, because the KayKit skeleton stood in its rest pose.
  - Next-build's f957d9e1 solved the same problem with the skel_minion body lying as it fell, after AMSA's 12-25 playtest.
  - The coordinator approved this. **Flagged for the owner**: if the bone heap is wanted back, it is one branch in `_add_prop`.
  - The floor's random stream is unchanged: the old pose roll is still drawn.

### Dropped from c34, and why

- **`MobModels.climb_out` on the Grave Call ally.** c34 had the ally climb up out of the floor, braced in Idle_Combat, from 90% of its height below. Next-build's own rise does the same job: standing, from `SINK` under the floor, in grave dust. Two rises can't both play, so next-build's is kept.
  `climb_out` itself stays in mob_models.gd. The Risen Ossuary's raised mobs still use it (room_event.gd `_raise`).
- **`MobModels.pace` on the Grave Call ally and the rift skeleton.** c34 picked the body's walk or run clip and its rate from its ground speed (run rate clamped 0.6 to 2.0). Next-build's `GraveAlly.run_rate` does the same job for these two bodies (run only, clamped 0.6 to 1.5), so next-build's is kept.
  `pace()` is still in mob_models.gd but has no callers on this stack. It can be removed later.
- **The slow walk on the rift skeleton.** With `pace`, a rift skeleton on a slow platform played `Walking_A` at its walk pace. Now it always trots at `run_rate`, floored at x0.6, and stands in Idle at speed 0.05 or less.
  This matches next-build's 0964ca7a. The cost: on the slowest platforms, its feet may slide a little, because x0.6 of its run is still faster than the platform. It was judged not worth a second gait against next-build's choice. It is not checked in a still on this stack.
- **c34's no-glow tint on the Grave Call ally** ("no glow: bodies never glow"). Next-build's glowing grave-green tint is kept, as part of its body. This is flagged for the owner in case the no-glow note was AMSA's rule.

## 3. Runs

Every run was headless, one at a time through glock, at BelowNormal under c4guard, with APPDATA, XDG and TMP under E:/doh_work/inf_nb.

A run counts as green only if `grep -c "SCRIPT ERROR"` = 0. The columns:
- **SE**: the SCRIPT ERROR count.
- **LC**: the "Lambda capture" line count.
- **err**: other ERROR lines.

| tree | group | ok / fail | SE | LC | err | notes |
|---|---|---|---|---|---|---|
| 4e17a5df (the -ef tip before the held=true fix and the two test fixes) | import | ok | 0 | | | |
| 4e17a5df | parse | 2 / 0 | 0 | 0 | 0 | |
| 4e17a5df | third_circle_mobs | 59 / 0 | 0 | 0 | 8 | 8x `Parameter "material" is null`: next-build's, also on plain ef955360 |
| 4e17a5df | ossuary_bodies | 2 / 1 | 0 | 0 | 0 | the test race, plus the lost Second Circle collar; both fixed in 6299f619 |
| 4e17a5df | infinite_olivier | 35 / 1 | 0 | 0 | 0 | the cursed-drops test filter, fixed in 707ea4a3 |
| 4e17a5df | infinite_rematches | 56 / 0 | 0 | 0 | 0 | behemoth's 3 rewards all found: helmet (floor), crossbow (floor), axe (bag) |
| 4e17a5df | infinite_segments | 35 / 0 | 0 | 0 | 0 | |
| 4e17a5df | infinite_threat, _events, _flow, _start | 94 / 0 | 0 | 0 | 2 | 2x pad.gd `_open_screen` "Cannot convert argument 1": next-build's, pad.gd untouched |
| 4e17a5df | infinite_luvart | 57 / 0 | 0 | 0 | 0 | |
| 4e17a5df | infinite_bodies | 15 / 0 | 0 | 0 | 0 | |
| 412d6c19 | parse | 2 / 0 | 0 | 0 | 0 | |
| 412d6c19 | ossuary_bodies x3 | 3 / 0 each | 0 | 0 | 0 | a 4th run is INVALID, not counted: my script switched its tree for 20 s mid-run; one extra run was made in its place |
| 412d6c19 | infinite_olivier x3 | 36 / 0 each | 0 | 0 | 0 | |
| b864f765 | parse | 2 / 0 | 0 | 0 | 0 | |
| b864f765 | infinite_guardpick | 7 / 0 | 0 | 0 | 0 | 510 picks, none story-only; 20 of 20 pool Guardians seen |
| b864f765 | infinite_segments | 35 / 0 | 0 | 0 | 0 | |
| b864f765 | infinite_rematches | 56 / 0 | 0 | 0 | 0 | |
| plain ef955360 (next-build, no stack) | third_circle_mobs | 57 / 1 | 0 | **2** | 10 | 2x Lambda capture: the Flagellant bug that commit 1 fixes; 8x material-null (the same as on the stack); the FAIL is a Larder Rat flake ("eats the loot you left lying", the rat in chase 6.3 m off), in a group the stack doesn't change |

How the earlier FAILs were explained: on 4e17a5df, temporary DIAG prints (never committed, reverted) showed that the two FAILs were test bugs:
- **ossuary_bodies:** the event raises its dead in `_process`. The test waited 3 physics ticks, which can all pass inside one rendered frame on a heavy floor (4-2). It now waits until the event's state moves, then one frame.
- **infinite_olivier:** the lair kill's own draught and ingot lay within the 3.2 m filter. Now only pickups that appeared after the cursed kill count.

## 4. The two test fixes in detail

- ossuary_bodies, in commit 6299f619, after `ev._chest.interact(p)`: `await _until(func(): return ev.state != "waiting", 3.0)`, then `await _frames(1)`.
- infinite_olivier, in commit 707ea4a3: `had_picks` holds the pickups there before the cursed form's last hit, and the drops filter skips them.

## 5. Gameplay change: Possession for co-op guests (commit 5, from inf-luvart a0fea5f3 / 8d975ce3)

**What Possession is.** In Luvart's phase 2, her aura fills each hero's Possession meter. Standing near a standing reliquary anchor fills it twice as fast. A confession booth drains it, and the font holds it still.

At 100% the hero is **Hijacked** for 3 s:
- controls turned around (`Player.move_dir`);
- Luvart's mask on the hero's face;
- three dash taps in time cut it to 1.5 s;
- while Hijacked in co-op, the hero's blows also catch teammates (`Coop.hijacked`).

**Before (next-build ef955360), for a co-op guest:**
- The host did fill every hero's meter, guests' too, and "hijacked" the guest's copy on the host's PC.
- The guest's own PC never heard of it. Their HUD read their local copy of Luvart, whose meter nothing filled, so it always showed **0% and they were never Hijacked**.
- In practice, guests were immune to Luvart's phase 2 mechanic. Only the host (and solo players) faced it.

**After (412d6c19), for a co-op guest:**
- The host sends each hero's meter and Hijacked state on Luvart's row, as `peer:%:hijacked`.
- Each PC's HUD shows its own hero's meter.
- When the host hijacks a guest, that guest is **Hijacked on their own PC for real**: controls turned around for 3 s, dash taps shake it off, and their blows can catch teammates for that time. The other players see the mask on that guest's hero.

**Who is affected:**
- Only **co-op guests**, in any Luvart fight: the story fight and her Infinite lair.
- The host's and solo play are unchanged. The meter's numbers are unchanged: no data was changed, and the fill code on the host is the same as on next-build.

**Why:** a guest should face the same fight as the host. Before, the mechanic was simply missing for guests, which looked like a sync bug. The guest's screen showed a phase whose central threat never touched them.

**Things the owner may want to weigh:**
- Co-op Luvart is now harder for guests than it was, while being the same as for the host.
- A Hijacked guest's blows can now hurt teammates. This matches what the host already faced.
- The guest's dash taps shorten the Hijack on the guest's own PC. The host's copy of that guest keeps the full 3 s buff, because the taps are not sent back. The guest's controls and blows follow the guest's own copy. On the host, `Coop.hijacked` ignores puppets, so the longer host-side buff should only affect the look. That was read in the code, not tested.

The check is coop_boss_phases: Bob's own Possession and Hijacked, on a guest. It is in 412d6c19's test files, but **it was not run on this stack**: co-op groups need an exclusive hold, which daytime rules don't allow.

## 6. What is not done

- The co-op groups (coop_boss_phases, coop_inf_lair, coop_infinite_counting) were not run on -ef, because no exclusive holds were allowed.
- Two items are left for the owner: the bone heap versus the lying skeleton for the bones prop, and the Grave Call glow (section 2).
- `MobModels.pace` is now unused.
