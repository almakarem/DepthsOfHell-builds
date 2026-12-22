"""Records the Guardians' wordless voice (tools/voice/efforts.json: grunts,
pain, roar, breaths, death) through the ElevenLabs API in each Guardian's
own voice, and puts it in the game as assets/audio/vox_<guardian>_<kind>[_n].wav.

For every take it records `--candidates` versions into OUT/<guardian>/, keeps
the one whose sounding length sits best inside the kind's "seconds" (a take
that reads its stage direction aloud runs long and loses), then: the
Guardian's reshaping (data/voice_fx.json, as for its lines), silence cut
from both ends, a short fade, the kind's loudness, 44.1 kHz mono WAV. The
raw take it kept goes to tools/voice/raw/vox_<guardian>_<kind>_<n>.mp3.

    python3 tools/voice/gen_efforts.py OUT --dry-run
    python3 tools/voice/gen_efforts.py OUT --only=malakar [--kinds=grunt,roar] [--candidates=3]
    python3 tools/voice/gen_efforts.py OUT --only=malakar --redo=grunt   # record a kind again

No network by default: every request (ElevenLabs or any other) is refused
unless --allow-api is given; without it, a missing candidate stops the run
before anything is sent (record it with --allow-api, or copy it into OUT).

    python3 tools/voice/gen_efforts.py OUT --only=malakar --allow-api   # may call the API

Resumable: candidates already in OUT are not recorded again. The key:
ELEVENLABS_API_KEY, or none when a proxy adds it (ELEVENLABS_PROXY_KEY=1).
Needs ffmpeg (with rubberband) and numpy."""
import glob, json, os, subprocess, sys, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_voices, process_voices

ALLOW_API = "--allow-api" in sys.argv[1:]


def _no_network(*_a, **_k):
    raise SystemExit("gen_efforts: network request refused (no --allow-api); nothing was sent")


if not ALLOW_API:
    # Refuse ANY request from this process: the API helper, urllib and raw sockets.
    import socket, urllib.request
    gen_voices.request = _no_network
    urllib.request.urlopen = _no_network
    socket.create_connection = _no_network
    socket.socket.connect = _no_network
    socket.socket.connect_ex = _no_network

ROOT = gen_voices.ROOT
AUDIO = gen_voices.AUDIO
RAW = os.path.join(ROOT, "tools/voice/raw")
RATE = 44100
QUIET = 10 ** (-42 / 20)


def decode(path, chain=""):
    cmd = ["ffmpeg", "-v", "error", "-i", path]
    if chain:
        cmd += ["-af", chain]
    raw = subprocess.run(cmd + ["-ac", "1", "-ar", str(RATE), "-f", "f32le", "-"], check=True, capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32).astype(np.float64)


def sounding(x):
    """x without the silence at its ends (20 ms windows over -42 dBFS)."""
    w = int(RATE * 0.02)
    n = x.size // w
    if n == 0:
        return x[:0]
    env = np.sqrt(np.mean(x[:n * w].reshape(n, w) ** 2, axis=1))
    hot = np.nonzero(env > QUIET)[0]
    if hot.size == 0:
        return x[:0]
    return x[max(hot[0] - 1, 0) * w:(hot[-1] + 2) * w]


def fit(seconds, lo, hi):
    """0 inside the kind's length, else how far outside (seconds)."""
    return 0.0 if lo <= seconds <= hi else min(abs(seconds - lo), abs(seconds - hi))


