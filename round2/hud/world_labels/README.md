# HUD: world labels under every HUD panel

Branch `hud-world-labels` 4eed3064 (cut from next-build 73ed9a28).

- `world_labels_before_after.png`: before (next-build 73ed9a28) | after (hud-world-labels), with 2x crops of the boss bar and the minimap.
- `before.png`, `after.png`: the two stills at full size.

D3D12 Forward+, 1280x720, `--scenario=boss_bar --floor=2 --seed=52`, windowed on a hidden desktop.

Before: a mob's HP bar and its damage number draw over the boss bar ("857") and over the minimap ("1234").
After: both sit behind the panels. "1234" shows faintly because the minimap's backing is see-through, but it is behind the minimap. The top of "857" shows in the gap between the boss name and the bar, where no panel covers it.

Cause: `scripts/ui/hud.gd` `_build()` did `move_child(_root, 0)`, which put the HUD's own panels under the `WorldLabels` node from main.tscn in the same CanvasLayer. Fix: `WORLD_LABEL_SLOT` (0) holds the world labels, `_root` (minimap, boss bar, hotbar, quest and curse panels) goes just above it, and the dialog, pause and menus stay above both.

The stills use a take-only nudge that was never committed: two real mobs are moved so their own bars sit under the minimap and the boss bar, and a damage-number label (pop's look) is pinned on each.
