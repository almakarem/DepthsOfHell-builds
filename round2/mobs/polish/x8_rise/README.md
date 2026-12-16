# X8 Mired Soul: dark square in Rise (tripo-mobs polish, commit 12478c36)

**What was wrong.** It was the mud "plug" inside the puddle: the floor at z 0.10 that closes the puddle's opening, a flat 48-tri disc. It had one UV, a single near-black texel at the rim, and the inner material darkened x0.55. While he climbs out (Rise frames 24-48), the plug reads as a flat, hard-edged near-black shape beside his planted hand. Death's sink shows it too.

**Fix, at the source:** `tools/character_fit/rig_x8.py` puddle(), switch `X8_PLUG_MUD` (on by default):
- **Colour.** The plug takes the puddle top's median mud texel. The script measures it from the base-colour image over the puddle-top faces, and the build log prints it as [0.243 0.204 0.157]. The plug is drawn with the skirt's own double-sided material, not the darkened inner one.
- **Shape.** A low lumpy mound replaces the flat disc: rings at +12/+20/+24 mm with a small 6 mm wobble.

With the switch off, the rebuild is byte-identical to the shipped glb (md5 6d1845a4). The fixed `x8_tripo.glb` has the same nodes and skin, 18379 tris (x8_inner 1872 -> 1930 verts, x8_ds 6329 -> 6435). **The clips are unchanged:** the skeleton is untouched, and the shipped `x8_clips.glb` is kept.

**Gate B** (re-run on the fixed rig, every clip; gateb.txt): 0 cap fails, 0 spikes, 0 snaps in every clip. Rise: hem 179 degrees (it rises); lowest z -1.82 (starts under the floor). Sludge slide 208 cm is the climb out, as in the merged X8 numbers. The plug mound does not poke through the skirt in any clip (gate B see-through views). A full render of every clip, old body vs new body on the same clips, differs only inside the puddle during Rise and Death.

**Images.**
- rise_plug_before_after_blender.jpg: Rise frames 24-48 at the game view, before (left) and after (right). This is the clearest view.
- gateb_rise_game_frames_after.jpg: the gate B Rise frames at the game view, after.
- ingame_z8_rise_before_after.jpg and ingame_z8_rise_before_after_zoom.jpg: in game at z8, game light. Four Mired Souls hold Rise at 0.22, 0.30, 0.40 and 0.50, before and after. At z8 the change is small: the flat dark disc becomes mud. The black under the 0.22 soul is the puddle opening below the floor line (the X8 README's "dark ring"), not the plug.
- The debris cubes in the in-game frames come from the floor, not from the mob.
