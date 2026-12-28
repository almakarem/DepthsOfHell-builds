# wk-pit-fwdplus: merge notes (round 2)

Branches:
- `wk-pit-fwdplus` (story-systems based): see README for the tip
- `wk-pit-fwdplus-nb` (what merges) = next-build c6e0c0fc + dx12-c4light afadedea + wk-pit-fwdplus + the fx_gain commit 1a2c88d2
- The morning merge takes the Pit alone; -nb has no warden_* file. warden-nb (which calls `WkFight.env_pit(true)`) sits on -nb and comes in a later round.

Order:
1. **dx12-c4light first.** ENV_PIT's `cine_haze` / `cine_falloff` keys only act through Main._apply_env's handling from dx12-c4light. Without it they are inert: no error, but the Pit's D3D12 Cinematic floor goes back to crushed black, with only the floor fill.
2. Then -nb. It was merged cleanly onto c6e0c0fc + afadedea; only tests/run_tests.gd needed a hand merge (wk_pit_d3d_lint was added after wk_pit_judgement).
3. **The fx_gain commit (1a2c88d2)** needs next-build's global shader params `fx_gain` / `fx_gain_add`. That's why it lives on -nb only, not on the story-systems branch.

Re-check later:
- **The Pit's Forward+ light**: ENV_PIT cine_haze 0.3 / cine_falloff 0.4 (the Warden's all-dark Pit: `env_pit(true)`, falloff 0.8), plus ground.json pit.fp_fill hell 0.25 on Cinematic only (none on Standard/OpenGL; lone 0 with no Twilight up). Re-check it when the shared Cinematic ambient fix lands; the two may stack and over-light the Pit. Check at the same moments on GL and D3D12, with `--scenario=wk_pit --still --seed=52` and the Warden stand still.
- WkFight.env_pit() takes the sweep override `--pit-env=haze,falloff[,lift]`; PitLook takes `--pit-fill=hell,holy[,range]`. Both are take/test flags only.
- warden_fight.gd on warden-nb calls `WkFight.env_pit(true)`, so warden-nb merges after -nb.

Lint `wk_pit_d3d_lint` (tests/wk_pit_tests.gd) covers:
- raw vec colour uniforms;
- Vector3 sent into a colour uniform;
- an added or premultiplied card that isn't fog-flagged;
- vertex_color_use_as_albedo without vertex_color_is_srgb;
- sampler2D without source_color, apart from the listed data maps.

Known, not ours:
- **D3D12 Standard floors sit above OpenGL with no fill and no keys.** The Warden stand is x1.6 to x1.8 of GL, and the hero nearly matches the floor (Weber -0.02). The WK seed-52 mid-floor is V 54 against GL 37. That's next-build's Standard base light, so the shared ambient fix should cover it. This branch adds nothing on Standard.

The Pit's Moon (the Warden's all-dark Pit, Cinematic only):
- `WkFight.env_pit(true)` dims main.tscn's violet Moon (0.55, 0.45, 0.85) to 0.05 and swaps in a warm ambient. It steps aside when ENV carries "cine_moon".
- Open: Cinematic purple cast round the fighters in the Warden's Pit (moon 0.05: hue 344 against OpenGL's 13), left for the shared ambient/Moon fix.
- Parked: branch wk-pit-warm-moon (d2486121) turns the Moon warm (0.8, 0.6, 0.45) at 0.08 in the all-dark Pit. It ships only with a headless test proving the shared Moon's colour and energy come back on every way out of the Pit: win, death and Rise, quit to menu, load a save, a co-op host leaving, and the scene freed mid-fight.
- Never 0. warden_fight's moon-0 still lost the purple but crushed the hero to a flat black shape, because the Moon is the fighters' top light.
- **Once dx12-court 37e042d6 (with its fix fd177edd) is in next-build**, replace our env_pit Moon code with ENV_PIT `{"cine_moon": 0.05, "moon_haze": 0.05}`. Until fd177edd merges, cine_moon 0 divides by zero.
- If the purple haze still washes the Duskbinder after that, test moon_haze on its own.
- Circles 1-2 stay violet; only the Pit changes.
- Evidence for the parked warm Moon: warden_fight's pdg_w on 63d92746.
  - Hue round the fighters 13.5°, against GL's 13.0°.
  - The hero reads as a dark cutout with form and red trim (Weber -0.15).
  - Floor median 23.1 against GL's 19.5.
  - Crops are in E:/DoH_work/warden_fight/shots/pdg_crops/hero_side_pdg_m_pdg_w.png.

The warm Moon's exits that reload main.tscn (traced on -nb 4c59a226)
- Branch wk-pit-warm-moon-nb (4b876ec7). The wk_pit_moon test checks a fresh main.tscn for these.
- The Moon is part of main.tscn, not an autoload: main.gd:215 `@onready var moon = $View/Viewport/World/Moon`.
- PitLook's saved colour lives on the PitLook instance, not in a static.
- `reload_scene` is main.gd:205, `get_tree().reload_current_scene()`.

