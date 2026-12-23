# inf_themes round 2: no old bodies in Infinite's Third and Fourth Circle looks

Game camera, 1920x1080, the default looks (Hero, Mob and Guardian look all New), a run matched to 4-1
(Threat 29, level 16), stepping into a fresh segment of each look (dev console `infinite event look <floor>`,
screenshot scenario `inf_theme --bodies`, which also prints every character body in the scene).

- inf_v2_3-1_sleet_fields.jpg, inf_v2_3-4_confessionals.jpg, inf_v2_4-2_hoarders_vaults.jpg,
  inf_v2_4-3_wasters_market.jpg, inf_v2_4-5_counting_rooms.jpg: every body in each scene (59 to 78 per shot)
  is a new one: the hero is the new Ajvar, every mob wears its Tripo body (look floor = the segment's floor).
- inf_v2_3-1_bones_before_top_after_bottom.jpg: the round-headed figures in round 1's stills (top) were not
  mobs or the hero. They were the dungeon's "bones" floor props: a KayKit skeleton meant to lie in a death
  pose, but its body has no such clips, so it stood up in its rest pose. On the new look that prop is now a small
  one of AMSA's bone heaps (bottom). The fix is in the shared prop code, so story floors get it too.

Deep starts: a run from a Third or Fourth Circle save now starts in 3-1's or 4-1's look (then on in story order).
Branch infinite-c34 (DepthsOfHell).