def main():
    arg = gen_voices.arg
    out_dir = next((a for a in sys.argv[1:] if not a.startswith("--")), "")
    table = json.load(open(os.path.join(ROOT, "tools/voice/efforts.json"), encoding="utf-8"))
    cast = json.load(open(os.path.join(ROOT, "data/voice_cast.json"), encoding="utf-8"))
    only = [v for v in arg("only").split(",") if v]
    kinds = [v for v in arg("kinds").split(",") if v]
    redo = set(v for v in arg("redo").split(",") if v)
    cands = int(arg("candidates", "3"))
    jobs = []
    for g, own in table["guardians"].items():
        if only and g not in only:
            continue
        for kind, k in table["kinds"].items():
            if kinds and kind not in kinds:
                continue
            takes = own.get(kind, {}).get("takes", k["takes"])
            for i, text in enumerate(takes):
                jobs.append((g, kind, i + 1, len(takes), text, k))
    chars = sum(len(j[4]) for j in jobs) * cands
    print("%d takes, %d candidates each, %d characters" % (len(jobs), cands, chars))
    if arg("dry-run"):
        return
    if not out_dir:
        raise SystemExit("give an output folder")

    def voice_id(who, depth=0):
        val = str(cast["voices"].get(who, "")).strip()
        if val.startswith("=") and depth < 3:
            return voice_id(val[1:], depth + 1)
        return val if len(val) == 20 and val.isalnum() else ""

    fx = process_voices.fx_table()
    spent = 0
    for g, kind, n, of, text, k in jobs:
        vid = voice_id(g)
        if not vid:
            print("no voice for", g)
            continue
        folder = os.path.join(out_dir, g)
        os.makedirs(folder, exist_ok=True)
        for c in range(1, cands + 1):
            path = os.path.join(folder, "%s_%d_%d.mp3" % (kind, n, c))
            if os.path.exists(path) and kind not in redo:
                continue
            if not ALLOW_API:
                raise SystemExit("gen_efforts: %s is not on disk and recording it needs the API; "
                                 "refused (pass --allow-api to record). Nothing was sent." % path)
            audio = gen_voices.request("/v1/text-to-speech/%s?output_format=mp3_44100_128" % vid,
                                       {"text": text, "model_id": cast.get("model", "eleven_v3")}, accept="audio/mpeg")
            open(path, "wb").write(audio)
            spent += len(text)
        lo, hi = table["guardians"][g].get(kind, {}).get("seconds", k["seconds"])
        scored = []
        for path in sorted(glob.glob(os.path.join(folder, "%s_%d_*.mp3" % (kind, n)))):
            s = sounding(decode(path))
            level = np.sqrt(np.mean(s ** 2)) if s.size else 0.0
            # Inside the length wins; among those, the fuller (louder) take.
            scored.append((fit(s.size / RATE, lo, hi), -level, path, s.size / RATE))
        scored.sort()
        best = scored[0]
        name = "vox_%s_%s" % (g, kind) + ("" if of == 1 else "_%d" % n)
        raw = os.path.join(RAW, name + ".mp3")
        open(raw, "wb").write(open(best[2], "rb").read())
        f = fx.get(g, {})
        chain = "rubberband=pitch=%s:formant=%s" % (f.get("pitch", 1.0), f.get("formant", "preserved"))
        if f.get("chain"):
            chain += "," + f["chain"]
        x = sounding(decode(raw, chain))
        x = x[:int((hi + 0.5) * RATE)].copy()
        fade = min(int(0.06 * RATE), x.size // 4)
        if fade > 1:
            x[-fade:] *= np.linspace(1.0, 0.0, fade)
            x[:int(0.004 * RATE)] *= np.linspace(0.0, 1.0, int(0.004 * RATE))
        level = np.sqrt(np.mean(x ** 2)) if x.size else 0.0
        if level > 0:
            x *= 10 ** (float(k["level_db"]) / 20) / level
        peak = np.max(np.abs(x)) if x.size else 0.0
        if peak > 0.89:
            x = np.tanh(x / 0.89) * 0.89
        with wave.open(os.path.join(AUDIO, name + ".wav"), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(RATE)
            w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
        print("%-28s <- %-16s raw %.2f s%s, in game %.2f s  (others: %s)" % (
            name + ".wav", os.path.basename(best[2]), best[3], "" if best[0] == 0 else " OUTSIDE %.1f-%.1f" % (lo, hi), x.size / RATE,
            ", ".join("%.2f" % s[3] for s in scored[1:])))
    print("recorded %d characters" % spent)


if __name__ == "__main__":
    main()
