# Aria gate B: her own clips (bake k16, rig b18, game commit 5b4d843 on tripo-rigs-aria)

Claws and magic only. Per AMSA (2026-12-09), she stays as modelled, with bare clawed hands, and holds no weapon.
- **Game data:** data/mobs.json aria lost its weapons and new_weapons (the KayKit dagger).
- **Her Tripo body:** it has held [] in mob_models.json, and enemy.gd already sets weapons = [] for a custom_look body. Nothing spawns in her hands.
- **New test (second_circle_guardians):** checks that her data holds no weapon and that no mesh hangs on any bone of her body or of her illusions in game. It passes (0 held meshes), and the in-game take shows bare hands in every move.

Every attack is a claw swipe, a tail lash, a wing beat or a cast.

## Gates (every 60 fps frame of all 14 clips, 1,679 frames)

| gate | result |
|---|---|
| caps (CAPWARN: shoulder raise 140 / back 30, elbow 130, forearm 80, wrist 35, hip 45/25/30, knee 90, arm across 0, head turn 30) | **0** |
| limb gate (proof/limb_gate.py, every frame) | **0** failing pair-frames |
| floor (floor pass: feet, tail, wings, body) | **0** frames under in every clip |
| death | feet planted from f31 until the knees land (f104), then the hips (f114) |
| Godot SCRIPT ERROR / Parse Error (import, tests, take) | 0 |

**Death:**
- The settle holds 52 frames up so she never rises once down.
- There are 29 small body lifts (worst 3.4 cm) and 18 tail/wing turns off the floor.

**What the limb gate tests:** her tail, wings, hands and arms against the rest of her body. The pairs are:
- tail into her legs and skirt, and into her trunk;
- each wing into her trunk, her head and hair, its own arm, and the other wing;
- each hand into her trunk, legs, skirt and head, and into the other hand;
- each arm into her trunk.

**How a failure is counted:**
- A vertex fails when it is more than 1.5 cm under the other part's surface and was not already there at rest.
- A frame fails a pair at 3 such vertices.

**What it leaves out:**
- The root of each wing or tail, where it is grafted into her back (12-20 cm).
- The armpit skin pressed against her side when the arm is down.
- Against her head and hair only, the first 25 cm of each wing. Her hair lies over the wing roots at rest and springs in game.

**Fixes made to reach 0:**
- Kiss: the hand was moved off her face at the lips.
- Masquerade: the mask hand came off her face.
- Claws: the rakes were moved out from her chest.
- Gust: the wing sweep was moved off her head.
- Run: the fold was narrowed so the wings never touch.
- Death: the tail now rises off her hips and lies to her left, clear of her legs.

## Angle and cloth-edge check (angles/)

**What was rendered:** the game camera's 38 degree pitch, turned round her at yaw 0 (facing), 45, -45 (front-right), 70 and -70 (front-left / back-left), and 90 (side). Idle, walk and run were checked at zoom 8's own pixels (x2.5), plus close tiles at yaw 0, 45 and -45.

**Results:**
- No skirt-slit edge, hair strand or wing edge reads as a weapon or a stray line.
- The wings render double-sided, as in game: the membrane always shows, never a bare strut.
- The skirt's torn panels read as cloth at every angle.
- Her tail is a thin pink line with a spade that hangs out to her left. It reads as a tail, not a blade, because it curves and ends in the spade. It is the one long thin shape at zoom 8.
- **Hands at rest:** the right hand sits on her hip and the left is held out low, both claws half curled. They read at every angle at zoom 8.

## Per clip (casting part = what the effects should come from)

