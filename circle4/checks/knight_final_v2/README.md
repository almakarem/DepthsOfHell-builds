# Gilt Knight: final v2 (knight_final_v2)

This pack answers the FIX on knight_final. It is on branch `tripo-rigs-knight` at d8f3dbe1 (clips k24).

The take matches v1: his own floor 4-5 (index 22, seed 52), 60 fps with audio, zoom 8, hero hidden, `--no_loot`, the game's own lighting, and a `regroup` cut before every move. The mp4 starts at capture frame 20; the first 19 frames are the start room loading.

## Files
- `knight_showcase_v2.mp4`: 36.25 s, h264 + aac, 29.5 MB, 1280x720 at 60 fps. The order is the same as v1.
- `before_after_1_death_shield.jpg`, `before_after_2a_charge.jpg`, `before_after_2b_bash_end.jpg`, `before_after_3_walk_carry.jpg`, `before_after_4_hit_cut.jpg`: final v1 (top row) against v2 (bottom row). Frames are picked by the game's FIGHTLOG segment for each clip, and each frame is labelled with its mp4 time.
- `knight_showcase_contact.jpg` and `strip_<clip>.jpg`: built the same way as in v1, from the v2 take.

## What changed
1. **Death: the dropped shield lands face up.** The crown, coins and rim show, and it lies beside him, not on or through him. Before, the death code picked which way up the board fell from the side its points lay on. Now it uses the board's painted-face normal. The dropped-props gate still passes: 0 frames under the floor, nothing through him, and the shield rests at 0.004 m.
2. **Charge (melt_down's dash) has its own pose.**
   - He drops into a lunge: hips pitched 14°, torso about 26° forward, chin down behind the board, the shield shoulder leading with the board out front, and the mace trailing low behind his right hip.
   - The game moves him at 17.5 m/s for about 0.35 s (FIGHTLOG), so any planted foot would slide metres. The charge is therefore a bounding lunge with both feet off the floor: ankles 3 to 13 cm above their planted height, with a small stride cycle.
   - The gates show nothing crossing him, and his head is 0.09 m from the mace.
3. **Bash: the end hold is gone.** The board drives out, rebounds about 30 cm, then he shoves it out again about 46 cm with his weight behind it and settles back to guard. Measured at the shield slot: -0.45 → -0.71 → -0.41 → -0.87 m forward.
4. **Mace carry on walk and run.** The mace now hangs at his right side. The haft runs forward and down along his flank, and the head sits low, outside his leg.
   - Gates: the mace head stays more than 0.3 m clear of his body and at least 0.40 m outboard of his side.
   - Nothing crosses his skirt or torso in walk or run (prop gate: none).
5. **Hit.** It now starts from the carry pose, so the game's 0.08 s cut from walk into hit no longer throws the hand. The largest hand step in the hit is 0.047 m a frame, down from 0.124 (k21) and 0.096 (v1 probe). In the take, the mace stays in place across the cut.
6. **Combo.** Blow 2 is now a backhand return from his left. Blows 1 and 3 are unchanged.
7. **Roar.** The spread-arm hold breathes, with two chest heaves (chest, head and arms lift and settle) and a small alternating tremble.

No game code changed: `scripts/main.gd` and `scripts/world/mob_models.gd` are untouched (merge-compatible). `data/mob_models.json` is unchanged.

## Gates (k24, every 60 fps frame)
- Floor: 0 frames under the floor.
- Joint caps: 0 frames past a cap, except the leaf, where elbow_low.r is over for 1 frame (same as v1).
- Mace head to his own head: at least 0.09 m in every clip (charge f33).
- Prop through body:
  - none in walk, run, charge, hit, death, idle, block or leaf;
  - the shield rim grazes the skirt in bash (69 faces), combo (104) and roar (106). v1 had 62, 55 and 90; these are the known rim brushes.
- Pops (hand.r per frame): hit 0.047, walk 0.010, run 0.051, combo 0.132, leaf 0.157.
- Key-pose similarity: none flagged over 0.9.
- Godot: import 0 script errors; 12 groups 811 ok, ALL TESTS PASSED.
