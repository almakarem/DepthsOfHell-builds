# Ruth, Talitha and Talitha's floor (AMSA 2026-12-15 22:45Z)

## Rules (project memory, AMSA's)
- Opus does the work; Fable only for the final check of each finished piece.
- No Claude attribution anywhere in git (no Co-Authored-By, author TheAMSA).
- All Blender work on this PC (Blender 5.3 Steam).
- Load skill `tripo-blender-godot-rig-anim` for all rig/anim work. Follow guardian_lessons.md.
- Before any video goes to AMSA: close-up frame checks of shoulders, arms, armpits, hands, knees, elbows (flex>110 -> forearm roll within +-60), on every clip's extreme frames, at the game camera (38 deg down, facing/FL/FR) AND in the real game (retarget!). Independent reviewer subagent on the fixed checklist before reporting READY. "Really good, not PERFECT".
- Every long job through the wrapper with hard timeout + .done/.failed; heartbeat file in handoff\; commit + push as you go.

## 1. Models
- Ruth: the mob thread's worker started her; branch `tripo-chars-ruth`, handoff\ruth_handoff.md. Continue from there.
- Talitha: look in Documents\Projects\tripo-models\characters\ and the Tripo account (Tripo MCP: list model assets/tasks). If no Talitha model, make one with the Tripo MCP (multiview_to_model) from
  concept-art/ruth-talitha/T-T turnaround.jpg (+ T concept.jpg) in the builds repo, branch claude/project-thread-7uyeip.
  Ruth's pictures are there too (R concept, R-T turnaround, R-D dialog). Save GLBs in tripo-models\characters\.
  Talitha is a young child (about 8-10): keep her child-proportioned and modest, red ribbon in her hair.
- Audit the Tripo mesh first (scripts/audit.py; hollow shells, fused fingers, deleted islands).

## 2. Rig + animate (own rig per character, the Guardian method)
Clips needed:
- Both: idle, idle2, walk, talk/gesture, look-around, sit/kneel, hug (Ruth+Talitha / with Ajvar), cry/comfort, turn.
- Ruth (prologue + memories): argue (arms crossed, sharp gesture), reach/hold hand, cooking/tending pose, cradle baby (Talitha's birth memory).
- Talitha (her floor, no weapons): walk, run, sneak (crouched), hide/cower, scared idle (heartbeat high), repel pulse (both arms push out), faint (collapse), get up, pick up item, draw on wall (the "Papa with horns" memory), beg/hold Papa's arm (prologue).
- In-game check: Npc/story actor at game camera, z8 and close-up.

## 3. Swap stand-ins
Story systems are on branch `story-systems` (PR 18, scripts/story/, data/story_systems.json). Ruth/Talitha in MemoryStage and Prologue use KayKit bodies: replace with the new models (keep KayKit as fallback if file missing). Make a new branch `ruth-talitha` from story-systems.

## 4. Talitha's floor (design, agreed with AMSA; Story Bible)
- Where: the very next floor after the meeting (Glimpse 4: C5 after Gressil, in the Merchant's back room) = start of Circle 6. ~15 min. Reachable now through the dev console (`story floor` / `story meet`); the game has no C5/C6 yet, so use a Hell floor themed as twisting/refusing her (borrow C3/C4 kit) with its own seeded layout.
- Played as Talitha. No weapons, cannot kill.
- Heartbeat/fear meter: rises near demons (distance + line of sight), calm when hidden/still; panic makes demons sniff her out (noise radius grows with fear). Audio heartbeat + screen vignette.
- Repel pulse: pushes demons away; stronger the more afraid she is; costs/drains (fear spike or stamina). Risky by design.
- Max fear = she faints -> back to last checkpoint (checkpoints = hiding spots/lit niches).
- Hell refuses her: floor sections twist/shift around her (walls slide, corridors re-route), hands from walls (light), demons hunting by scent.
- Gideon finds her midway (use his game model, calm walk-alongside AI, asks why she came down). Near him her heart calms, but his holy aura slowly hurts her (half demon): HP drains within his aura radius; player chooses how close to stay. He fends off demons nearby.
- She walks the places Ajvar passes later: she leaves the bloody handprint and red ribbon (Glimpse 1 props) on the way.
- Ends at the Lost Merchant's shop: she unmasks him ("Why does the shop man have wings?") -> Story flag for The Father's Debt; Merchant takes her in.
- Co-op: host plays her floor; partners watch as shades.
- Dialogue lines in data/story_systems.json (unvoiced placeholder ok), portraits from T-D / R-D dialog sheets.
- Tests in tests/story_tests.gd (fear meter, repel, faint->checkpoint, Gideon aura, unmask flag).
- Showcase video of the whole floor (z8) for AMSA after Fable final check.

## Reporting
Post READY at each milestone: (a) models found/made, (b) Ruth rig+clips passed, (c) Talitha rig+clips passed, (d) stand-ins swapped, (e) floor playable, (f) final. Put review pictures/videos in the builds repo branch claude/project-thread-7uyeip under ruth-talitha/.
