# Gate B: the Miser (avarice_twins), bake k7

Clips: assets/characters/guardians/avarice_twins/avarice_twins_clips.glb (13 clips, 60 fps, prefix avarice_twins_).
idle 3.2 s loop, walk 1.3 loop, run 0.8 loop, tug 1.6 loop, hit 0.5, roar 2.2, hook 1.8, rake 1.5, hoard 5.0, hurl 1.9, spill 2.4, slam 2.1, death 2.4.

## Sheets
- pk_*: each clip from the game pitch at yaw 0/45/-45/90, plus the silhouette (s8). These are the game-camera judge.
- up_*: upper body and shoulders at the key frames. hands_*: close-ups of the right (staff) and left (box) hands.
- sil_*: every move's silhouette at wind-up, hit and hold.
- lo_*: legs and the coat skirt. d3_*: the death every 3rd frame (z8 = game camera at its zoom).
- The sheets are k7 (the reviewer saw k6; k7 changed the tug, the spill tip and the hook recovery).

## Numbers (k7)
- Caps: 0 frames past cap on all 13 clips (hook-arm elbow <=90 hanging, box-arm elbow <=120, box forearm roll <=37).
- Head: no prop within 8 cm of the head in any frame. Nearest: hook 0.383 m (roar), box 0.218 m (hurl).
- Face cover at yaw -45..45, over 15%: hook strike 1 frame, rake strike 1, roar wind-up 2. Recoveries 0.
- Floor: 0 frames with the body or a prop under the floor. The dropped hook and box rest at 0.004 m.
- Foot slide: 0 in every attack. tug 3.7/2.6 cm, run 1.0/4.0, walk 0.7/3.3, death 3.5/2.6.
- Death pops: feet <=4.0 cm a frame, hips 5.6.
- Loop seams: idle 0.3 deg, walk 2.3, tug 3.2, run 4.8 (foot.r).
- Limb: arm into trunk 1.5-1.6 cm (armpit with the arm raised, hook/rake). In the death settle, the hand rests 3.5 cm into the legs (f119+).
- Keys: 0 pairs over 0.9 similarity. Top 0.842.

## Reviewer (one, sheets + checklist only) and what was done
- The tug did not read as a haul. FIXED k7: a long reach-out and heave-back with a lean.
- The spill did not tip. FIXED k7: the box tips up to 26 deg and is free to hang tipped.
- The hurl releases nothing. NOT CHANGED: the coins are an in-game effect (gold_hurl); the clip carries the throw.
- The death reads stiff (a frozen hunch, then a plank fall). NOT CHANGED: it is within the gates; a remaining fault.
- The coat skirt is rigid in the walk and run. NOT CHANGED: the kilt bones are driven but small; a remaining fault.
- The box covers the face at yaw 90 in hoard and hurl. NOT CHANGED: yaw 90 is outside the -45..45 rule; the hoard raises the box as a shield.
- The staff crosses the face in hook f45. The face gate shows 1 strike frame. Recovery FIXED (k7: 0 recovery frames).
- (minor) The jagged right cuff and a thin right wrist in close-ups. These come from the mesh, gate A. Remaining.

## Known faults
- The box mesh crosses the box-arm forearm (prop gate, every frame). This is the gate A grip; at game scale it reads as holding the handle.
- Armpit pinch 1.5-1.6 cm with the arm raised.
- The hand rests 3.5 cm into the legs in the death settle.
- Foot slide 3-4 cm in tug, run and walk (loops are not stance-locked).
- The death fall is stiff. The coat skirt barely swings.
- The revive snaps to idle (there is no rise clip). The Waster needs its own anim_by entries.
