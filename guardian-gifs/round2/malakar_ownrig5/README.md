# Malakar, own rig, proof 5 (review 5 fixes, installed)

Installed on `tripo-rigs`: `assets/characters/guardians/malakar/malakar_tripo.glb` (body, eight weights,
joint caps in its extras) and `malakar_clips.glb` (his 14 own clips). Godot's extracted textures for the new
hands and iron are committed with them; no `.import` files. Godot's own tests pass here:
`guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, first_circle_guardians,
guardian_clips, boss, two_handed` (ALL TESTS PASSED).

## What changed

1. **Shackles.** Every Tripo cuff remnant is deleted (the cuff, its studs and stumps, the old chain and its
   broken links: 28 pieces, listed below). New shackles are modelled: a band 1.6 cm thick with chamfered
   edges, an iron rim rolled over each edge, nine domed studs, a ring on the side. Each is snug on the wrist
   (6 mm over the skin, centred on the wrist's own cross-section) and bound 100% to `forearm_tw`, so it
   never bends with the hand. The colours are sampled from the old cuff's own texels (leather and iron) and
   the old chain's.
   **Chain:** six interlocking oval links hang from the ring, each bound 100% to one bone of a
   three-bone spring chain (`spring_chain_<side>_1..3`, rooted on `forearm_tw`). The game's `HeroSprings`
   swings it. The clips key it hanging toward the floor, swung out by the least angle that keeps every
   link off his arms, hands, chest, head and the floor. No link is left floating along a raised arm.
2. **Debris sweep.** See the list below. Also fixed:
   - The CC0 hand's own forearm stump stood out through his forearm skin as a flap (the "raised
     rectangle"). It is cut inside the band, and the open ends inside the band are capped.
   - A hard edge in the thumb's weights tore the ball of the thumb into pale shards as it closed (the
     "pale spikes by the palm"). The weights now fade out.
   - Two stray triangles (by the kilt and the hips) are removed.
3. **Back skin.** His bare skin above the belt is relaxed in the rest mesh along the normals only (Taubin
   pass: the silhouette is kept, max move 1.2 cm). Folded face pairs, the dark diamonds on the shoulder
   blade, lat, armpit and elbow, are pulled flat: 233 before, 131 after. The rest sit on the hem leather
   and the belt edge, not on bare skin. Normals are smooth across the subdivided regions (welded on load,
   custom split normals cleared).
   **Collarbone bug:** `shoulder.l/.r` had no parent. When his chest moved, the collarbone stayed where it
   was, which drew his shoulder skin out (it showed when he falls). It is now a child of `chest`, so the
   driven clavicle also works for the first time.
4. **Chop wind-up.** It is now one-handed: the axe goes over his right shoulder in his right fist, elbow
   out, and the left arm goes forward and low as a counterweight, fist closed. The left hand rejoins the
   haft on the downswing (both hands at `mid` and `struck`). Execute's coil is re-keyed the same way.
   **New cap, `arm_across = 0`:** how far a hand reaches past his breastbone at chest height or above,
   close in front of him, in cm. It is written into the glb's `joint_caps`, and `helpers_drive.check`
   refuses any key past it.
5. **Hand tone.** The hand colour is now his forearm skin just above the band (62 texels, both arms),
   not a single 0.008 UV patch. The forearm's own painted variation is carried in as a smooth field over
   those texels, and the AO is normalised so the hand's mean shade equals the forearm's. Empty fists use
   a separate fist pose (`rig_a_grip.FIST`).
6. **Every clip re-keyed inside the caps, fingers keyed in all of them.**
   - **Checked:** every key plus three in-betweens per key gap, all 14 clips, 0 frames over any cap
     (`caps_check.txt`).
   - **Legs:** stances and strides that went past the leg caps are scaled back automatically (walk,
     charge, lash, shackle, chains, execute).
   - **Overhead:** the march chop and the roar are one-handed and inside the shoulder cap.
   - **Wrists:** limited by the cap's own measure. Two-handed holds keep a 6-degree margin so the fast
     in-betweens stay inside.
   - **Death:** he is rocked back, his knees give, he folds over them, tips over his toes and pitches flat
     on his face. The axe stays in his slack right hand and lies on the floor beside him. No kneeling,
     because his knee cap is 70. The floor is checked on every third frame: from frame 24 on he never goes
     below the floor (lowest point -0.9 cm at frame 27). Floor-safe in-between keys keep him on it.
7. **Installed** as above.

## The package

- `clips/<clip>/`: each clip's most extreme frame, the frame using the largest share of an arm cap
  (`angles.txt` gives the frame and every angle). Close-ups of the right shoulder and armpit, the left
  shoulder, both elbows and both hands, from front, back and the game camera, at 700 px.
- `death/`: every third frame, whole body, from the game camera and from the side.
- `game/`: in-game holds (`guardian_look --solo`, turned 0, 45 and 90 degrees) of the idle, the chop top
  and the death's last frame.
- `before_after/`: the views AMSA cropped (raised-axe shoulder and armpit front, back and game camera; the
  hand on the haft front and game; the left hand at the chop top; the idle hand), proof 4 against now.
  Also the same in game: the build installed before, against now.
- `shackles/`: the new shackle at rest, textured and untextured, from all sides.
- `islands_and_holes.txt`: every mesh island and every boundary loop of the installed body.

## Debris list

**Removed** (each side mirrored; position in rig units):
- The old cuff band, 328 verts at (0.65, 0.07, 1.39).
- The old fused hand, 324 verts at (0.68, -0.02, 1.19).
- Cuff stud stumps: 42 verts at (0.58, 0.00, 1.39), 41 at (0.73, 0.03, 1.43), 42 at (0.74, 0.11, 1.40).
- The chain's shackle ring and its fragments: 49 verts at (0.56, 0.18, 1.31), 60 at (0.58, 0.16, 1.34),
  44 at (0.60, 0.15, 1.34).
- Old chain links, some broken: 26 to 30 verts each, at z 1.01, 1.06, 1.11, 1.16, 1.21 and 1.26.
- The CC0 hand's forearm stump past the band's middle: 1032 verts in all.
- Two single stray triangles at (-0.30, -0.19, 0.61) and (0.02, 0.00, 1.19).

**Kept:** 129 islands in all, every one a real part.
- His body.
- The hands (2).
- The kilt panels and hem.
- Boots and legs.
- Head and hood.
- Collar.
- The shackle bands, rims and rings, each 100% on `forearm_tw`.
- Shackle studs: 18 of 41 verts each.
- Belt, kilt, boot and collar studs and rivets: 12 to 20 verts each, all open-backed discs sitting on
  their part.
- The two chains: 955 verts each, links touching.

**Holes in bare skin:** none.
- His skin's only open edges are at the waist and the neck, both under the belt and the collar.
- The forearms end inside the bands and are capped.
- The other boundary loops are the kilt and hem edges, the boot tops and ankles, and the open backs of
  studs.

## Still visible / known

- Standing frames put a boot sole up to 2 cm under the floor at the heel. The stance solver plants the
  ankle, and the sole is thicker than it assumes. Every clip does this; the death after frame 24 does not.
- With no haft, the empty fist's thumb lies along the index finger rather than over it.
- From the game camera, the counterweight left arm at the chop top reads as hanging more than reaching
  forward.
- The proof renders and in-game shots were made from the build before the two stray triangles were
  removed. The installed glb is that build without them.
