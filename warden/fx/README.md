# The Warden of the Pit: how his moves look (warden-fx)

> **Not complete: filming stopped on 2026-12-25 (~19:45Z) while AMSA plays ("no rendering").** The takes in
> this pack were all filmed before warden-fx's last colour review (a98b7d87), so on D3D12 they show the earlier
> colour handling. The post-review takes (fxb3, fxc3, fxa2, and the take-tree proof fxbnb) are queued for when
> filming is allowed again. The table below says what each file is and what replaces it.

Branch `warden-fx` of DepthsOfHell (scripts/combat/warden_fx.gd, class WardenFx). The fight
(warden_fight) calls these; his body (warden_body) and sounds (warden_audio) are other branches.
These takes play every look round a STAND-IN Warden (a skeleton scaled up, holding the Hall
keeper's mace), because his own body and clips haven't landed yet. Look at the effects, not at him.

All takes are at the game camera (zoom 8), on the calm first floor, except the Pit take.

## The rules they keep
- Darkness, weight and dull hellfire: soot, ash, iron, grit, and deep red to ember. Never white-hot,
  never clean holy light. Only Fallen Oath flashes white (Gideon's old parry tells coming back to him).
- Every effect starts at the part that casts it: the mace head, the grip in his right fist, the chain
  in his left fist, his visor, or the floor under the hero for what comes up out of the Pit.
- Real 3D: chains are real link meshes (the Pit's own link), cages are real bars, and the trophies
  are the beaten bosses' own weapon models.
- Rings use his colour (soot with an ember edge), never white outlines. Warnings are subtle, with no
  centre symbol on them.
- Nothing self-lit on a character: no light or glow sits on him or the hero. Unbound's visor flare is
  an attack's flash: dim ember, gone within 1 s.
- No occult, rune-like or religious shapes: cracks, chains, iron and ash only.

## The takes
All D3D12 takes are 1280x720 at 60 fps, Cinematic graphics, the game camera at zoom 8. Each has an OpenGL
fallback run of the same scenario (stills at each mark, in `opengl_fallback/`).

| File | Take | Renderer | What it shows | Status |
|---|---|---|---|---|
| `fx_c_unbound.*` | fxc2 (12-25) | D3D12 | phase 3 and Unbound: Crater, Sinking Step, Unbound, Snuff the Torches, Blood Tithe, Fallen Oath | before 7ed378b4 (Sinking Step's pool edge, the white tell's square halo) and a98b7d87; fxc3 replaces it |
| `fx_h_chain_close.*`, `chain_close/` | fxh2 (12-25) | D3D12 (+ `chain_close/opengl_fxh/`) | Chain Hook close-ups: the first link at his left fist, the dropped end slack on the floor | before a98b7d87 (chain colours unchanged by it) |
| `fx_p_in_the_pit.*` | fxp2 (12-25) | D3D12 | Dusk Quake on the Pit's split floor, the Pit Swallows | before the particle/fog fixes; fxp3 replaces it |
| `fx_a_always_on_and_p1.*` | fxa (12-24) | OpenGL | Burden, Unhallowed, Torches, Broken Oath, Dusk Quake, Pit Charge, Quake | OpenGL only; fxa2 (D3D12) replaces it |
| `burden_before_after/` | fxa2 partial (12-25) | D3D12 | Burden's ash on the hero, before 6b86315e lifted it | the "after" half comes with fxa2 |
| (none yet) | fxb3 | D3D12 | chains and phase 2: Binding Chain, Chain Hook, Shackles, Iron Rain, Flail Orbit, Ember Rise, Trophy Throw | to film |
| (none yet) | fxbnb | D3D12, take tree | Binding Chain and Chain Hook on next-build's shared fixes: the lane on my branch vs the shared fix vs OpenGL | to film |

## What to look at
Each move, in take order, and what it should show at zoom 8 (take in brackets).

**Always on, and phase 1** (fx_a)
- Burden: slow, heavy ash falling round him, with a faint dark haze on the floor marking its reach. On the hero,
  ash settles and a dark weight of shadow grows under his feet. Hollow Hunger (reworked 12-28, after the takes
  below): in pulses, about once every 1.4 s per hero while it drains, a stream of ember motes with short
  tails leaves the hero's chest and is pulled into Duskbinder's head. They have dark iron rims, with no light
  on the hero. The head then smoulders hotter as it feeds. (The takes still show the old smooth pink-to-blue
  thread, re-laid every 0.35 s so it looked always on. See `hunger/` for before and after stills.)
- Unhallowed: scorched ground, charred stone with embers in its cracks and low flames.
- Torches: a torch hanging on a chain from the dark, with a soft warm pool of light on the stone (no ring).
- Broken Oath: three swings, each path a heavy soot smear with an ember edge. The third is held up long, the
  head smouldering. Then the slam: a cracked floor with a dull ember seam, grit, dust and a dark shock ring.
- Dusk Quake: faint ember arcs where the rings will run, open at the ONE gap. Then the slam and the tremor rings.
- Pit Charge: a long lane in his colour. Sparks and grit where the head scrapes, and the tar furrow it leaves.
- Quake: a full ring, fast and low. A cast it catches snaps in a puff of soot. A hero it catches kicks up grit.

**Chains, and phase 2** (fx_b)
- Binding Chain: the chain swings free from his LEFT fist and a narrow dark line runs to the hero. Real links
  lash out, bite and hold him.
- Chain Hook: the hook thrown from his left fist hauls the hero in. Then the slow overhead's warning and the slam.
- Shackles: the floor cracks round the hero, a dull glow in the cracks. Four chains burst up from iron rings
  to his waist. They rattle and slacken, then shatter.
- Iron Rain: each cage's shadow grows on the floor while its chain comes down from the dark, shedding grit.
  The cages (real bars) drop, then shatter.
- Flail Orbit: Duskbinder spun on its chain round him. A faint soot-and-ember band where it sweeps, a heavy
  wake, sparks where it scrapes.
- Ember Rise: a crack opens along the line with dull hellfire rising in it. Then bursts come up through it,
  one after another (from below, not rain from above).
- Trophy Throw: each beaten boss's own weapon hurled from his right hand, landing with cracks, grit and sparks:
  - Behemoth's cleaver chops a hot gash toward the hero.
  - Verrier's sceptre lays its Edict, a ring of real chain round a dark iron-grey field.
  - Luvart's halo scythe circles the arena's edge with a tarnished ember wake.
  - Olivier's Balance stands as a giant scale, its pan tilting and flinging coins.

**Phase 3, and Unbound** (fx_c)
- Crater: a gravity well where the mace landed. The stone sinks dark, soot spirals in, the rim cracks hot,
  grit is dragged across the floor.
- Sinking Step: a dark pool opens at the hero's feet (its only warning). He sinks into his own shadow, then
  rises under the hero: the pool bursts and chains whip up.
- Unbound: his visor's ember slit flares (dim, gone within 1 s, nothing left on the helm). Then the floor drops
  a level: shake, falling grit and stones, dust rolling in.
- Snuff the Torches: three torches. Dark of the Pit sinks every other light. His black shadows creep over the
  floor to each torch. Two go out and are relit, and the room comes back.
- Blood Tithe: two chained souls on iron posts. A dark red stream runs from each soul's chest toward his chest,
  thinning and gone before it reaches him (never a red slab over him). Then one soul's chain breaks.
- Fallen Oath: before each of three swings, a WHITE flash on the mace head, Gideon's old parry tell. It is
  round, soft and about the head's own size, the only white he shows. Then the oath breaks: soot and embers
  off his chest, cracks round him, a dark shock ring.

**In the Pit** (fx_p)
- Dusk Quake on the Pit's split floor (the iron chains hanging there are WardenFx's chained islands).
- The Pit Swallows: the floor cracks and glows everywhere except the three islands, which rise on their chains.
  Everything else drops into the dark for its hold, soot bursting up, then comes back.

**Chain close-ups** (fx_h, chain_close/)
- The hook's first link at his left fist, at zoom 8 and full size.
- A chain held out, let go and taken back: the dropped end short and slack, lying on the floor (never through
  it), the mace still held up.

## Known, not WardenFx's
- **Smoulder after a slam, on Forward+ (shared `Effects.scorch` -> `GroundMarks.smoulder`).** `shaders/ground_mark.gdshader` kind 2
  sets its embers' `EMISSION` as a raw linear value (x2.5), and Forward+'s exposure multiplies it again. On D3D12 every slam's
  scorch glows as an orange-yellow disc for about 4 s; on OpenGL it is dark char with ember flecks. Every hot `Effects.scorch` in
  the game gets this, not only the Warden. It is fixed in the shared change (next-build fx_gain, fx-colour 8526da67's ground_mark). WardenFx's two scorch calls are left as they are.
- **Lasting scorch marks after a slam, on Forward+ (shared `Remains.scorch`).** They are an unshaded vertex-coloured
  material (`vertex_color_is_srgb` off, no fx_gain), so on D3D12 the dark burn shows as a pale olive-brown blob that
  stays for the whole take. On OpenGL it is dark. Its shared fix is the dx12-colours branch
  (`vertex_color_is_srgb` on Remains' marks); WardenFx gives Remains no colour of its own, so the two can't double up.
- The Pit floor's cream discs and PitLook's "drop" lava on Forward+ are wk_pit_fwdplus's. Shared Effects (light_flash and the
  particle shaders themselves) are left alone; WardenFx only scales the colours it hands them.

## Suggestions: floor indicators and graphics
These are suggestions for AMSA's "do something about the VFX and indicators on the floor". None of them
is built; each would be its own job.

**Renderers.** AMSA plays on DirectX 12 (Forward+). These takes are filmed on DirectX 12, with an
OpenGL fallback still of each move in `gl/`. OpenGL (Compatibility) is the project default and the
browser build. Options > Graphics "Cinematic" (the default, Forward+ only) already turns on SSAO,
SSIL, volumetric fog, a warm ambient tint and softer glow (data/render.json). So the ideas below build
on that, and anything Forward+-only needs an OpenGL fallback that looks like today.

### Floor indicators
1. **Warnings that belong to the floor (Forward+: `Decal`).** Today a warning is a flat quad laid
   over the stone. A Decal projects onto whatever is there (steps, rubble, the Pit's split floor), so
   it can't float or clip. On OpenGL the quad stays as it is.
   - Each boss's warnings can then be his own material: the Warden's are cracks opening in the stone
     with an ember seam (as Dusk Quake, Crater and Fallen Oath now do), Gideon's a gold wash.
   - You read the threat by its material, not by an outline.
2. **Time shown as fill, not as pulsing.** The fill grows from the centre (or along the lane) and
   reaches the edge as the blow lands. In its last ~0.15 s it deepens, never whitens. One rule for
   every boss means one thing for players to learn.
3. **A shape language.** Ring: step out. Ring with a gap: find the gap. Lane: sidestep. Pool under
   you: move now. Colour stays per boss, shape per kind of danger.
4. **Readable without being loud.** A thin dark contact ring under the hero (and each co-op
   teammate) keeps them readable in Dark of the Pit and busy rooms, so the warnings can stay subtle.
   The opt-in high-contrast pattern stays as the accessibility answer.

### Graphics (rough order of value for the cost)
- **One colour rule for every effect on Forward+ (in progress: next-build's `fx_gain`, fx-colour 8526da67).**
  The looks were made on OpenGL. On Forward+ an unlit colour is taken as linear light and lifted by the
  exposure, so dust, soot and floor marks came out pale and about 2.5x too bright, floating over the room.
  The shared fix turns colours linear and takes the exposure back in the shared shaders. Every module's own
  shaders should take `fx_gain` the same way. WardenFx does this by hand on story-systems and switches
  itself off where the shared shaders already do it. Soft particles (fx-colour) also stop dust puffs
  cutting a hard line where they meet the floor.
- **Local fog volumes (`FogVolume`, Forward+).** Cinematic's fog is one even haze. Volumes can make
  it thicker where it matters: Dark of the Pit as a volume that rolls in round the arena, the torches
  carving clear pockets in it (negative density), and tar steam over the furrows. Big mood gain for
  the Warden's darkness, no new art.
- **Anti-aliasing for thin metal.** Chain links, cage bars and the Iron Gate's bars shimmer at zoom
  8. MSAA 2x/4x (both renderers), or FSR2 / TAA on Forward+, is a settings change to try first.
- **GPU particles with floor collision (`GPUParticles3D` + `GPUParticlesCollisionHeightField3D`,
  Forward+).** Embers, grit and soot then land and settle on the stone instead of passing through it,
  and there can be more of them for less CPU. Keep today's CPU particles on OpenGL.
- **Heat haze.** A screen-reading refraction shader over the tar furrow, scorch, Ember Rise and the
  Pit's edge. It works on both renderers and sells "hellfire" without adding light.
- **Wet tar and blood** (SSR, Forward+): low roughness on the tar and blood pools only, so they mirror
  the torches.
- **Baked light (`LightmapGI`) only for the fixed places** (the Pit arena, the Hall). The dungeon
  rooms are generated, so they can't be baked; SSIL already gives them bounce light on Forward+.
- **Effekseer for impact bursts.** It is already in the project (the boss gems use it); the
  Warden's effects are Godot meshes and particles so they keep his colours on both renderers.
