# table.py old.json new.json : markdown blade-angle tables (every frame)
import sys, json
O, N = (json.load(open(p)) for p in sys.argv[1:3])
def rng(rows, k, f="%.0f"): return (f + "..." + f) % (min(r[k] for r in rows), max(r[k] for r in rows))
print("| clip | frames | blade above level (deg) old -> new | tip above hand (m) new | heading vs facing (deg, + across to his left) new | frames below level / trailing, new | elbow (deg bend) old -> new | upper arm fwd: of his facing / of his turned chest (deg) new | fist above hips (m) new | wrist max new |")
print("|---|---|---|---|---|---|---|---|---|---|")
for c in ["idle", "walk", "run", "dash", "hit", "roar"]:
    o, n = O[c], N[c]
    below = sum(1 for r in n if r["ang"] < 0); trail = sum(1 for r in n if r["along"] < 0)
    print("| %s | %d | %s -> **%s** | %s | %s | %d / %d | %s -> %s | %s | %s | %.0f |" % (
        c, len(n), rng(o, "ang"), rng(n, "ang"), rng(n, "tip_dz", "%.2f"), rng(n, "head"), below, trail,
        rng(o, "elbow"), rng(n, "elbow"), rng(n, "ua_root") + " / " + rng(n, "ua_fwd"), "%.2f...%.2f" % (min(r["hand_z"] - r["hip_z"] for r in n), max(r["hand_z"] - r["hip_z"] for r in n)),
        max(r["wrist"] for r in n)))
print()
print("Left (free) arm, rest clips: elbow bend and hand from the shoulder (m, chest frame)")
print("| clip | elbow old -> new | hand forward old -> new | hand out to his left old -> new |")
print("|---|---|---|---|")
for c in ["idle", "walk", "run", "hit"]:
    o, n = O[c], N[c]
    print("| %s | %s -> %s | %s -> %s | %s -> %s |" % (c, rng(o, "l_elbow"), rng(n, "l_elbow"), rng(o, "l_fwd", "%.2f"), rng(n, "l_fwd", "%.2f"), rng(o, "l_out", "%.2f"), rng(n, "l_out", "%.2f")))
print()
print("Attack starts / ends and the death's start (blade above level, deg; heading)")
print("| clip | first frame old -> new | last frame old -> new | whole clip min new |")
print("|---|---|---|---|")
for c in ["cuts", "phase", "wanted", "nooses", "mist", "wail", "gallows", "count", "death"]:
    o, n = O[c], N[c]
    print("| %s | %.0f -> %.0f (head %.0f) | %.0f -> %.0f (head %.0f) | %.0f |" % (c, o[0]["ang"], n[0]["ang"], n[0]["head"], o[-1]["ang"], n[-1]["ang"], n[-1]["head"], min(r["ang"] for r in n)))
