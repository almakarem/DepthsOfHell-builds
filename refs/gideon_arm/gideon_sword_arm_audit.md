# Ser Gideon Prise: sword arm audit (fight 1, showcase k19)

Source: `vfx/gideon/gideon_showcase.mp4` (game camera, zoom 8). This take was filmed before the 2026-12-13 mesh fix, so the arm here is still the hollow, open plate shell. Key frames are in `gideon_sword_arm_audit_frames.jpg`.

## 1. Where the sword arm looks wrong

| Time (s) | Move | What reads wrong |
|---|---|---|
| 0.0–1.7, 5.3–8.3, 11.7–13.0, 15.0–15.7, 18.7–19.3, 23.0 | Idle, guard, walk | The upper arm is clamped to his ribs, and the forearm swings **out sideways** 70–90° from the body. The fist floats out beside his right hip, and the blade points up and **away** from the fight. The wrist is cocked, so the blade is not in line with the forearm. This is the "elbow tight to the chest, arm flaring out" look. |
| 2.3–3.3 | Oath combo | The cut is arm-only: torso and hips barely turn. At 3.0 the arm is flung out to his right at shoulder height with the elbow locked straight, and the blade shrinks to a stub. At 3.3 the fist snaps back to his chest. |
| 9.3–9.7 | Dawn Arc wind-up | The sword trails low behind him with a straight elbow. At 9.67 the forearm points straight at the camera, so the arm reads as a short stump with the fist under his chin. |
| 13.3–14.3 | Lance of Light | The throw wind-up is fine. At 14.33, after the release, the arm hangs straight down with the fist hooked and the blade pointing at the floor by his knee. That is a broken-wrist look. |
| 16.0–18.3 | Shield Charge | The sword arm hangs limp at his hip, with the blade pointing back and down along his leg, through all of the charge. |
| 20.0–22.7 | Last Rites | The sword is held upright in front of his face. The elbow is jammed into his chest under his chin, and the shoulder is shrugged up into the pauldron. |
| 24.7–28.3 | Final Judgement (kneel) | The upper arm is pinned to his side, and the forearm is vertical with the fist out to the side. At 28.0 the arm sticks straight out sideways like a signal. |
| AMSA's still | Any elbow bend | The lower edge of the upper-arm plate is cut flat on the inner elbow, leaving a gap with mail showing. |

## 2. Root causes

1. **Mesh (largely fixed today).** The hand-swap step deleted the whole connected arm. Only floating outer plates were left, so the forearm read thin, twisted and open. Still to verify on the restored mesh: the inner-elbow cut in AMSA's still. That is the couter or upper-plate edge where the deleted inner shell used to join. It needs a closed couter, with an inner gusset or mail that covers it at 90–130° of elbow bend.
2. **Guard pose built from the wrong rotation.** The rest and guard keys turn the upper arm **outward** (external rotation) with the elbow at the ribs, instead of bringing it **forward** (flexion). That throws the forearm sideways, which is the opposite of a real sword guard.
3. **Wrist used to aim the blade.** The hand bone's roll and sideways bend are keyed to point the blade, which breaks the forearm–blade line. This is likely made worse by the sword's grip axis being offset on the hand socket. It is the same family of fault as Ravus's first grip, where the blade sat about 95° off the forearm.
4. **Arm-only swings.** The cuts rotate the shoulder in place, with no hip or chest twist and a locked straight elbow at extension. Real cuts are driven from the hips and torso, and the elbow keeps a small bend.
5. **Shoulder shrug.** Raised poses (Last Rites, the Lance wind-up) lift the clavicle and pauldron into the neck instead of keeping the shoulder down.
6. **Dead hold in the charge and the lance recovery.** No ready pose is keyed for the sword arm, so it falls back to a hanging rest.

## 3. Fixes

**Blender (mesh and rig)**
- On the restored arm: close the couter and the upper-plate edge, and add an inner-elbow mail gusset weighted half to the upper arm and half to the forearm. Gate it at 0°, 90° and 130° of elbow bend from the game angles, front-left and front-right.
- Forearm twist: spread the roll over the twist bones (about 0 / 33 / 66 / 100% from elbow to wrist), so the vambrace turns as one round shell.
- Sword socket: re-seat the grip so the blade continues the forearm line when the wrist is neutral, and the fist closes round the grip.
- Shoulder: limit clavicle lift to about 15° in every clip. Raised arms come from the shoulder joint, not from a shrug.

**Animation (every sword-arm key)**
- **Guard, idle and walk** (match AMSA's reference picture): upper arm forward about 25–35° and out about 10–15°, elbow bent 90–100° **in front of** the hip, fist in front of the right hip or navel, blade 45–60° up and forward toward the foe, wrist neutral (within ±15°).
- **Cuts** (Oath, Dawn Arc): start each swing with a 30–45° hip and chest twist, and let the arm follow through an arc. Keep 10–20° of elbow bend at contact. Follow through across the body to the left hip, then recover to guard.
- **Dawn Arc wind-up:** the blade is cocked high behind the right shoulder, not dragged on the floor.
- **Lance recovery and Charge:** the sword is cocked and ready (high guard or blade back over the shoulder), never hanging.
- **Last Rites:** the elbow sits **forward** of the chest, not under the chin, with the fist at head height in front of the shoulder.
- **Judgement kneel:** the sword is planted point-down in front of him, or held at a forward guard. No arm stuck out sideways.
- Check every frame from the game angles (facing, front-left, front-right) for three rules: the wrist stays straight, the shoulder stays down, and the elbow stays in front of the torso line.

**Godot**
- Confirm the held-sword attachment uses the same socket offset as Blender. A different offset brings back the bent-wrist look in game.
- Gate this in the real game, with the hero visible, at zoom 8 and 12, plus an in-game close-up like AMSA's still.
