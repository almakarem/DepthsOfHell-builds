"""Builds data/voice_script.json: every line the game speaks, who says it
and the id of its recording (assets/audio/voice_<id>.mp3), from
data/story.json, data/mobs.json and the few lines that live in code.

    python3 tools/voice/voice_script.py

Each entry: id, voice (whose voice: ajvar, king, narrator, merchant, nyx,
kara, solomon, morgrim, behemoth, verrier, luvart, madeleine or a Guardian
id), text (as the game shows it, {name}/{count} unfilled) and say (what
the recording says: the blanks rephrased). Lines already recorded keep
the ids they were recorded under. Also rewrites data/voice_lines.json
(text -> voice id) for every line whose file exists."""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
J = lambda p: json.load(open(os.path.join(ROOT, p), encoding="utf-8"))
story, mobs = J("data/story.json"), J("data/mobs.json")
old_map = J("data/voice_lines.json").get("lines", {})
AUDIO = os.path.join(ROOT, "assets/audio")

SPEAKER_VOICE = {"player": "ajvar", "narrator": "king", "merchant": "merchant", "nyx": "nyx", "kara": "kara",
                 "solomon": "solomon", "morgrim": "morgrim", "behemoth": "behemoth", "verrier": "verrier",
                 "luvart": "luvart", "madeleine": "madeleine", "warden": "warden", "olivier": "olivier",
                 "ruth": "ruth", "talitha": "talitha", "gideon": "gideon", "hinge": "hinge", "lucifer": "lucifer"}
CONTEXT_SPEAKER = {"wake": "narrator", "healing": "nyx", "bank": "kara", "codex": "solomon", "forge": "morgrim",
                   "shop": "merchant", "warden": "warden", "behemoth": "behemoth", "verrier": "verrier", "luvart": "luvart"}
GUARDIANS = list(mobs["minibosses"].keys())

# Lines that live in code (scripts/enemies/verrier.gd), not in data.
CODE_LINES = [
    ("verrier_defy_0", "verrier", "Non serviam."),
    ("verrier_defy_1", "verrier", "I kneel to no law. Not even mine."),
    ("verrier_defy_2", "verrier", "I said no to the Throne itself."),
    ("verrier_rune", "verrier", "Your defiance is mine. A little more, and it judges you."),
    ("verrier_judgement", "verrier", "Judgement."),
    ("verrier_storm_0", "verrier", "Let the storm testify."),
    ("verrier_storm_1", "verrier", "The sky obeys me. You will too."),
    ("verrier_storm_2", "verrier", "Kneel to the storm, then."),
    ("verrier_souls_live", "verrier", "You let the last ones live? Then they serve me. Take them."),
    ("verrier_oathbreakers", "verrier", "Oathbreakers. Go on, then. Disobey."),
]

out, seen = [], {}
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from story_voice import story_systems_lines


def say_of(text):
    s = text
    s = re.sub(r"\b\w(?: \w\b){2,}", lambda m: m.group(0).replace(" ", ""), s)  # "H e l l" -> "Hell" (not "It's a")
    s = s.replace(". . .", "...").replace(" ... ?", "...?")
    s = re.sub(r"^\{count\} times", "So many times", s)
    s = s.replace("{count}", "so many")
    s = re.sub(r",\s*\{name\}(?=[.!?,])", "", s)       # "..., {name}." -> "..."
    s = re.sub(r"^\{name\},\s*", "", s)                 # "{name}, ..." -> "..."
    s = re.sub(r"(?<=[.!?] )\{name\},\s*", "", s)
    s = s.replace("{name}", "Ajvar")
    return s[0].upper() + s[1:] if s else s


def add(id_, voice, text, source):
    text = str(text)
    if not re.search(r"\w", text) or voice is None:  # "..." says nothing
        return
    key = text.strip()
    if key in seen:
        return
    rec = old_map.get(key, "")
    vid = rec[len("voice_"):] if rec else id_
    seen[key] = vid
    out.append({"id": vid, "voice": voice, "text": text, "say": say_of(text), "source": source})


def lines(name, arr, default_speaker="narrator", prefix=None):
    for i, l in enumerate(arr):
        if isinstance(l, str):
            add("%s_%d" % (prefix or name, i), "narrator" if name == "prologue" else SPEAKER_VOICE.get(default_speaker), l, name)
        else:
            sp = l.get("speaker", default_speaker)
            add("%s_%d" % (prefix or name, i), SPEAKER_VOICE.get(sp), l["text"], name)


lines("prologue", story["prologue"])
lines("welcome", story["welcome"])
for k in ["merchant_intro", "merchant_again"]:
    lines(k, story[k])
lines("merchant_shop", story["merchant_shop"], "merchant")
lines("after_journal", story["after_journal"], "player")
for b in ["behemoth", "verrier", "luvart", "olivier"]:
    for i, l in enumerate(story[b + "_intro"]):
        sp = l["speaker"]
        add(("player_%s_intro_%d" if sp == "player" else "%s_intro_%d") % ((b, i) if sp == "player" else (sp, i)), SPEAKER_VOICE[sp], l["text"], b + "_intro")
    if isinstance(story.get(b + "_again"), str):
        add(b + "_again", b, story[b + "_again"], b + "_again")
    lines(b + "_defeat", story[b + "_defeat"], b)
