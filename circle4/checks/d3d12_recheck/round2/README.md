# Circle 4 D3D12 recheck, round 2 (partial: rendering paused for AMSA)

- Code: origin/next-build a8bb5238. It contains warn-fwdplus f64aeb63 and the dx12 fixes (fx-fog, fx-colour, dx12-colours, dx12-olivier, dx12-world, haze, rain, loot beam).
- Worktree: E:/DoH_Projects/DoH_d3d12r2, clean import (rc 0, 0 script errors).
- Each take was rendered three ways, at full 1920x1080 (override.cfg, MJPEG q0.95, 60 fps):
  - **gl**: OpenGL (the project default, gl_compatibility);
  - **dx**: D3D12 default: `--rendering-method forward_plus --rendering-driver d3d12`, Settings defaults (Lighting High, Graphics Cinematic);
  - **dxstd**: D3D12 Graphics Standard: the same, plus `--set=graphics:standard`.
- Every dx and dxstd log reads "D3D12 12_0 - Forward+ - Using Device #0: AMD ... RX 9070 XT". Every gl log reads "OpenGL API 3.3.0".
- Fight frames are matched through each run's own FIGHTLOG_MOVE clock. The OpenGL peak of each move is picked, and dx and dxstd are taken at the same time after that move starts.
- Files:
  - `<item>/<item>_<tag>_tri.jpg`: an overview, 640 px per panel, ordered gl | dx | dxstd.
  - `<item>_<tag>_{gl,dx,dxstd}.jpg`: the full-size frames.
  - `*_crop*.png`: 1:1 crops.
  - Judge against D3D12 default.

## What ran

| step | items | state |
|---|---|---|
| stills | wayon (4-6 way-on: gold piles, chests, altar, portal), floor20/21/22 (combat start) | done |
| gA | Tallyman fight, Gilt Knight fight | done |
| gB, close, gC, mobsA/B, gO | Usury, Calf, Calf and Knight body close-ups, Twins, 8 mobs, Olivier + F11 probe | **not run**: the queue moved them to one hold, which was stopped when AMSA came back to the PC (PAUSED-AMSA). They will come as before/after pairs on c4-dx12 once rendering is cleared. |

## Verdicts (judged against D3D12 default)