| Clip | Length | What it does | Hit / cast at | Casting / striking part |
|---|---|---|---|---|
| idle | 3.0 loop | Contrapposto: weight on her left, hip out, head tilted. The wings breathe slowly (fold 0.42 ± 0.1), the tail sways with her hips, the right claw is on her hip. | breath 0.60 / 2.10 s | - |
| walk | 1.1 loop | A predatory catwalk with crossing feet and hip sway; the shoulders counter. Wings half folded, the tail sways opposite her hips. Ground speed 0.87 m/s. | steps | - |
| run | 0.67 loop | Leaning 16 degrees, long strides. Wings folded tight back (they still stand above her shoulders: they are large), the tail streams back and lifted. Ground speed 3.52 m/s. | steps | - |
| kiss | 1.8 | Right fingers to her lips, then the arm flung out at you (the kiss blown). Wings lift on the throw. | cast 0.28 s, hit 0.75 s | **cast: lips** (right fingers at her lips); **hit: hand_r** |
| charm | 2.6 | Both hands open and beckon, then she draws you in, pulling both claws back to her chest. | cast 0.37 s, hit 1.10 s | **hands** (both palms) |
| mirror | 1.9 | Wings wrapped round her, then flung wide (her illusions burst out). | cast 0.30 s, hit 0.80 s | **wings** |
| tail | 1.4 | The tail coiled to her right and raised, then lashed across in front with a hip turn; whip at the tip. | hit 0.58 s | **tail** (the spade, spring_tail_c_4) |
| gust | 1.9 | Wings raised high, then beaten down at you, palms thrust forward. The silhouette at zoom 8 changes the most of any move. | cast 0.30 s, hit 0.80 s | **wings** |
| claws | 1.4 | The right claw raised high and back, raked down across with a step in, then the left raked up across. | hits 0.58 / 0.95 s | **hand_r**, then **hand_l** |
| masquerade (enraged) | 2.4 | The left hand drawn across her eyes like a mask with a turn of the hips, then both arms and wings flung wide (her copies). | cast 0.38 s, hit 1.00 s | **cast: hand_l** (the mask); **hit: hands** |
| heartbreak (enraged) | 1.9 | The right claw raised, cupped, then crushed shut (a heart crushed) as she leans in. | cast 0.30 s, hit 0.80 s | **hand_r** (closed claw) |
| hit | 0.45 | Recoil back and to the side, wings jolt, then recover. | grunt 0.02 s | - |
| roar | 2.2 | Gathers, then rises with wings spread wide and beating, head back, arms open; then settles. | roar 0.88 s | - |
| death | 2.4 | Clutches her chest, sags, and topples forward on planted feet. The wings fold down and collapse flat on the floor beside her; the tail rises off her hips and settles to her left. | cry 0.15 s; knees, body | - |

In the game the blow lands at 0.42 of each attack clip (rate = length × 0.42 / windup); all strikes are keyed there. The casting parts are in data/guardian_events/aria.json as "part" on each "hit" and "cast" event.

## In game (ingame/)

**Setup:** floor 8 (2-3), zoom 8, sound on, under the frozen-frame guard (run_job.py rc 0).

**What was recorded (aria_ingame_floor8_zoom8.mp4, 30 s):**
- the roar;
- the run in;
- every move: kiss, charm, mirror, tail, gust, claws, masquerade, heartbreak;
- hit and death.

Stills are in aria_ingame_stills.jpg. Her hands are bare throughout. Her guardian_sounds entry gives booted steps, a light whoosh on the rakes and lash, and a membrane swish on wing snaps. She has no voice yet.

## Tests (proof/tests.txt)

These ran on the import, with 0 SCRIPT ERROR:
- guardian_tripo, joint_lock, held_stow, own_clips_only, skinning, mob_models, guardian_clips, guardian_death_props, miniboss, spring_jumps, second_circle_guardians, second_circle_movesets: ALL PASSED;
- clip_events: ALL PASSED (rerun after adding data/guardian_sounds.json aria; the first run failed because she had no entry).

## Voice

The request is audio_req/aria_voice.json on the mccams branch (9409c76). It asks for:
- 9 shouts (one per move, plus enrage) × 3 takes;
- 14 efforts;
- voice_fx guardian_female with her chorus and echo.

It also lists the foley gaps: claw swipe, tail crack, leathery wing flap and fold, light boot steps, and her spell sounds.

## Accepted minors

**The run's wings:**
- They are folded tight, but her wings are large and still stand above her shoulders in a V from the front.
- Folding them further makes them meet behind her, which fails the limb gate.

**Her tail:**
- It is long and thin, a pale pink line hanging to her left at rest.
- It reads as a tail at zoom 8 because of the curve and the spade.

**Kiss and charm:**
- The wings move less than in mirror, gust and masquerade (a small lift only).
- The silhouette change in these two is carried by the arms.

**The death:**
- The worst foot-ball miss before the topple is 17.3 cm, as on Ravus. It is the roll onto her toes.
- Ankle slide is 0.

**The hub trophy plinth (hub.gd):** it showed the mobs.json weapon after she was killed. With the weapons removed it now shows none.

## Files
- **pages/:** gate pages, every 4th frame (idle every 12th, charm every 6th, masquerade and roar every 5th/6th, death every 3rd). The columns are zoom 8, upper front / game / side, and lower game / side.
- **angles/:** the cloth-edge and angle sheets for idle, walk and run.
- **aria_clipsB_review.mp4:** every clip, game camera and side.
- **ingame/:** the take, its stills and its end frame.
- **proof/:** the bake log (caps, floor, death), the limb gate script and its results, the gate page script, the review-video script, gspeed, mkvoice_a.py and the test logs.
