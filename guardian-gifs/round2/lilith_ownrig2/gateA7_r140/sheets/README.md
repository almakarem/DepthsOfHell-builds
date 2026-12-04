Item 1: full gate A sheet set, r140
===================================
There are 27 sheets:
- 00-21: every bone
- 90 and 91: wrists
- 95: sleevepage
- 96: shoulderpage
- 99: zz_combined

Each sheet:
- 700 px tiles, back faces culled.
- Rows: front, back, side, game.
- One column per pose, starting from rest.
- Header line 2 is read from the glb: `build: r144.glb | switches: {...}`, which is rig_a's `gate_switches`. r144.glb is byte-identical to the committed lilith_tripo.glb (the r140 rig).
- Saved as JPG, quality 90, converted from the PNGs that gate_a.py rendered (`a6/g_r144`, rendered at 06:58 from that glb). The `_mask` sheets are left out.

Stretch notes from the sheets' own figures:
- upperarm.r (10) up 140: max edge ×29.5, 141 edges over ×2.2.
  - This is the worst figure on the set. The "×20" in the request is lower than what the r140 sheet prints; ×29.5 is the current value. Item 2 shows it.
  - The worst edge is at rest point (-0.204, 0.089, 1.683). That is behind and under the right armpit, on the chest/pit.r/upperarm.r seam.
- The same right-side edge is the maximum in every upperarm.r column:
  - fwd 60: ×13.4
  - fwd 90: ×18.9
  - out 90: ×15.3
  - fwd 110 and up 110 bent: ×23.5
  - out 110: ×20.4
  - back 30: ×8.2
  - across 30: ×16.4
  - twists: ×8 to ×10
