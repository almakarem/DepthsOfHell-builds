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
