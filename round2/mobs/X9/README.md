# X9 Possessed (ghost nun) -> mob `possessed` (x0.95, float)

Branch `tripo-mobs-x9` (DoH). Body `assets/characters/mobs/x9/x9_tripo.glb` (19,651 tris, 2 materials:
`x9` habit and `x9_inner` darker lining, both double-sided, no emissive, no animations), clips
`x9_clips.glb`: Float (3.0 s loop), Drift (1.6 s loop), Hit (0.6), Death (2.6), Touch (1.2, strike 0.5),
Shade (1.5, release 0.63). Tools: `tools/character_fit/rig_x9.py, clips_x9.py, gate_x9.py, gateb_x9.py`
(from MB7's legless-ghost set).

## Mesh fixes (raw audit)
- Loose hem shred (52 verts, 5.5 cm off) deleted; the other small islands are bound whole (eyes, hair
  wisps, collar bits).
- Thin hem strands thickened 3.5 mm along their normals below z 0.74 (eased in).
- Sleeves: cut free from the habit side below the armpit, so a raised arm lifts the sleeve
  instead of tearing the habit. Geodesic sleeve/habit weights. Back shell (2 mm, dark lining) on
  sleeves, hood/veil, collar, armpit band. Dark torso core under the neckline.
- Habit double-sided (reviewer flag: the hem undersides showed as holes in Death and Hit).

## Rig
Trunk (hips, spine, chest, neck, head), clavicle/arms to handslot, 8 hem spring chains x4
(`spring_robe_*`, HeroSprings kind robe). Caps: elbow 100, shoulder raise 115, forearm roll 45,
wrist 40/25/30, spine 25/20, hips 35/30, hem swing 45.

## Gate A (gateA/)
Red (see-through) 0.00 % in every view (both materials draw both faces, as the game does).
Stretch: trunk 4.5, head 3.1, hem 1.1, elbow 7.6, shoulder 11.4 at clavicle up 20 + side 90
(the armpit fold where the sleeve leaves the habit; no tear at the game camera). The sweep still
shows elbow 110 rows; the cap is now 100.

## Gate B (gateB/, closeups/)
| clip | cap fails | spikes | wrist snaps | hem max swing | lowest z | longest still |
|---|---|---|---|---|---|---|
| Float | 0 | 0 | 0 | 18 | -0.06 | 0 s |
| Drift | 0 | 0 | 0 | 19 | 0.00 | 0 s |
| Hit | 0 | 0 | 0 | 30 | -0.02 | 0 s |
| Death | 0 | 0 | 0 | 124 | -0.10 (tatter tips on the floor) | 0.10 s |
| Touch | 0 | 0 | 0 | 41 | -0.02 | 0.02 s |
| Shade | 0 | 0 | 0 | 31 | -0.04 | 0 s |
No feet (foot slide n/a), no held props (prop gate n/a). Loop seams 0.0 deg.
Hit: chest back, head whips, hands come in to the face. Shade: gather at the chest, then both hands
thrust forward with a lean. Touch: right claw cocked by the cheek, then a surge and a straight reach.
Death: recoil, sag, fold forward and sink (lift 0.45 because the game drops a dead float to y 0).

## Mesh audit (audit/)
Raw vs rigged: only the deleted shred is missing (41 cm2); arm coverage 100 % upper arm.
Magenta "holes" are gaps between the raised hands and the head and between tatters (real negative space).

## Review (one independent reviewer)
Flags and fixes:
- Hem undersides red in the Death end pose and the Hit hem flick -> habit double-sided (closeups/death_end_hit_hem_undersides.jpg).
- Forearm into the belly/face at elbow 110 (gate A) -> elbow cap 100; the Touch cock elbow went from 100 to 92. No clip reaches it.
Accepted minors: small red specks at the veil edge and hip slivers (gone now that both faces draw);
hand reads as a paddle edge-on at close-up; Death folds into a hunched heap with a domed veil rather
than a dissolve; the last ~0.8 s of Death is a slow sink with hem drift; light left-arm weight leak
into the hem (stretch 1.2, invisible); combo "grasp up" fingers through the veil (no clip uses it).

## Game wiring
`data/mob_models.json` possessed.tripo (and `tools/mob_tripo/entries/x9.json`): look_setting mob_look,
own_prefix own/, anims Idle/Idle_B/Idle_Combat -> Float, Walking_A/B/C + Running_A/B -> Drift,
Hit_A/Hit_B/Block_Hit -> Hit, Death_A/B -> Death, Spellcast_Shoot -> Shade,
Unarmed_Melee_Attack_Punch_A -> Touch; attacks {shade: own/Shade, touch: own/Touch};
ground walk 2.7, run 4.3, run_clip own/Drift.
