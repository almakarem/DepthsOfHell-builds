# Malakar round 7h

1. Chop head spike: struck_over's head nod 10 -> 3 degrees. Head per frame after contact (frames 64-67) was 1.1 / 7.3 / 8.7 / 5.4 against the chest's 0.8 / 4.1 / 4.9 / 3.0; now 0.9 / 5.1 / 6.1 / 3.6, so it moves with the chest. Slide still 0.0.
   Walk -> march: the game starts an attack clip with a 0.08 s blend (enemy._begin_attack), not 0.15. Peak per frame at the start of the march: 0.08 s gives chest 6.1, upperarm.l 22.7, lowerarm.l 20.3; 0.15 s gives chest 2.8, upperarm.l 12.0, lowerarm.l 12.1; 0.22 s is the same as 0.15. So 0.15 is enough.
2. Overhead pit / left cap: a wider, smoother pit band (PIT_BAND 0.12 -> 0.16, BAND_SMOOTH 6 -> 12) changed nothing visible (before/after sheet, same pose chop 0.27, same cameras), so it is reverted. The pit lines read as the body's own sculpted detail, not a weight fold.
3. Hand-overs (strip: every 2nd frame from the change):
   - roar -> run: the axe drops from raised to the carry in about 0.2 s; a quick swing, borderline. 0.25 s.
   - execute -> run: the axe swings from low forward up past vertical to the shoulder in about 0.3 s; reads as a snap. 0.3 s.
   - walk -> march: hands move from the carry to the haft; fine at 0.15 s.
