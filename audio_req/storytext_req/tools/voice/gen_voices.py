"""Records the game's voice lines through the ElevenLabs API: every line of
data/voice_script.json that has no assets/audio/voice_<id>.mp3 yet, in the
voice data/voice_cast.json names (looked up by name in the account's
library). Resumable: a line already recorded is skipped.

    python3 tools/voice/gen_voices.py --dry-run            # what it would record, and the characters
    python3 tools/voice/gen_voices.py --only=king,nyx      # some voices
    python3 tools/voice/gen_voices.py --ids=verrier_storm_1,verrier_oathbreakers
    python3 tools/voice/gen_voices.py --budget=20000       # stop past this many characters
    python3 tools/voice/gen_voices.py --redo=king_x        # record these again

The key: ELEVENLABS_API_KEY, or none when a proxy adds it (ELEVENLABS_PROXY_KEY=1).
Then: python3 tools/voice/voice_script.py (marks them recorded and maps
their text), and Godot re-imports."""
import json, os, sys, time, urllib.request, urllib.error
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import process_voices

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
API = "https://api.elevenlabs.io"
AUDIO = os.path.join(ROOT, "assets/audio")


def arg(name, default=""):
    for a in sys.argv[1:]:
        if a.startswith("--%s=" % name):
            return a.split("=", 1)[1]
        if a == "--" + name:
            return "1"
    return default


def request(path, body=None, accept="application/json"):
    headers = {"Accept": accept}
    if body is not None:
        headers["Content-Type"] = "application/json"
    key = os.environ.get("ELEVENLABS_API_KEY", "")
    if key and not os.environ.get("ELEVENLABS_PROXY_KEY"):
        headers["xi-api-key"] = key
    req = urllib.request.Request(API + path, data=json.dumps(body).encode() if body is not None else None, headers=headers)
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:300]
            if e.code in (429, 500, 502, 503) and attempt < 3:
                time.sleep(4 * (attempt + 1))
                continue
            raise SystemExit("ElevenLabs said %d on %s: %s" % (e.code, path, msg))
        except urllib.error.URLError:
            if attempt < 3:
                time.sleep(4 * (attempt + 1))
                continue
            raise


def main():
    script = json.load(open(os.path.join(ROOT, "data/voice_script.json"), encoding="utf-8"))["lines"]
    cast = json.load(open(os.path.join(ROOT, "data/voice_cast.json"), encoding="utf-8"))
    only = [v for v in arg("only").split(",") if v]
    ids = [v for v in arg("ids").split(",") if v]
    redo = set(v for v in arg("redo").split(",") if v)
    budget = int(arg("budget", "0") or 0)
    todo = []
    for e in script:
        path = os.path.join(AUDIO, "voice_%s.mp3" % e["id"])
        if only and e["voice"] not in only:
            continue
        if ids and e["id"] not in ids:
            continue
        if os.path.exists(path) and e["id"] not in redo:
            continue
        todo.append(e)
    chars = sum(len(e["say"]) for e in todo)
    print("%d lines, %d characters" % (len(todo), chars))
    if arg("dry-run"):
        for e in todo:
            print("  %-34s %-12s %s" % (e["id"], e["voice"], e["say"][:70]))
        return
    lib = json.loads(request("/v1/voices"))
    by_name = {v["name"].strip().lower(): v["voice_id"] for v in lib.get("voices", [])}

    def voice_id(who, depth=0):
        # An id, "=other" (that character's voice) or a stock voice's name.
        val = str(cast["voices"].get(who, "")).strip()
        if val.startswith("=") and depth < 3:
            return voice_id(val[1:], depth + 1)
        if len(val) == 20 and val.isalnum():
            return val
        return by_name.get(val.lower(), "")

    missing = sorted({e["voice"] for e in todo if not voice_id(e["voice"])})
    if missing:
        print("No voice yet for (their lines are skipped): " + ", ".join(missing))
    fx = process_voices.fx_table()
    spent = 0
    for e in todo:
        vid = voice_id(e["voice"])
        if not vid:
            continue
        if budget and spent + len(e["say"]) > budget:
            print("budget reached")
            break
        audio = request("/v1/text-to-speech/%s?output_format=mp3_44100_128" % vid,
                        {"text": e["say"], "model_id": cast.get("model", "eleven_v3")}, accept="audio/mpeg")
        if e["voice"] in fx:
            # A Guardian: the raw take is kept, the game gets it reshaped.
            open(os.path.join(ROOT, "tools/voice/raw", e["id"] + ".mp3"), "wb").write(audio)
            process_voices.process(e["id"], e["voice"])
        else:
            open(os.path.join(AUDIO, "voice_%s.mp3" % e["id"]), "wb").write(audio)
        spent += len(e["say"])
        print("  ok %-34s (%d chars so far)" % (e["id"], spent))


if __name__ == "__main__":
    main()
