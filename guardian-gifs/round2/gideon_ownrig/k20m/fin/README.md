# Gideon k20 MOTION FINISHER (fin) — clips f6 (md5 7b032233; = f4 + a higher Dawn Arc end guard for the arc-light test), game WIP on tripo-rigs-gideon-motion

Coordinator rulings on k20n7, all applied on the fixed mesh (gideon_tripo.glb untouched, md5 88da5695):

1. **Last Rites** is a grab + shield bash, not a prayer: the shield stays on the idle carry in the chest frame (braced in front / at his side),
   drawn in on the wind-up and driven forward on the bash (0.768 s). Shield top vs helm bottom: n7 **+0.32 m** (over the head) -> f4 **-0.13 m** at its
   highest; least shield-helm distance 0.53 m (rule >= 0.08). Left hand never above crown-0.12 (0 frames).
2. **Idle = relaxed guard**: fist at the right hip (grip r+0.22 u-0.33 f+0.34 from the shoulder), elbow ~79 deg, blade up ~54 deg and OUT to his right
   (0.54/0.81/0.21), tip right of the head silhouette. On-screen blade length (share of true length) facing / FL / FR: n7 0.55/0.40/0.81 -> **0.82/0.47/0.98**.
   Wrist within 15/15/15. Walk/turn/run/block and every clip's start and end use the same pose, corrected key by key, so idle <-> walk <-> attacks blend
   without a pop (clip starts within ~5-10 deg of the idle blade).
3. **Left (shield) wrist** gated like the sword hand (lwg.py: roll<=30, flex<=40, dev<=25, snaps<=15/frame): n7 **790 bad frames** (roll up to 103) ->
   **0**. Fix: Viterbi elbow swivel about shoulder->hand (the hinge forearm turns with it) + soft clamp of the rest. Also the shield-top cap on Consecrate,
   Judgement and Oath (their raises went over the helm: +0.35/+0.30/+0.05 m -> -0.12/-0.13/-0.11 m).

## Gates (f4; n7 or older baseline in brackets)
| gate | result |
|---|---|
| right wrist (wg20) | wrist 0, snaps 0, lock 0, over 0, elbow>crown 0, rule 0, hum>90 2 [2], floor 76 (Consecrate's planted sword, by design) [76] |
| left wrist (lwg, NEW) | wrist 0, snaps 0 [790 / 0] |
| shield top above helm bottom (NEW) | Last Rites 0 [78 fr], Consecrate 0 [67], Judgement 0 [41], Oath 0 [16]; **Stagger 18 fr, +3.2 cm** (hit reaction, not changed) |
| shield-helm clearance >= 8 cm | 0 fails (min 0.30 m, stagger) |
| elb3 / elbow_gate | 0 bad frames / PASS |
| Dawn ribbon | 4.3 deg (limit 12) [3.1] |
| hclear | fist-helm min 21.4 cm, sword-helm min 15.4 cm (Consecrate 0.55 s, cock from the hip guard) [21.5 / 16.9], blade hidden 0 % |
| forearm volume (skin21) | min 84.4 % (elbow crease, as before) ; twist/wrist bands >= 98 % |
| caps | 265 frames over [n5 baseline 269]; top: Lance/Last Rites shoulder_back.r +32..39, Oath arm_in.r, Consecrate shoulder_raise.r +31 |
| pops (< 0.15) | worst 0.131 m Consecrate (foot), all < 0.15 |
| floor | 104 frames: Oath body 24 fr (-3.1 cm, lunge), Kneel shield 70 fr (-0.5 cm, planted), Riposte body 6 fr, Charge hit 4 fr; Consecrate's sword plant is the intended one |
| limb | LIMB_TOTAL 3352 (arm>trunk proximity at the rest pose f0 in every clip, same pattern as n5) |
| prop_gate | see below |
| in-game probe (bonedir + probecmp, 30 frames over every clip) | rests equal 30/30; blade max 2.7 deg / slot 7.3 cm at Oath 2.15 (fast frame between keys); shield up/face max 0.9/1.3 deg, slot.l 1.1 cm |

prop_gate crossings (f4): **shield>skirt_legs** Last Rites 1635 @f21, Oath 1109 @f130, Consecrate 273, Kneel 978 (n5: Kneel only) — the braced
shield brushes the thighs. A forward/up push (f5, not installed) cut them to 626 / 206 / 98 but added an Oath shield snap (16 deg/frame) and
straight-arm overreach, so it is left OPEN. Sword crossings in Oath/Consecrate/Riposte are as before (cut contact).

## Files
- `gideon_fin_idle_before_after.jpg` (n7 idle | f4 idle | f4 walk), `gideon_fin_lastrites_before_after.jpg`,
  `gideon_fin_shield_moves_before_after.jpg` (Judgement 0.68, Kneel 0.95, Consecrate 1.12: the worst left-wrist frames), `gideon_fin_oath_holds.jpg`.
  Columns: facing / front-left / front-right / close (turn +80, 0.75x). `stills/`: every still full size (before_n7_* = n7).

## What I saw (full size)
- Idle: facing reads as a relaxed guard, blade out to his right; FR a long clear diagonal; FL still short (0.47); at the close camera (turn +80)
  the blade points at the camera and reads as a stub — the turn +80 view and FL cannot both read with a blade out to his right.
- Last Rites: no shield arc; shield low in front, tilted back ~30 deg at 0.38 (the wrist clamp); at the bash (0.768) it is low, at the thighs.
  The SWORD arm at 0.768 is the source pose (pinned hit): raised with the blade level over the helm in FR (hclear 29 cm).
- Judgement / Consecrate: left arm no longer over the head; shield braced low in front. Kneel: unchanged look (shield planted at his side).
