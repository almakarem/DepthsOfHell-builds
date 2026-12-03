# Lilith gate A5, round 4: the sleeve's back panel under the arm (LIL_SHORT, r113s)

This change is on the lilith-short-sleeve branch only, behind the switch `FEAT["lilith"]["elbow_panel"] = "l"`.

## What it was

The grey sheet under the forearm at fwd 90 is the sleeve's back panel, hanging under the arm from below the armpit to
the elbow. PICK on r110s showed two problems:

- Its upper half, at rest (0.24-0.26, 0.08-0.12, 1.52-1.56), held about 0.4 upper arm and 0.35 chest plus some pit
  helper. That came from the armhole field and pit_back, eased in at the rim of the shoulder field. When the arm came
  forward, this half was drawn out between arm and body.
- Its lower edge by the elbow, at rest (0.25, 0.08, 1.47), was on the sleeve's drape bone. The short sleeve hands that
  bone's share to the forearm, so this edge rode the forearm whole (0.85-0.92 lower arm).

## What changed

- **`elbow_panel` (rig_a, weight stage, after shoulder_field):** sleeve vertices under the arm (more than 18 cm below
  the joint, from 45 % down the upper arm to a quarter of the forearm) are weighted by their place along the arm, the
  same way sleeve_geo weights the sleeve's front:
  - upper arm > elbow helper > forearm, across the elbow (`smooth(0.80, 0.98, t)`);
  - no chest and no pit helper;
  - within 3 edge rings of the robe the panel is sewn to, it eases back to the weights it had.
  - 101 vertices changed; 34 of them are in the eased band.
- **shorten_sleeve:** with the switch on, the hem's drape share by the elbow is split the same way (15 vertices) instead
  of going to the forearm whole.

Example weights at rest:

| rest position | r110s | r113s |
|---|---|---|
| (0.259, 0.115, 1.52) | 0.42 upper arm, 0.37 chest | 0.82 upper arm, 0.09 chest |
| (0.253, 0.08, 1.467) | 0.85 lower arm | 0.48 elbow helper, 0.27 lower arm, 0.25 upper arm |

## Pages

Each page shows the front and game views at 3x (the gate's shoulder and sleeve close-up tiles). Top row is r110s,
bottom row is r112s. r112s has the same weights as r113s; r113s differs only by one extra face on the lining list.

- `fwd90.jpg`
- `reading.jpg`
- `elbow90.jpg` (from the sleeve page)
- `elbow140.jpg`
- `up85_elbow90.jpg`

What the pages show:

- **fwd 90, reading:** the dark sheet under the forearm is now lighter purple cloth hanging round the arm, and the elbow
  bit reads as sleeve.
- **elbow 90, elbow 140, up 85 elbow 90:** no change visible; nothing new tears.
- **Still there:** at fwd 90 front a smaller piece of the panel still hangs under the upper arm. It is cloth that hung
  under the arm at rest and now turns with it. Without a drape bone it does not fall toward the ground.

## Checks

- Lining audit on the short sleeve, views front, back, side, lside, game, top. See the table below.
  - r112s showed 1 px in the full set at (0.18, 0.033, 1.426), on the robe side under the arm. I merged that one face
    into the list (284 -> 285).
- Tests pass with r112s temporarily in assets: guardian_tripo, joint_lock, held_stow, own_clips_only, skinning,
  mob_models, first_circle_guardians, guardian_clips, clip_events. The committed assets glb is unchanged.

Lining audit, r113s, px outside openings:

| set | px |
|---|---|
| full gate set | 0 |
| shoulder + sleeve pages | 0 |
