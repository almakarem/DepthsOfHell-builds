# The prayer clip's cape off the stone (gf_wipes): for AMSA's yes

Game commit: `91e928b1` on `gideon-fight-wipes` (parent `d52d209c`, the kneel cape k8). It is its own commit and changes only `gideon_hoh_clips.glb`.

## What changes

- **The clip:** `gideon_hoh_prayer` is the transition's prayer. Its rise from f165 plays in the game; f165 itself is held through the wave.
- **Before:** as keyed, his cape went under the stone on f18-f255. In the game that is down to -0.33 m at f211 (-0.196 m in the clip's units).
- **The fix:** only the cape's 8 channels in that clip are re-keyed (cloak.l/r, spring_cape_{l,r}_{1,2,3}).
  - Each link is swung back about his hips' side axis only as far as keeps it 2 cm or more off the stone and off his legs.
  - It blends in over f6-18 and out over f250-262. Outside those frames the clip is as keyed.
  - Every other channel and clip is byte-identical.
- **After, in the clip:**
  - lowest 0.028 m (f156), 0 frames under 2 cm;
  - legs cleared by 0.0076 m or more past what each vert needs (as keyed: -0.0075);
  - largest per-frame vert step 0.059 m (as keyed: 0.062).
- **After, in the game** (clip_take, his 1.6x model): the cape's lowest is 0.042-0.12 m from f150 to f240.
  - As keyed: -0.14 to -0.33 m.

## Tests (hold q9, on the committed glb)

Transition, spring jumps, clip import, clip events, own clips only, and the wipes with the kneel: **473 ok, 0 FAIL, 0 script errors**.

- The co-op pull-interrupt timing check, which failed once in hold q6 (a timing flake, not in the prayer clip), passed in q7 and q9.
- The prayer's 8 cape channels were grafted onto the kneel cape k8's glb (d52d209c) and checked byte for byte: every other channel of every clip is as k8's.

## Pictures

- `ba_game.png`, `ba_fl.png`, `ba_fr.png`: before (top row) vs after (bottom row), at the game camera, front-left and front-right.
- Frames: f150, f165 (the held frame), f195, f211 (the old lowest), f230, f255.
