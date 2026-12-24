# HoH's own kneel: Kneel_Enter / Kneel_Hold / Kneel_Rise (gf_wipes)

Game commit: `464fe656` on `gideon-fight-wipes` (parent `70c6dcda`); the laid hammer's rest on the stone `e33a3ba6`.

Files:
- `assets/characters/guardians/gideon_hoh/gideon_hoh_clips.glb`: the k7 clips;
- `data/guardian_events/gideon_hoh.json`;
- `scripts/enemies/gideon_hoh.gd`;
- `scripts/combat/gideon_hoh_wipes.gd`;
- `scripts/combat/gideon_hoh_wipes_take.gd`;
- `tests/run_tests.gd`.

## What it is

- **Three clips of his own** replace the old kneel, which was his death clip frozen at 1.50 s.
  - **Kneel_Enter:** he goes down onto both knees, shins flat, hands clasped.
  - **Kneel_Hold:** the held kneel, breathing.
  - **Kneel_Rise:** a weighted rise.
- **API:**
  - kneel(), kneel_hold(), rise() and kneel_off() play the three clips.
  - Outside the prayer, he first lays his arms down with lay_arms(), then kneels once they are down, and takes them back as he rises with rise_armed().
  - The prayer (GideonHohWipes) and the story's spare (W4) both use this.
- **Fallback:** a body without these clips still kneels in the death clip. The game logs "NO KNEEL CLIPS" when it does.
- **The loop is named `gideon_hoh_kneel_hold`, not `..._kneel_loop`.**
  - Godot's scene importer treats an animation whose name ends in `_loop` as a loop and drops the suffix.
  - Under the old name the game found no kneel loop and fell back to the death clip.
  - Use `GideonHoh.KNEEL_LOOP`, never the literal name.

## Tests (hold q4, my branch tree)

thrown props + wipes (the kneel) + jav + transition + clip events + HoH loco + handoff: **349 ok, 0 FAIL, ALL TESTS PASSED, script errors 0**.

## Pictures

- `review_k7.png`: a Blender sheet.
  - Rows: the game camera, front-left, front-right.
  - Columns: enter (0.45 s), the loop mid-breath (1.6 s), rise (0.55 s), then the cape's lowest frame in each clip (enter 0.35 s, loop 2.98 s, rise 0.40 s).
- `cape_lowest_side_k7.png`: those three lowest frames close up, from both sides.
- **The cape in these clips is k7's: still under review.** The coordinator passes the body; the cape is being redone (k8) to drape on him:
  - down his back;
  - over his calves and heels;
  - on the stone behind his feet.
  - The body keys do not change with it.
- The in-game before/after takes (the old frozen kneel vs these clips) follow once the coordinator passes k8.

## Not ours: the prayer clip's cape

- `gideon_hoh_prayer` is the transition's prayer clip (the held f165 and the rise f165-264). As keyed, its cape goes under the floor on f18-f255.
- Lowest: -0.196 m at f211. At the held f165: -0.163 m.
- That is not from this kneel. It is fixed separately, in its own commit, for AMSA's yes.

## k8: the cape draped on him (for the coordinator's look; not committed yet)

- **What k7 did:** swung the cape's three links back as one board. Side on, it was a straight plank from his back to the stone behind his feet, with an open gap over his calves.
- **Why the hem cannot reach the stone:** knelt, his shins and long pointed sabatons lie on the stone out to 0.97 m behind his hips, 0.18-0.30 m high (glb units). The cape hangs 1.0 m from its hinge on his hips, so the hem cannot reach the stone past his toes.
- **k8:** each link falls from its own idle hang, swung back only as far as keeps it clear:
  - the upper link hangs down his back (19 deg);
  - the middle link rests on his calves and heels;
  - the last link rests along the tops of his boots.
  - No link's swing changes more than 4 deg a frame.
  - In the hold, the lower two links sway up to 2.5 deg with his breathing.
  - Only the 8 cape channels of the three kneel clips change; the body keys are byte-identical.
- **Numbers, every frame (glb units):**
  - **Hold:**
    - middle link 1.7-2.4 cm off his calves/heels;
    - last link 1.0-2.1 cm off his boots;
    - never closer than 0 to his body;
    - largest step 0.005 m a frame.
  - **Enter / rise:**
    - lowest 0.026 / 0.029 m off the stone;
    - body margin 0 or more on every frame.
    - The largest per-frame steps (0.137 m) fall on frames where his own body moves 0.16 m. The cape's step beyond his body's is at most 0.012 / 0.016 m.
- **Pictures** (Blender, review_k7's six frames: enter 0.45 s, the hold mid-breath 1.6 s, rise 0.55 s, enter 0.35 s, hold 2.98 s, rise 0.40 s):
  - `review_k8.png`: the game camera, front-left, front-right.
  - `side_k8.png`: both sides.
  - `side_k7.png`: k7 at the same frames and views, to set beside it.
