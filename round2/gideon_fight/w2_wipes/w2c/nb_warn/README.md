# Next-build proof: commit A's warnings (gideon-hoh-warn-nb) on next-build itself

- Take tree: LOCAL, not pushed. Branch `w2c-nbproof` @ ff4bc7dd = origin/next-build dc701351 + gideon-hoh-flash-nb (8aedee8a) + gideon-hoh-warn-nb (f5cf0c7e), each cherry-picked cleanly.
- BEFORE: plain next-build dc701351.
- Both trees: preflight OK, 5319 .import files (the same as the fully imported next-build-line tree), and a headless import with 0 script errors.
- Renderer: D3D12 Forward+, guardian_fight in the showcase room (floor 12, seed 52), game camera zoom 8. Next-build has no field arena.
  - The Hand of Heaven on his fight-2 script.
  - Moves: regroup, rain (3.3 s), regroup, Ground the Storm (7.7 s), regroup, Rapture (12.9 s).
- Both takes are complete (1136 frames plus end shot) with 0 script and 0 shader errors.

| file | frame | BEFORE (dc701351) | AFTER (+ A) |
|---|---|---|---|
| nb_warn_f0250_before_after.png | f250, the rain volley | the pale-amber rimmed rings | his gold scorch rings, thinner, on the floor (next-build has no overlap merge, so they still cross) |
| nb_warn_f0530_before_after.png | f530, Ground the Storm | a hot red-orange ring and a red disc at his feet | a thin gold scorch ring; the outer arc is unchanged |
| nb_warn_f0840_before_after.png | f840, Rapture | the warning's pale rim plus a thick dashed glowing band | the warning is a thin gold scorch rim, but the dashed band is STILL THERE (see below) |
| w2c_nb_before.mp4 / w2c_nb_after.mp4 | both takes, 1280x720, crf 30, with sound | | |

Each AFTER rim lies on the floor under the bodies: the hero and Gideon stand over it, and nothing draws over his body.

Still open on next-build: Rapture's dashed band and its shock ring are GideonHohReads' own "readable beat", not a telegraph. On the nb line, commit B (3b3eabf3, "his other floor marks are the same scorch, nothing he lays on the floor glows") removed them. B is not in gideon-hoh-warn-nb, and it does not cherry-pick onto next-build: it conflicts in gideon_hoh_reads.gd and run_tests.gd, and it touches gideon_hoh_wipes.gd, which next-build does not have. Taking that look to next-build needs a hand port of B's reads part.
