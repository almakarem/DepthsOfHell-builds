# Malakar: his chains in real 3D (branch malakar-chains3d)

AMSA approved Malakar's VFX and asked for the 2D chain effect to be made 3D. All three of his chain
effects are now solid 3D chains. Base: tripo-rigs bf0848c (his approved VFX). "Before" is that approved look
(takes fin3_f1z8 / fin3_f7z12 from the approved round, same seed and move order); "after" is this branch.

## What changed

Every chain is now real interlocked links: an oval link of round wire (an ArrayMesh, 756 vertices), each
link turned 90 degrees from the last, drawn as one MultiMesh per chain. The links are lit by the room like
any prop (dark iron, metallic 0.45, rough scale patches) and the heat glows in the metal itself: an emissive
ember gradient in the link material (white-hot rose to crimson to deep blood, a flicker running along the
chain, the dark scale glowing less). Opaque and depth-tested, so walls and bodies hide them. No light is
added and nothing lights his body. They cast shadows.

| move | before | after |
|---|---|---|
| chains | flat burning streaks along the floor (Effekseer cards) over a tiny stock chain | a heavy chain of 0.5 m links lying on the floor, flat and upright in turn, driven out from its start in 0.14 s and slammed down white-hot, glowing crimson through the linger, cooling to dark blood and burning away in patches over its last 0.45 s. The Effekseer effect keeps only its dark scorch line, low fire licks (smaller), slam sparks, embers and smoke; its two flat "hot iron"/"slam flash" streaks are gone, and so is the stock chain under it |
| shackle | a camera-facing ribbon with link pattern and a flat manacle sprite | real links from his left hand (re-read every frame) along the same slack-then-taut path to the hero, a solid iron manacle ring tumbling on its end in flight and lying round the hero once caught, a loop of real links bound round their waist, white-hot as it binds; the Effekseer projectile keeps only its sparks and smoke (its flat iron/ring/glow sprites are gone); the stock dark chain thrown with it is left out |
| lash | a camera-facing ribbon with link pattern | real links from his left hand (re-read every frame) along the same whip curve, hotter towards the tip as it cracks across, dulling as it is pulled back; the thin hot streak its tip cuts through the air is kept |

Same paths, anchors, timing and colours as before. No gameplay change: mobs.json untouched; damage,
areas and timing are FirstGuardian's and unchanged. Fallback kept: with MALAKAR_FX=0 or in the Classic
look the stock chains and cracks are drawn (tested). His effects still use their own random numbers.

## Tests
vfx_malakar adds: chains / lash / shackle links are 3D meshes (an ArrayMesh with depth on every axis, not
a quad), lit (not unshaded) and opaque, each link turned a quarter from the last, as many as the path is
long and a link's pitch apart; the floor chain lies on the floor and burns out at its end; the lash and
shackle start at his left hand; the manacle is a solid ring; no Light3D added, body not self-lit.

## Seen in game (judged by eye from the game camera)
- Floor 1 zoom 8 and floor 7 zoom 12: the chains move and the lash read as solid metal chains (oval links and
  their interlock clear at both zooms, flat and upright links in turn on the floor, shadows, hidden by walls
  and crates).
- Round 1 -> 2: the white-hot was too pale, so the hot blend and the glow were lowered; the stock dark chain
  still thrown with the shackle was left out.
- Review fix (round 3, shackle only; Fable: the shackle read as a thick red-hot serrated bar, its bind loop as
  an orange blob, its manacle as a red disc):
  - the shackle's links now match the lash's (size, wire, the same slight twist) and run cooler, so the dark
    iron shows between them and the holes and the 90-degree turn read; on a short throw it is fewer links at
    full pitch (never compressed);
  - the links bound round the hero are their own thinner, smaller, cooler links: a ring of links at zoom 8;
  - the manacle is a thinner open iron ring, cooler, rocking in flight with its hole towards the camera;
  - new takes with the hero 4.5 m away show the flight and the manacle (`clips/malakar_shackle_far_*`);
  - the chains are shown through their whole 8 s linger to the burn-out (`clips/malakar_chains_burnout_*`;
    in the fight takes he dies ~3 s after the chains and the game stops the scene, so these are chains-only
    takes with the hero's blows filling the time).
- Minors: the slam's white-hot reads copper-orange for ~0.3 s before settling to crimson (accepted).

## Files
- `clips/malakar_{lash,shackle,chains}_{f1z8,f7z12}.mp4`: before | after side by side, with sound (shackle: the review fix).
- `clips/malakar_shackle_far_{f1z8,f7z12}.mp4`: after, the hero 4.5 m away.
- `clips/malakar_chains_burnout_{f1z8,f7z12}.mp4`: after, the chains through the whole linger to the burn-out.
- `malakar_chains3d_phone.mp4` (16 MB): these three moves, before then after, both zooms, then the far shackle (both zooms) and the chains' burn-out, with sound.
- `stills/`: before | after at set times after each move starts (both zooms; shackle +0.80/+1.0 are the review fix, the older shackle +1.0 still is round 2), after-only close-ups, the far shackle and the burn-out sheets.

Game commits: malakar-chains3d 6ce686e (3D chains), bde3513 (shackle review fix; vfx_malakar, vfx, cast_fx, first_guardian: ALL TESTS PASSED, no SCRIPT ERROR / Parse Error). Full tests (20 groups: the 15 base, vfx_evelyn, vfx_evjudged,
wall_debris, vfx_lilith, vfx_malakar): ALL TESTS PASSED, 578 checks, no SCRIPT ERROR / Parse Error.