| item | verdict | images |
|---|---|---|
| Gold piles (F1) | **still wrong**: flat yellow blobs on dx; even brighter on dxstd | wayon/wayon_still_tri.jpg, wayon/wayon_crop_gold_altar.png |
| Red-wood chests (F2) | **still wrong**: pale pink, not oxblood | wayon/wayon_still_tri.jpg |
| Altar, portal | fixed / OK | wayon/wayon_crop_gold_altar.png |
| Tallyman ink_line | **fixed**: a dark band with gold rules and runes, as on gl | tally/tally_crop_ink_line_f0813.png, tally/tally_ink_line_tri.jpg |
| Tallyman tally_sweep arc | **still wrong**: an opaque pale-pink crescent hides the floor on dx and dxstd (faint and see-through on gl) | tally/tally_crop_sweep_telegraph.png |
| Tallyman bead_shot, audit_stamp, settle_up | changed: darker room on dx, effects readable | tally/*_tri.jpg |
| Knight gold_leaf | changed, acceptable: the haze is a little stronger and browner than on gl | knight/knight_crop_gold_leaf.png |
| Knight melt_down pools | **fixed**: ember-edged pools much like gl; the fire light reads fine | knight/knight_crop_melt_pools.png, knight/knight_melt_down_tri.jpg |
| Knight melt_down line telegraph (4-5 still) | mostly fixed: a faint fill with an ember edge | floor22/floor22_still_tri.jpg |
| Gilt Knight on 4-5 | **still wrong (body)**: the whole room is far darker on dx (floor haze and ambient, another thread's), and the Knight's gold reads dull bronze against it | floor22/floor22_crop_knight_room.png, knight/knight_gold_leaf_tri.jpg |
| F4: hero slam ground disc | **still wrong** (check only; the effects thread owns it): dark, cracked green-black on gl, a pale white frosted disc on dx and dxstd | floor20/floor20_crop_hero_slam.png, floor21/floor21_crop_hero_slam.png |

## Fix plan, with the fixes applied on branch c4-dx12 (from dx12-vcol 6ec6ed91)

Columns: next-build (a8bb5238) | dx12-vcol (6ec6ed91) | route, file:line.

- **Gold piles and red chests.** next-build: still wrong. dx12-vcol: not touched; it would need a take, which is paused.
  - Ours. Route: emission per renderer and the albedo lift per renderer.
  - scripts/world/fourth_look.gd gild() (the GILD table at :44-55; RD_LIFT :56, _fp_exposure :60, the apply :87-96).
  - On Forward+, a piece keeps RD_LIFT = 0.35 of the lift, and the emission floor is divided by the forward_plus exposure (data/render.json is read, not changed).
  - OpenGL is untouched.
- **Gilt Knight and Golden Calf body.** next-build: dull bronze. dx12-vcol: not touched.
  - Ours. Route: per-renderer body values.
  - scripts/world/mob_models.gd _tune_body (:419-425) takes a body "forward_plus" key-override on Forward+ only.
  - data/mob_models.json gilt_knight tripo body (:1783) and gilded_calf tripo body (:2026) set albedo [1.7, 1.66, 1.04], metallic 0.35, roughness 0.45, specular 0.6 (corrected: these are the values in 826f65f2, e78c4c36 and 8c5960db; the knight_close, calf_close and calf boards were filmed on exactly these handed-over body values). Both Tripo materials have metallicFactor 0, so a little metal gives the gold a lamp sheen.
  - To be judged on dx (gold, not a cutout) and dxstd (no blow-out).
- **Olivier's red column (F11).** Not re-rendered yet.
  - Lead: the cursed altar's OmniLight (scripts/world/cursed_altar.gd:109-118: RED, energy 2.2, range 6.5, y 1.9) lights the cinematic volumetric fog into a red column. The altar rises about 1.6 s after the death (main.gd:1390-1414, _raise_altar :1466), which matches the about 3.8 s fade-in in round 1.
  - Route: fog interaction. Set light_volumetric_fog_energy = 0 on that light (applied). OpenGL has no volumetric fog, so nothing changes there.
  - To be confirmed with the probe (r2/harness/probe_ray.gd) and a before/after crop.
- **Tallyman tally_sweep crescent.** next-build: still wrong.
  - Drawn by Effects.slash_arc (scripts/combat/effects.gd:132), from Enemy's cone strike (scripts/enemies/enemy.gd:1139).
  - dx12-vcol already sets vertex_color_is_srgb on it (effects.gd:168-170, "every swing drew a pale fan"). That is a dx12-vcol line, so it is not ours to edit.
  - Expected: fixed by dx12-vcol. To be checked in the paused take. If it is still pale, the next step is the albedo gain at effects.gd:171 (also dx12-vcol's): "other thread's line".
- **Fire-zone light** (scripts/combat/damage_zone.gd:72 → Effects.transient_light, effects.gd:570). Not needed: the melt pools read fine on dx. Left alone because it is shared code.
- **Telegraphs, Remains marks, particles, loot beam.** Covered by warn-fwdplus and the effects fixes (telegraph.gdshader fx_gain; remains.gd sRGB + fx_gain; particle sRGB; loot_beam/loot_ring).
- **gold_leaf haze.** Its scorch goes through Remains.scorch (scripts/world/remains.gd, the effects thread's file). Other thread's file; acceptable as it is.
- **F4.** Other thread's (Remains.scorch, remains.gd). Check only.

## Logs

- SCRIPT ERROR / Parse Error: 0 in every round-2 log (18 take logs plus the import).
- The only ERROR lines are "N resources still in use at exit" when a movie run quits (gA takes, all renderers).
- godot.reaped.log: there is one entry for d3d12_recheck, at 21:29:15. The keeper killed the first one-hold attempt (vcall_multi) during its import, because the import's log was on a native file descriptor, so the keeper saw no output (silent 622 s). That hold had produced no takes. Fixed with a heartbeat feeder (hbwatch.sh) for later holds.

## Hand-over (826f65f2)
c4-dx12 at **826f65f2** (pushed). Diff from next-build c6e0c0fc, without .import/.uid: `c4-dx12_c6e0c0fc..826f65f2.diff`.

**What it changes:**
- **Gild per renderer** (scripts/world/fourth_look.gd). On Forward+, the gold piles and red-wood chests keep only part of the OpenGL lift (RD_LIFT), and the emission floor is divided by the Forward+ exposure. OpenGL is unchanged.
- **Knight and Calf bodies on Forward+.** The gilt_knight and gilded_calf tripo bodies get a `forward_plus` override in data/mob_models.json (albedo, metallic 0.35, roughness 0.45, specular 0.6, no emission), applied by mob_models.gd `_tune_body` when `Lighting.rd()`.
- **Cursed altar light** (scripts/world/cursed_altar.gd): light_volumetric_fog_energy is 0, so there's no haze column from the altar light.

**Boards that prove it:**
- wayon v1: builds c7e587a (round2/boards/wayon).
- knight_close / calf_close: builds 731e0a5. The body materials there are byte-identical to 826f65f2. The room is brighter than 826f65f2 alone would give, because the trial also carried dx12-c4light (afadedea), which is not in 826f65f2.

**F11 is open, and not ours.** The columns are pickup.gd:386 loot beams (loot_beam.gdshader, blend_add, fx_gain_add): saturated on D3D12 default, faint on GL. 826f65f2's altar fog change doesn't affect them. The drops/effects thread owns them. The pass target: D3D12 beams as faint as GL. Board: round2/boards/olivier/F11_column_crop_ba.png (433f1c7).

**Gold retune, for a later round:**
- v2 (80368eba) overcorrected: near-black purple piles (d38e512).
- v3 (a49aff1c): the chests pass (oxblood with grain), but the gold reads as copper (069f7bd).
- a49aff1c is local only, not pushed. Next step: a small Forward+ emission floor (~0.02).

**Tests:**
- 826f65f2 full non-co-op run: ok 876 / fail 9 under load, 0 SCRIPT ERROR.
- 8 of the 9 pass when their groups run alone (123/1). The one left is guardian_tuning "Lilith starts 9 casts (8 before)". The base check of that group on plain c6e0c0fc is pending.
- The a49aff1c rerun (fourth_circle non-co-op, olivier*, mob_models): 797/1. The one fail is a vfx_olivier Judgement-weight timing flake; that group alone passes 41/0.

**Merge:** the trial merge of 826f65f2 onto morning-round is clean on 562a24be (tree 7047ed97) and on 49363716 (checked by the coordinator).

## Later round (gold retune, a49aff1c): notes
1. scripts/world/cursed_altar.gd: fix the comment by `light_volumetric_fog_energy = 0.0`. It blames the altar light for F11's red column, which was the loot beams.
2. fourth_look.gild: check that Lighting.config() is loaded before the first gild on Forward+. If it isn't, fp = 1 and the OpenGL look is cached in `_gilt` for the whole session. Consider gating on `Lighting.rd()` instead of `_fp_exposure() > 1`.
3. The Calf/Knight body on D3D12 reads as brass or bronze, with a violet sheen on the flanks: the metal reflects the purple ambient. Warm it: specular or metallic a little lower, albedo a touch more yellow. Judge it at the game camera against GL.
