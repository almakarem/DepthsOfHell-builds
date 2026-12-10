# Cerberus gate B: his own clips on his gate-A rig

18 clips keyed on his own quadruped rig (b12, gate-A caps), baked at 60 fps, installed as
`assets/characters/guardians/cerberus/cerberus_clips.glb` (clips named `cerberus_*`).
Built by `tools/character_fit/clips_cerberus.py`, stripped by `clips_strip.py` (bone rotations
plus hips translation only: no scale tracks, so a severed head stays scaled away), audited by
`sheets_cerberus.py`.

## Clips (60 fps)

| clip | s | frames | game name(s) |
|---|---|---|---|
| idle | 3.00 | 180 loop | Idle |
| walk | 1.40 | 84 loop | Running_A / Walking (ground 1.00 u/s) |
| run | 0.60 | 36 loop | chase (rotary gallop, ground 5.56 u/s) |
| lap | 0.50 | 30 | lap ability |
| rush | 0.60 | 36 | rush (dash_anim) |
| snap | 1.10 | 67 | bite (Unarmed_Melee_Attack_Punch_A), middle head |
| breath | 1.60 | 97 | breath (Spellcast_Shoot), left head pours |
| howl | 2.00 | 121 | howl (Spellcast_Raise), right head lifts |
| roar | 2.40 | 145 | Taunt, bowed, three mouths in turn |
| maul | 1.30 | 79 | maul (1H_Melee_Attack_Slice_Horizontal), left fore rakes |
| pounce | 1.80 | 109 | pounce (take-off 0.756 s, land 1.134 s = the game's 0.5 s flight) |
| leap / air / land | 0.56 / 0.40 / 0.77 | 34 / 25 loop / 47 | Jump_Start / Jump_Idle / Jump_Land |
| three | 1.40 | 85 | three heads strike l, m, r in turn |
| hit | 0.60 | 37 | Hit_A/B, Block_Hit (forepaw knocked back a step) |
| brace | 1.00 | 60 loop | Idle_Combat / 2H_Melee_Idle (growl) |
| death | 2.20 | 133 | Death_A/B (hind legs give, sinks to the belly, heads fall one by one) |

Strike lands at 0.42 of each attack clip (the game's HIT_FRAC).

Wiring: `data/mob_models.json` cerberus `tripo` look now maps every stock name to these clips
(`clips: null` drops the old Rig_Large `own/*` library for that look; the classic look keeps it).
His ability code already plays `cerberus_snap/breath/howl/maul/pounce/three/lap/rush`, which now
resolve to the new clips.

## Numbers (read back from the exported file, game cm)

- Every key inside the gate-A caps (builder clamps, report CAPS_OVER: none). Jaws max 34.5 deg.
  Tail pitch max 20 deg up. Side heads never turn inward (turn_in cap 0 used as a floor).
- Head-to-head penetration: 0.0 in every frame of every clip.
- Planted-paw slide: idle, snap, howl, roar, three, hit, brace, land 0.0-0.2; walk 0.9; maul 1.9;
  breath 2.0; pounce/leap 6.0 (fore) / 2.0 (hind) on the two frames before take-off;
  gallops (run/lap/rush) fore 3.6-5.2 at the end of stance at 5.8 m/s; death 2.1-4.2 while the legs fold.
- No paw under the floor (lowest -0.2 cm, death). Strut (limbs vs body, all yaws): 0 fails.
- Springs (collar chains, mane, tail) move 5-44 cm and lag in every clip except brace (tail ~1 cm)
  and air (held pose, 1-3 cm).

## Pages

- `silhouettes.jpg`: key frame of every attack, roar, hit, growl and death beside idle; rows
  silhouette yaw 0, silhouette yaw 45, textured yaw 0/45/90.
- `sheets/ef_<clip>_game.jpg` / `_side.jpg`: every frame, game camera and side.
- `sheets/spring_<clip>.jpg`: chains, mane, tail against rest.
- `ingame/ingame_z8.jpg`: in-game z8 stills, Sleet Fields (floor 12): rows bite open, bite strike,
  howl; columns yaw 0, 20, -20, 90, -90. `ingame/closeups_bite_howl.jpg`: crops. No glow or light
  added; heads read from posing.
- `readback_lines.txt`, `readback.json`, `bake_report.txt`, `strut.json`.

## Self-review (one independent reviewer, sheets + checklist only)

Flags and what was done:
1. Far side head rolled with a stretched neck in three (f40-56) and death end. Fixed: side
   heads turn out less in three (head/neck/skull 10/8/4), death heads lie out to the sides with
   less nod. Rechecked on the new sheets.
2. air did not join up (legs swung in its last frames). Fixed: air is now one held mid-flight
   reach with a slight breathing loop.
3. Paw slide at take-off and in the gallops (numbers above). Accepted minor: push-off frames and
   fast gallop at the game camera.
4. Springs nearly still in brace and air. Accepted minor (held poses).
5. At yaw 0 roar, pounce coil, maul rake, breath pour sit close to idle; snap drops all heads within
   about 2 frames. Accepted: at yaw 45 and in game they separate (silhouettes page); roar was
   already deepened (bow 0.2).
6. maul fore leg straight just before the slam; death is a sink to the belly rather than a fall on
   the side. Accepted as designed.

## Tests (Godot, --retries 0, 0 SCRIPT ERROR)

guardian_tripo, joint_lock, skinning, mob_models, guardian_death_props, own_clips_only,
third_circle_mobs, third_circle_guardians, guardian_clips, clip_events, third_circle_floors,
spring_jumps, third_circle_movesets: all pass. own_clips_only gains a Cerberus check (every name
resolves to a `cerberus_` clip, no `own` library, no scale/position tracks except hips, a severed
head stays scaled away while Idle plays).
