"""Makes the music in tools/music_prompts.json with the ElevenLabs music API.
Resumable: a track already in OUT is skipped.

    python3 tools/gen_music.py OUT [--only music_circle_4,music_talitha]

The key: ELEVENLABS_API_KEY, or none when a proxy adds it (ELEVENLABS_PROXY_KEY=1).
Then loop them like the November tracks (crossfade, Vorbis) into assets/audio."""
import json, os, sys, time, urllib.request, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
API = "https://api.elevenlabs.io/v1/music?output_format=mp3_44100_128"


def main():
    out = sys.argv[1]
    only = []
    for a in sys.argv[2:]:
        if a.startswith("--only="):
            only = a.split("=", 1)[1].split(",")
    os.makedirs(out, exist_ok=True)
    tracks = json.load(open(os.path.join(HERE, "music_prompts.json"), encoding="utf-8"))["tracks"]
    for t in tracks:
        if only and t["id"] not in only:
            continue
        path = os.path.join(out, t["id"] + ".mp3")
        if os.path.exists(path):
            continue
        body = {"prompt": t["prompt"], "music_length_ms": int(t["seconds"] * 1000), "model_id": "music_v1", "force_instrumental": True}
        headers = {"Content-Type": "application/json", "Accept": "audio/mpeg"}
        key = os.environ.get("ELEVENLABS_API_KEY", "")
        if key and not os.environ.get("ELEVENLABS_PROXY_KEY"):
            headers["xi-api-key"] = key
        req = urllib.request.Request(API, data=json.dumps(body).encode(), headers=headers)
        for attempt in range(4):
            try:
                with urllib.request.urlopen(req, timeout=600) as r:
                    open(path, "wb").write(r.read())
                print("ok", t["id"])
                break
            except urllib.error.HTTPError as e:
                msg = e.read().decode(errors="replace")[:300]
                if e.code in (429, 500, 502, 503) and attempt < 3:
                    time.sleep(8 * (attempt + 1))
                    continue
                raise SystemExit("ElevenLabs said %d: %s" % (e.code, msg))


if __name__ == "__main__":
    main()
