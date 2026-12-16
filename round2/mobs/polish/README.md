# tripo-mobs polish (worker mob_polish, branch tripo-mobs-polish)

There is one commit per item, so each can be passed on its own:

| Item | Commit | Folder |
|---|---|---|
| MB10 imp tail ring | 2710dff6 | mb10_tail/ |
| X8 mired_soul Rise dark square | 12478c36 | x8_rise/ |
| X6 flagellant Classic hood | 05853813 (+ eca4caec `--moblook` shot flag) | x6_hood/ |
| Ghost darkening (gloom, rain_wraith, possessed) | 80acad7c | ghosts/ |

All shots are at z8 under game light (no key light). Tests `--only=guardian_tripo,mob_models,own_clips_only,first_circle,second_circle_mobs,third_circle_mobs,tripo_ghost,variety` report ALL TESTS PASSED, with 0 SCRIPT ERROR, 0 Parse Error and 0 "couldn't resolve track". The bone probe ran clean for mired_soul and imp; no clip changed.
