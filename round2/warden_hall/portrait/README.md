# Warden of the Pit: Hall talk portrait (two versions to pick from)

The Warden's dialog portrait (assets/ui/portraits/warden_{mouth0,mouth1,mouth2,blink}.png, 512x512, shown 288x288 in the talk box) still shows his OLD silver armour. Two replacements, neither one in the game yet. The coordinator picks one; only that one gets committed.

- `warden_portrait_AB_sheet.png`: OLD | A | B | Morgrim | Kara (mouth0), with A and B's four talk frames as face close-ups underneath.
- **A: render + paint-over** (`frames_A/`). A Blender bust of his current model (warden_pit_tripo.glb on its Idle pose, darkened to blackened iron, warm key light and warm rims, ink lines from Freestyle). Then a paint pass: edge-preserving smoothing, some colour banding, ink edges, the house backdrop (purple-grey with a light shaft and dust specks) and canvas grain. His real helm, his crossed chains and the key on the red tabard.
- **B: the old painting recoloured and reshaped** (`frames_B/`). AMSA's painting with the silver changed to blackened dark iron (red kept), and the visor's breath slots painted out, because his real helm has none. The horns, crop and brushwork of the painted set are kept.
- Talk frames (both versions): the dialog cycles mouth0/1/2 while he speaks and shows blink when he blinks. His helm has no mouth, so his eyes glow through the slit: dim on mouth0, brighter on mouth1 and mouth2, dark on blink. Pixel-aligned, so nothing jumps between frames.

Made with Blender 5.3 and Python (PIL/OpenCV). No image AI was used.

## Picked: B (in the game on warden-hall-fixes 232e9302)

- `hall_talk_B_d3d12_line0.png`, `hall_talk_B_d3d12_line1.png`: the Summoning Hall talk after the win with the new portrait. D3D12 Forward+, graphics cinematic, 1280x720, windowed on a hidden desktop. Scenario: `--scenario=warden_fight --phase=4 --bar=2 --zoom=8 --seq=event.win_hall:6.0`, the same win_hall step fin_b2 used.