lines("madeleine_free", story["madeleine_free"], "madeleine")
for keeper, arr in story["hub"]["intro"].items():
    lines("hub_%s_intro" % keeper, arr, CONTEXT_SPEAKER[keeper])
for keeper, arr in story["hub"]["greetings"].items():
    for i, t in enumerate(arr):
        add("hub_%s_greet_%d" % (keeper, i), SPEAKER_VOICE[CONTEXT_SPEAKER[keeper]], t, "hub_greetings")
for r in story["after_death"]["rules"]:
    ctx = r.get("context", "")
    if ctx == "guardian":
        g = next((g for g in sorted(GUARDIANS, key=len, reverse=True) if r["id"].startswith(g + "_")), None)
        voice = g  # guardian_any_* lines are said by whichever Guardian: left to babble
    else:
        voice = SPEAKER_VOICE.get(CONTEXT_SPEAKER.get(ctx, "narrator"))
    if "lines" in r:
        for i, l in enumerate(r["lines"]):
            sp = l.get("speaker")
            lid = l["voice_line"][len("voice_"):] if l.get("voice_line") else "death_%s_%d" % (r["id"], i)
            add(lid, SPEAKER_VOICE.get(sp) if sp else voice, l["text"], "after_death")
    else:
        sp = r.get("speaker")
        rid = r["voice_line"][len("voice_"):] if r.get("voice_line") else "death_" + r["id"]
        add(rid, SPEAKER_VOICE.get(sp) if sp else voice, r["text"], "after_death")
for g, v in mobs["minibosses"].items():
    if v.get("bark"):
        add("%s_bark" % g, g, v["bark"], "minibosses")
V, L = mobs["bosses"]["verrier"], mobs["bosses"]["luvart"]
for i, t in enumerate(V["phase_lines"]):
    add("verrier_phase_%d" % i, "verrier", t, "verrier")
for k, e in V["edicts"].items():
    add("verrier_edict_" + k, "verrier", e.get("line", e.get("name", "")), "verrier")
for k, o in V.get("orders", {}).items():
    line = o.get("line", o.get("name", ""))
    add("verrier_order_" + k, "verrier", line, "verrier")
    add("verrier_order_%s_good" % k, "verrier", line + " Good.", "verrier")
for i, t in enumerate(L["phase_lines"]):
    add("luvart_phase_%d" % i, "luvart", t, "luvart")
for k, arr in L["lines"].items():
    for i, t in enumerate(arr):
        add("luvart_%s_%d" % (k, i), "luvart", t, "luvart")
for b, t in mobs["cursed_altar"]["cursed_boss"]["bark"].items():
    add(b + "_cursed", b if b in SPEAKER_VOICE.values() else b, t, "cursed_altar")
for id_, voice, t in CODE_LINES:
    add(id_, voice, t, "code")

# Ajvar reads the journals and torn pages aloud (AMSA 2026-11-27).
for k, j in story.get("journals", {}).items():
    add("journal_" + k, "ajvar", j.get("text", ""), "journals")

story_systems_lines(add, say_of)

# What a Guardian calls out as it starts a move (mobs.json "shouts": the
# game says voice_<id>_shout_<move>_<n>, Enemy._shout). Not lines of dialog:
# they keep their own ids whatever else shares their words.
shouts = []
for g, v in mobs["minibosses"].items():
    for key, arr in v.get("shouts", {}).items():
        short = key[len(g) + 1:] if key.startswith(g + "_") else key
        for i, t in enumerate(arr):
            shouts.append({"id": "%s_shout_%s_%d" % (g, short, i), "voice": g, "text": t, "say": say_of(t), "source": "shouts"})
out += shouts

# Fight shouts with no text in the game (recorded from the voice prompts).
have = {f[len("voice_"):-4] for f in os.listdir(AUDIO) if f.startswith("voice_") and f.endswith(".mp3")}
for e in out:
    e["recorded"] = e["id"] in have

json.dump({"_comment": "Every spoken line (tools/voice/voice_script.py builds it; edit the data, then rerun). id -> assets/audio/voice_<id>.mp3; voice = whose voice (data/voice_cast.json); text = as shown; say = what the recording says.",
           "lines": out}, open(os.path.join(ROOT, "data/voice_script.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
m = {e["text"].strip(): "voice_" + e["id"] for e in out if e["recorded"] and e["source"] != "shouts"}
vl = J("data/voice_lines.json")
vl["lines"] = m
json.dump(vl, open(os.path.join(ROOT, "data/voice_lines.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
from collections import Counter
c = Counter(e["voice"] for e in out)
r = Counter(e["voice"] for e in out if e["recorded"])
for v, n in c.most_common():
    print("%-16s %3d lines, %3d recorded" % (v, n, r[v]))
print("total", len(out), "recorded", sum(r.values()), "chars to record", sum(len(e["say"]) for e in out if not e["recorded"]))