Each exit and where it reloads:
- **Quit to menu:** main.gd:3865 `_confirm_main_menu`, then main.gd:3893 `go_to_main_menu`, which calls `reload_scene` at main.gd:3899.
- **Load a save:** main.gd:860 `load_from_menu` calls `reload_scene` at main.gd:869. The save then resumes in the new scene.
- **A co-op host leaving:**
  1. The client gets net.gd:887 `_say_over("host_left")`, sent from net.gd:703/715.
  2. That goes to net.gd:752 `_end`, which emits `ended` at net.gd:759.
  3. coop_world.gd:94 connects that signal to coop_world.gd:407 `_on_ended`, which calls `main.reload_scene` at coop_world.gd:411.
  4. A lost connection takes the same route: net.gd:838 `_on_server_disconnected` goes to `_end`.
  5. The host's own leaving is its quit to menu, above.
- **Every other way out stays in the same scene:** the win and next floor, death and Rise, the Pit freed, Graphics: Standard, and the Twilight returning. PitLook's `_tend_moon` / `_moon_back` and `_exit_tree` restore the Moon on each of these, and each one has its own check in wk_pit_moon.

Follow-up, not fixed here: the holy half's mortar and crack lines are gold on Forward+, dark brown on GL
- This predates this branch: the plain next-build still rcb_shaft_d3d_cin shows it too.
- One-number try: pit_ground's `fp_gleam` is 0.25 on Forward+ (the inlay gleam emission). It had no visible effect on the gold lines and is kept as harmless. It was tested in nbt5 (363/0). GL is unchanged.
- It does NOT turn the lines brown. On the shaft still the light half's brightest 2% stays gold (255,214,84).
- So the gold comes from the floor's albedo or lighting path on Forward+, not from the gleam. It needs its own look at pit_ground's line colour on the RD path.

Follow-ups after the merge (none of them blocking)
- The hellfire red ring is dimmer and less orange than on GL: 114,62,34 vs 144,63,41.
- The seam core is flat grey (~183) on D3D12 Cinematic; GL's is white-hot with a gold halo. The before-still has this too.
- The holy half is slightly yellow/olive; GL's is orange-gold.
- The lava cracks are brighter than on GL. The before-still has this too.
- There's faint lilac stone left of the hero on Standard.
- diff_burst_gl has no run-to-run control.
- The holy side's mortar lines are gold, where GL's are dark brown. This predates the branch (see above).
- fp_gleam: no visible effect, kept as harmless.
- How PitLook finds the Moon (c96007ae) on a co-op guest: it walks up from PitLook to the Main it was built in.
  - PitLook is built only by DungeonBuilder.build for a "wk" layout (dungeon_builder.gd:286-290), as a child of that builder.
  - Main's builder is `$View/Viewport/World/Level` (main.gd:273), which builds every floor (main.gd:964).
  - A guest plays in the same main.tscn: the co-op run starts in main.gd:697-717, and `CoopWorld.attach(self)` is at main.gd:717. So the walk-up reaches Main there too.
  - The infinite mode's segment builders (segment_chain.gd:185) never build a "wk" layout.

The warm Moon for warden-nb (branch wk-pit-warm-moon-nb, on top of -nb acdba8fa; NOT for -nb)
- Commits:
  - d2486121, cherry-picked: PitLook._tend_moon turns the Moon warm in the all-dark Pit on Cinematic.
  - c96007ae: the Moon is found through the Main the Pit was built in, not current_scene.
  - The wk_pit_moon test and its hardening.
- Test wk_pit_moon (tests/wk_pit_tests.gd): headless, with Lighting.force_rd as the test hook.
  - Every restore check first proves the Moon went warm in that same step.
  - The checks: Graphics: Standard, a Twilight back, death and Rise, the Pit freed mid-fight, won and on to the next floor (colour and that floor's energy), and a reloaded scene.
  - Quit to menu, a loaded save and a co-op host leaving all reload main.tscn; the paths are cited above.
- Bug the test caught (wmt):
  - The lookup went through current_scene, which under the tests is the runner. So the Moon never turned warm there.
  - In the game current_scene is main, so the pdg_w stills were right. The lookup was still fragile; c96007ae fixes it.
- How fast the colour turns warm (wmt3), counted in physics ticks: [6, 1, 0, 1, 8].
  - The 6 and 8 are right after a fresh enter. That frame rebuilds the arena, and the physics then catches up several ticks before the next drawn frame.
  - The Moon is found on the first lookup, with no latch problem.
  - The energy is set at once in _apply_env. The colour is set on PitLook's next _process.
  - The strict check now counts drawn frames and allows at most 2 (wmt4).
- wmt4 (3a286895), wk_ groups: ALL TESTS PASSED, 272 ok.
  - wk_pit_moon passes all its checks. Each restore check first proved the Moon went warm in that same step.
  - Drawn frames to warm after each dark step: [2, 2, 0, 2, 2]. Physics ticks: 6, 0, 0, 0, 8.
  - The warm colour is up within 2 drawn frames of the Pit going dark.
