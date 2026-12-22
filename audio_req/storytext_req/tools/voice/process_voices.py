"""Reshapes the Guardians' lines from their shared voices (data/voice_fx.json):
each raw take in tools/voice/raw/<id>.mp3 becomes assets/audio/voice_<id>.mp3
with its Guardian's pitch, formant and filters (ffmpeg with rubberband).

    python3 tools/voice/process_voices.py            # every raw take
    python3 tools/voice/process_voices.py lazarus    # one Guardian's lines"""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW = os.path.join(ROOT, "tools/voice/raw")
AUDIO = os.path.join(ROOT, "assets/audio")


def fx_table():
    return json.load(open(os.path.join(ROOT, "data/voice_fx.json"), encoding="utf-8"))["voices"]


def process(line_id: str, voice: str) -> bool:
    fx = fx_table().get(voice)
    src = os.path.join(RAW, line_id + ".mp3")
    if not fx or not os.path.exists(src):
        return False
    chain = "rubberband=pitch=%s:formant=%s" % (fx.get("pitch", 1.0), fx.get("formant", "preserved"))
    if fx.get("chain"):
        chain += "," + fx["chain"]
    chain += ",loudnorm=I=-19:TP=-2:LRA=11"
    out = os.path.join(AUDIO, "voice_%s.mp3" % line_id)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-af", chain, "-ar", "44100", "-ac", "1",
                    "-c:a", "libmp3lame", "-b:a", "128k", out], check=True)
    return True


def main():
    script = json.load(open(os.path.join(ROOT, "data/voice_script.json"), encoding="utf-8"))["lines"]
    only = sys.argv[1:]
    n = 0
    for e in script:
        if e["voice"] in fx_table() and (not only or e["voice"] in only):
            n += process(e["id"], e["voice"])
    print("processed", n)


if __name__ == "__main__":
    main()
