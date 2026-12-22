# Gideon: arena, wipes, drops and the after-fight talk (build spec)

The source for everything below is the Claude Doc story bible (https://claude.ai/artifact/F7XzHDfNfUMtGZwX252EaK), sections "Ser Gideon Prise, the secret boss", "Holy shards", "What Gideon tells Ajvar" and "Gideon's shadow". The GDoc "Depths of Hell" Story Bible tab has the same text. Quotes below are copied from the bible. Lines marked **(proposed)** are my fill-ins where the bible is silent. Build them as written, and AMSA sees them in the review.

Go-ahead: AMSA's coordinator said go on 2026-12-22 22:14Z, after AMSA asked "did you create his arena fight?" and then "increase the effort of all our agents to extra, and fire more agents". Nothing merges without AMSA's yes.

## Who does what

- **"Polish combat, menus and intro art" (PC, parallel workers at xhigh effort):**
  1. the arena;
  2. the two fight-2 wipes;
  3. the drops;
  4. the story wiring: the door, the real mobs.json entries, the death rule, the talk hookup and the flags. Only the PC reaches the game repo.
- **"Finish Guardian attack effects" (cloud):**
  - this spec;
  - the after-fight talk script and its George voice takes (eleven_v3), pushed to builds `claude/project-thread-kseous` under `audio_req/gideon_talk_voice*` and copied to `/mnt/project-files/vfx/gideon/arena/voice/`;
  - the close-up check of every result;
  - the posts to AMSA.

## 1. The arena: the Field of Two Weeks

Bible: "the battlefield where they fought, rebuilt from Ajvar's memory: grey grass, broken banners, a low red sky." The door "with 6 ... opens into the Field of Two Weeks".

Fight 2 look (bible): "Gold and white light cutting through pale green-grey fog, the ground heaped with the fallen."

- **Ground:** an open field of grey grass and churned earth, with no tiles. A low red sky is overhead. At the 38° game camera you mostly see the ground, so show the sky as a red glow at the field's edges, through the fog and on the grass, plus the sky colour in the lighting.
- **Edges:**
  - The field fades into fog. No hard walls show: the collision ring sits inside the fog, so the border reads as fog, not a room.
  - The rest of the edge is the broken palisade and the heaps of the fallen.
  - The door you came through stands at one side as a free-standing stone frame with the gold sun sigil.
- **Props:** model these in Blender from AMSA's G-P sheet (`G props.png`; PC concept-art\, builds guardian-gifs concept-new/2026-12-09/):
  - broken war banner (pole snapped, torn white banner with a faded gold sun);
  - heap of the fallen (empty dented armour, shields, helmets, snapped spears; no bodies, no blood);
  - grave swords (three swords point-down in a mound);
  - broken palisade (sharpened stakes, some snapped, rope lashing);
  - wayside prayer stone (carved sun, a kneeling step).
- **Layout:**
  - Keep the middle clear and large enough for Ground the Storm's "three far points", the Final Judgement shield-shadow, Rapture throws and Thunder Step.
  - Put the prayer stone near where he kneels for the prayer transition.
  - Banners and grave swords sit around the edge as landmarks, so the player keeps their bearings in fog.
  - Props must not block his weapon throws or the safe shadows. Collision stays at the edge, with only small blockers in the play space, if any.
- **Fight 1 vs fight 2:**
  - Fight 1: grey grass under the low red sky, a dim and still mood.
  - The prayer: rain starts (the transition already has rain) and stays for fight 2.
  - Fight 2: pale green-grey fog rolls in, with gold and white light cutting through. The holy-rain puddles keep working on grass, so their decals must read on grass, not just tiles.
- **Rules:**
  - No self-lit characters; the light comes from the scene.
  - Effects are hidden by real geometry, and everything must read at zoom 8.
  - Telegraphs keep their soft amber edge, so check them on the grey grass too.
- **Music and ambience:** keep his current tracks. Add wind on grass in fight 1 and rain in fight 2.

## 2. Fight-2 wipes (bible text, then the rules to build)

### Ground the Storm (wipe, about 60%)
Bible: "he drives hammer, spear and sword into the floor at three far points and they start charging while he fights with the shield alone. Pull all three out before they fire together (in co-op split up, solo it's a race). If any one is still in the floor, the storm kills everyone."
- **Start:** it fires once, at the first time his HP crosses about 60% of bar 2.
- **The three weapons:**
  - They land at three far points, spread around the field, never in a line he can guard.
  - Each grows a rising lightning column plus a ground ring, so its charge state reads at z8.
  - A shared visible countdown runs: the columns brighten and the ring closes. Suggested 15 s solo; tune by a play test of a solo run at normal skill (proposed).
- **Pulling a weapon:** hold interact (about 1 s, proposed) at the weapon. Getting hit while pulling cancels it. A pulled weapon flies back to his hand (it reuses the recall effect).
- **Meanwhile:** he fights with the shield alone (bash, charge and block) and harasses the pull target.
- **Outcome:**
  - All three pulled: he gets his weapons back and the fight goes on.
  - Any weapon still in the floor at zero: the storm kills everyone, whatever their level, HP, shields or revives. It works like Final Judgement.
- **Co-op:** any player can pull.

### The Unbroken Prayer (wipe, about 30%)
Bible: "replaces Martyr's Prayer. He kneels and prays for a long count, healing as he prays. Break it by staggering him with his own returning hammer, or by dealing enough damage while his shield is away. If the prayer ends, Heaven answers and the whole party dies."
- **Start:** it fires once, at about 30%.
- **The prayer:**
  - He kneels, heals steadily, and the sigil (the current Unbroken Prayer visual) shows a break meter plus a count.
  - Suggested count 12 s and heal about 8% of the bar over it (proposed).
- **Two ways to break it:**
  - **Hammer:** before kneeling he throws the hammer so it sticks in the floor, and it returns during the prayer. Make that true. Standing in its return path and dodging late makes it hit him (the existing self-stagger rule), which breaks the prayer at once.
  - **Shield away:** he plants or throws the shield away from his body for the prayer, so damage lands. Enough damage fills the break meter and breaks it. Suggested 6% of the bar in damage (proposed). While the shield is in his hand, the old "parries every attack" rule still applies.
- **Outcome:**
  - Broken: stagger, then a big damage window.
  - Count ends: Heaven answers and the whole party dies. Use the same kill rule and a clear white-gold "answer" effect from the sky.

## 3. Drops

Bible: "Drops: Dawnbreaker (sword) and the boss gem Sun Sigil (a short window where you parry everything)."
- **Dawnbreaker:**
  - Gideon's own greatsword (his model, cleaned up as a player item). It is the sword in fight 1. In fight 2 he holds the holy sword, so if they differ, Dawnbreaker is the fight-1 blade.
  - Holy damage. Its special is Dawn Arc, the ground crescent from his kit, sized for the player (proposed).
  - Build it the way Olivier's Balance and the Sceptre of Rule were built: model, item data, in-hand, on the floor, in the bag, plus its own heavy or special animation and VFX.
  - His fight can come early (6 shards are possible by Circle 2-3), so the item level scales with the player's level or circle at the drop.
- **Sun Sigil (boss gem):**
  - Drop-only and low-rate, from him only, like the other 10 boss gems, and never sold.
  - On use, for a short window, every incoming hit is parried and opens a riposte. Suggested 1.2 s window and about 30 s cooldown; tune against Iron Gate and Compound Interest (proposed).
  - Needs its own icon and use effect: a gold sun flash at the player's chest, not a glow on the body.
- **Rule:** both drop after fight 2, whether he is spared or finished.

## 4. Story wiring (PC)

- **Door:** GideonDoor with 6 shards loads the Field of Two Weeks scene, instead of sealing the door's own room.
- **Mob list:** the real `data/mobs.json` entries for gideon and gideon_hoh, instead of data/test_mobs/*.json. This includes the shouts that are already recorded.
- **Death rule:** decided here as the safer default. AMSA can flip it.
  - Bible: "Dying anywhere restarts from the very beginning of the first fight, every time."
  - Use the game's normal death: wake in the Hall with the King's death line, and the door stays open on its floor. The next entry always starts fight 1.
  - This matches the door's note text. Fix the code, which currently respawns fight 1 in place, and keep both behind one setting so AMSA can switch to the in-place restart.
- **After the fight:** the talk below runs, then the choice: "Spare him" or "Finish it".
  - Spare: set the `gideon_spared` flag and add Humanity. He walks off into the fog; per the bible he goes to the Pit to face his shadow, and the Whole Knight comes later. Not built now; only the flag.
  - Finish: set the `gideon_finished` flag and add Blood. He dies on the approved line.
  - Both: set `gideon_beaten`, needed by the good endings.
  - Gideon is never a Hall NPC.
  - Remove the two old narrator lines if the voiced talk replaces them.
- **Talitha check:** if the save has played Talitha's floor, where Gideon finds and protects her, swap in talk line S4b for S4a. Use whatever flag her floor sets, or add one.

## 5. After-fight talk (Gideon voiced, George JBFqnCBsd6RMkjVDRZzb, eleven_v3)

The final text and the audio are in `voice/` next to this file, with `gideon_talk_voice.json` in the same format as audio_req/gideon_voice.json.
