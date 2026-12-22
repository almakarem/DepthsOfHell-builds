"""The story systems' spoken lines (data/story_systems.json and the few
lines written in scripts/story/*.gd), for tools/voice/voice_script.py.

Ids (assets/audio/voice_<id>.mp3):
  story_prologue_<n>          the prologue cutscene, in order
  story_interlude_<id>_<n>    Ruth's scenes on earth, each in order
  mem_<scene>_<n>             memory rooms
  journal_<page id>           torn pages, read by Ajvar (screens.show_journal)
  journal_ledger_<n>          the Lost Ledger pages (1-based), in the Merchant's voice
  ending_<id>_<n>             ending panels (1-based, as endings.gd asks)
  ending_<id>_epilogue        the family epilogue; ending_<id>_epilogue_alone the other
  keeper_<k>_<n>, _done       keeper chain steps; keeper_story_<chain>_<n> their endings
  merchant_quest_<id>, _done  the Merchant's quests; merchant_slip his slip
  prince_<id>_kneel           a Prince kneeling with his gift
  mercy_<guardian|default>    a Guardian begging
  unwept_<n>                  an unwept soul's last memory
  resident_<id>               Hall residents' greetings
  hollow_line                 the Hollow's question
  talitha_*, gideon_door_*    Talitha's thread and Gideon's door
  code_<file>_<n>             other lines written in scripts/story/*.gd
  quest_<keeper>_<step>_<n>   the talk before a keeper step (data/quest_talk.json);
                              quest_<keeper>_<step>_ask<k>_<n> its ask options' lines
  quest_merchant_<id>_<n>     the same before a Merchant errand (and _ask<k>_<n>)
  chatter_<keeper>_<n>        a keeper's general talk (quest_talk.json chatter)
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# story_systems speakers -> data/voice_cast.json voices. The story's narrator
# is the prologue narrator, not the King.
VOICE = {"player": "ajvar", "narrator": "narrator", "merchant": "merchant", "nyx": "nyx", "kara": "kara",
         "solomon": "solomon", "morgrim": "morgrim", "warden": "warden", "ruth": "ruth", "talitha": "talitha",
         "gideon": "gideon", "hinge": "hinge", "lucifer": "lucifer", "madeleine": "madeleine",
         # Ruth's scenes on earth (interludes): her captor, her parents, the maid.
         "vane": "vane", "wren": "wren", "tobias": "tobias", "agnes": "agnes", "priest": "priest",
         "hireling": "hireling", "guard": "vane_guard"}

# Code lines whose speaker is "narrator" but whose words belong to someone.
CODE_OVERRIDE = {"gideon_door.gd": "gideon"}


def _code_lines():
    """{"speaker": "x", ..., "text": "..."} and dialog.bark("x", "...", "Name")
    literals in scripts/story/*.gd (no format strings)."""
    found = []
    d = os.path.join(ROOT, "scripts/story")
    pat_dict = re.compile(r'\{"speaker":\s*"(\w+)"(?:,\s*"name":\s*"[^"]*")?,\s*"text":\s*"((?:[^"\\]|\\.)*)"\}')
    pat_bark = re.compile(r'dialog\.bark\("(\w+)",\s*"((?:[^"\\]|\\.)*)"')
    for f in sorted(os.listdir(d)):
        if not f.endswith(".gd"):
            continue
        src = open(os.path.join(d, f), encoding="utf-8").read()
        n = 0
        for m in list(pat_dict.finditer(src)) + list(pat_bark.finditer(src)):
            sp, text = m.group(1), m.group(2).replace('\\"', '"')
            if "%" in text or "{" in text:
                continue
            voice = CODE_OVERRIDE.get(f) if sp == "narrator" and f in CODE_OVERRIDE else VOICE.get(sp)
            found.append(("code_%s_%d" % (f[:-3], n), voice, text))
            n += 1
    return found


def story_systems_lines(add, say_of):
    ss = json.load(open(os.path.join(ROOT, "data/story_systems.json"), encoding="utf-8"))

    def speaker_lines(prefix, arr, src):
        for i, l in enumerate(arr):
            add("%s_%d" % (prefix, i), VOICE.get(l.get("speaker", "narrator")), l["text"], src)

    # Prologue: every lines step, in order.
    n = 0
    for shot in ss.get("prologue", {}).get("shots", []):
        for step in shot.get("steps", []):
            for l in step.get("lines", []) if isinstance(step, dict) else []:
                add("story_prologue_%d" % n, VOICE.get(l.get("speaker", "narrator")), l["text"], "story_prologue")
                n += 1
    # Ruth's scenes on earth: each scene's lines, in order.
    for e in ss.get("interludes", {}).get("list", []):
        n = 0
        for shot in e.get("shots", []):
            for step in shot.get("steps", []):
                for l in step.get("lines", []):
                    add("story_interlude_%s_%d" % (e["id"], n), VOICE.get(l.get("speaker", "narrator")), l["text"], "interludes")
                    n += 1
    for scene, m in ss.get("memory_scenes", {}).items():
        if scene.startswith("_"):
            continue
        i = 0
        for b in m.get("beats", []):
            for l in b.get("lines", []):
                voice = VOICE.get(l.get("speaker", "player"))
                if scene == "hinge_last" and l["text"].strip('"') == "Welcome back.":
                    voice = "lucifer"
                add("mem_%s_%d" % (scene, i), voice, l["text"], "memories")
                i += 1
    for pid, p in ss.get("page_texts", {}).items():
        if not pid.startswith("_"):
            add("journal_" + pid, "ajvar", p.get("text", ""), "pages")
    for i, t in enumerate(ss.get("merchant", {}).get("ledger_text", [])):
        add("journal_ledger_%d" % (i + 1), "merchant", t, "ledger")
    for eid, e in ss.get("endings", {}).get("list", {}).items():
        for i, t in enumerate(e.get("panels", [])):
            add("ending_%s_%d" % (eid, i + 1), "narrator", t, "endings")
        if e.get("epilogue_family"):
            add("ending_%s_epilogue" % eid, "narrator", e["epilogue_family"], "endings")
        if e.get("epilogue_alone"):
            add("ending_%s_epilogue_alone" % eid, "narrator", e["epilogue_alone"], "endings")
    for k, kv in ss.get("keepers", {}).items():
        if not isinstance(kv, dict):
            continue
        for i, st in enumerate(kv.get("steps", [])):
            if st.get("text"):
                add("keeper_%s_%d" % (k, i), VOICE.get(k, k), st["text"], "keepers")
            if st.get("done"):
                add("keeper_%s_%d_done" % (k, i), VOICE.get(k, k), st["done"], "keepers")
    for chain, arr in ss.get("keeper_stories", {}).items():
        speaker_lines("keeper_story_" + chain, arr, "keepers")
    mq = ss.get("merchant", {})
    for q in mq.get("quests", []):
        add("merchant_quest_" + q["id"], "merchant", q.get("text", ""), "merchant_quests")
        if q.get("done"):
            add("merchant_quest_%s_done" % q["id"], "merchant", q["done"], "merchant_quests")
    if mq.get("slip_line"):
        add("merchant_slip", "merchant", mq["slip_line"], "merchant_quests")
    for pid, p in ss.get("princes", {}).items():
        if isinstance(p, dict) and p.get("kneel"):
            add("prince_%s_kneel" % pid, pid, p["kneel"], "princes")
    for g, t in ss.get("guardian_mercy", {}).get("lines", {}).items():
        add("mercy_" + g, "mercy_guardian" if g == "default" else g, t, "mercy")
    for i, t in enumerate(ss.get("unwept", {}).get("memories", [])):
        add("unwept_%d" % i, "unwept_%d" % i, t, "unwept")
    for rid, r in ss.get("residents", {}).items():
        if isinstance(r, dict) and r.get("text"):
            add("resident_" + rid, "madeleine" if rid == "madeleine" else "resident_" + rid, r["text"], "residents")
    if ss.get("hollow", {}).get("line"):
        add("hollow_line", "hollow", ss["hollow"]["line"], "hollow")
    t = ss.get("talitha", {})
    tl = t.get("lines", {})
    for k in ["g2", "meeting"]:
        if tl.get(k):
            add("talitha_" + k, "talitha", tl[k], "talitha")
    if t.get("floor_lines", {}).get("gideon_stops"):
        add("talitha_gideon_stops", "gideon", t["floor_lines"]["gideon_stops"], "talitha")
    speaker_lines("talitha_gideon", t.get("gideon_lines", []), "talitha")
    speaker_lines("talitha_unmask", t.get("unmask_lines", []), "talitha")
    # The last memory's "Welcome back." is Lucifer's real voice (Story Bible), and
    # so is the welcome at the end of the prologue (prologue.gd plays it).
    add("story_welcome_lucifer", "lucifer", "Welcome back, Ajvar.", "story_prologue")
    # Nyx taking the first unwept token (keeper_chains.gd formats the count).
    add("keeper_nyx_token_1", "nyx", "A token. Someone at last remembers this one. I will weep for them.", "keepers")
    for id_, voice, text in _code_lines():
        add(id_, voice, text, "story_code")
    # The talk before each keeper step and Merchant errand (data/quest_talk.json).
    qt_path = os.path.join(ROOT, "data/quest_talk.json")
    if os.path.exists(qt_path):
        qt = json.load(open(qt_path, encoding="utf-8"))

        def convo(prefix, c):
            for n, l in enumerate(c.get("talk", [])):
                add("%s_%d" % (prefix, n), VOICE.get(l.get("speaker", "narrator")), l["text"], "quest_talk")
            for k, a in enumerate(c.get("ask", [])):
                for n, l in enumerate(a.get("lines", [])):
                    add("%s_ask%d_%d" % (prefix, k, n), VOICE.get(l.get("speaker", "narrator")), l["text"], "quest_talk")
        for k, steps in qt.get("keepers", {}).items():
            for i, c in enumerate(steps):
                convo("quest_%s_%d" % (k, i), c)
        for qid, c in qt.get("merchant", {}).items():
            convo("quest_merchant_" + qid, c)
        for k, pool in qt.get("chatter", {}).items():
            for n, t in enumerate(pool):
                add("chatter_%s_%d" % (k, n), VOICE.get(k, k), t, "quest_talk")
