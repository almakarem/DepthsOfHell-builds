# Gideon HoH throws: the flyer hand-offs, measured

Godot 4.7.2 headless at a fixed 60 fps (`tools/character_fit/gideon_hoh_loco/handoff_take.tscn` and `handoff.py` on
branch `arm-fix-gideon_hoh`): him spawned as the game does, the clip up to the strike, his own throw code, then the game
running frame by frame, his clip at its game rate. Each frame is read once drawn. Distances in game metres (the game
draws him at 1.68x his model). BEFORE is the shipped throw effect; AFTER is `arm-fix-gideon_hoh` 5ae03c4d. "Held" is
the prop in his hand on the last frame before the hand-off; "his grip" is where his hand holds it on the frame itself.
Gate: the first thrown frame starts from the prop as held (within 5 cm and 10 deg of his grip that frame), no vertex
moves more than the prop's own largest flight step, and after the catch the frame differs by 10 cm and 20 deg at most.

| Hand-off | BEFORE (the shipped flyer) | AFTER (arm-fix-gideon_hoh 5ae03c4d) |
|---|---|---|
| Hammer release (f056r -> f056s) | first thrown frame 0.736 m and 7.2 deg off his grip; 0.793 m and 17.2 deg from the held one; largest vertex move 1.201 m against its own flight step 1.158 m: **FAIL** | first thrown frame 0.000 m and 0.0 deg off his grip; 0.356 m and 16.1 deg from the held one (his hand's own move that frame); largest vertex move 0.718 m against 1.180 m: **PASS** |
| Hammer catch (L069 -> L070) | last flying frame 0.519 m and 120.6 deg off his fist; the next frame, in his hand, 0.591 m and 130.2 deg away; largest vertex move 3.064 m: **FAIL** | last flying frame 0.000 m and 0.0 deg off his fist (drawn in it); the next frame 0.074 m and 10.0 deg away (his hand's own move; limit 10 cm and 20 deg); largest vertex move 0.358 m: **PASS** |
| Javelin release (f054 -> f054s) | first thrown frame 0.661 m and 140.5 deg off his grip; 0.818 m and 126.7 deg from the held one; largest vertex move 2.944 m against its own flight step 0.734 m: **FAIL** | first thrown frame 0.000 m and 0.0 deg off his grip; 0.177 m and 16.8 deg from the held one (his hand's own move that frame); largest vertex move 0.272 m against 1.099 m: **PASS** |
| Shield release (f041r -> f041s) | first thrown frame 0.633 m and 19.1 deg off his grip; 0.695 m and 13.4 deg from the held one; largest vertex move 0.793 m against its own flight step 0.750 m: **FAIL** | first thrown frame 0.000 m and 0.0 deg off his grip; 0.156 m and 10.1 deg from the held one (his hand's own move that frame); largest vertex move 0.281 m against 0.695 m: **PASS** |

Just before the release, in his hand, the props move about 0.27-0.34 m (hammer), 0.66-0.73 m (spear) and 0.18-0.50 m
(shield) a game frame, so the AFTER held-to-thrown gaps are his hand's own move: nothing jumps. After the release the
hammer's tumble builds up over 5 frames (3.4 to 17.2 deg a frame); the spear turns point first over its 7 frames out
(7 to 29 deg a frame; its tip moves up to 1.1 m a frame while its grip moves 0.8 m); the shield's spin builds up over
5 frames (1 to 13 deg a frame). On the way back (Fable pass) the hammer's spin eases from its full 17.2 deg a frame to
rest (L022 to L057); over its last 12 frames it comes in grip first, its head out and up to his right, and settles into
his grip (at most 10 deg a frame); it is home on the same frame as before the fix (L070).

Clearance, AFTER, every frame the prop is drawn, in his model space (rule: 8 cm):

| Prop | to his helm and visor (head set) | to the halo | rule |
|---|---|---|---|
| hammer | 0.130 m model (0.218 m in game) at f044, in hand | 0.103 m model (0.173 m) at L099, in hand | >= 0.08 model: **PASS** |
| spear | 0.583 m model (0.980 m in game) at f042, in hand | 0.871 m model (1.464 m) at f042, in hand | >= 0.08 model: **PASS** |
| shield | 0.175 m model (0.294 m in game) at f038, in hand | 0.205 m model (0.345 m) at f032, in hand | >= 0.08 model: **PASS** |

Hammer catch, its last 12 frames in (Fable pass; `handoff.py` CATCH_ARM / CATCH_SCREEN and `turncheck`; the shipped game,
the previous round d6cab110 and this branch; "-": the shipped dump has no arm data). L068, the frame before it lands in
his fist, is the one frame its head is drawn over the elbow end of his forearm (game cam 0.00-0.39 of it, where the held
head covers 0.00-0.34 on the next frame; fr45 0.00-0.57 against 0.00-0.38), never over his wrist or hand (>= 0.22 m).

| Catch, last 12 frames in | shipped | d6cab110 | AFTER |
|---|---|---|---|
| its grip leads (its head no nearer his fist than its grip) | - | 3 of 12 (head first) | 12 of 12 |
| nearest point past its grip to his forearm / hand (3D, rule 0.12 m) | - | 0.485 m | 0.620 m |
| its head on screen over his forearm / hand, nearer the camera (rule 0.10 m) | - | fr45 0.000 m (L067), game cam 0.001 m (L068) | fr45 0.001, game cam 0.001 m, L068 only |
| the same, leaving out the stretch the held hammer's head covers on its arrival frame | - | fr45 0.000 m, game cam 0.001 m | fr45 0.002 m, game cam 0.098 m |
| turn per frame (world; against his grip over its last 12; rule 22.4 deg) | 22.1 deg | 18.2 deg | 17.4 deg |
| its turn into his grip, world, against its old spin (rules -8 deg a frame, -45 deg in all) | none (forward 206 deg) | none (forward 95 deg) | -5.7 deg a frame, -24 deg in all |
| spin over its hold and way home | full spin (17.2 deg a frame) into his hand | full spin to L060, then turned into his grip | eased from its full spin (17.2 deg a frame) to rest, L022 -> L057 |
