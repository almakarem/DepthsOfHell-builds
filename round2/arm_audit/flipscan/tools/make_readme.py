"""make_readme.py -- write pub/flipscan/README.md (table + by-eye verdicts) and copy the per-Guardian tables.

  python make_readme.py
"""
import glob
import json
import os
import shutil

W = "E:/flipscan_work"
PUB = W + "/pub/flipscan"
RAW = "https://raw.githubusercontent.com/almakarem/DepthsOfHell-builds/guardian-gifs/round2/arm_audit/flipscan"
GIDS = ("abbess aria bell_ringer cerberus evelyn evelyn_judged gideon gideon_hoh gorger inquisitor isaac lazarus "
        "lazarus_chained lilith lucia malakar olivier ravus").split()
ARMFIX = {"evelyn", "evelyn_judged", "gideon_hoh", "ravus", "lucia", "inquisitor"}

# by-eye verdicts from the every-frame strips (game camera 38 deg, z8, native px, plus a close-up)
V = {
    "abbess|hook_r_f053-054": ("NO", "crozier twirl: turns over smoothly in 3 frames (36/frame), reads as a fast spin"),
    "bell_ringer|death_r_f005-005": ("SUBTLE", "bell tips about 50 deg in one frame as the death starts (handslot key only, the hand does not move), then keeps swinging"),
    "bell_ringer|lash_l_f032-032": ("NO", "empty L hand flung up, continuous"),
    "cerberus|death_r_f051-051": ("YES", "R front leg folds from standing (flex 105) to tucked (flex 33) in ONE frame (paw 147, fore 144) and stays: a pop in the collapse"),
    "cerberus|land_l_f003-003": ("NO", "33 deg paw settle at the landing (not viewed alone; same step as R)"),
    "cerberus|land_r_f003-003": ("NO", "33 deg paw settle at the landing"),
    "cerberus|lap_l_f024-024": ("SUBTLE", "paw lifts and curls on the last 2 frames of the 26-frame burst gallop (fore 50); tiny at game scale"),
    "cerberus|lap_r_f025-025": ("SUBTLE", "paw curls up on the last frame (paw 53); tiny at game scale"),
    "cerberus|maul_l_f013-014": ("NO", "paw raised for the swipe, continuous"),
    "cerberus|pounce_l_f065-065": ("NO", "paws plant on the landing, smooth"),
    "cerberus|pounce_r_f065-065": ("NO", "paws plant on the landing, smooth"),
    "cerberus|run_l_f034-036": ("SUBTLE", "2-frame paw curl (pads up) at the loop end, there and back (paw 77, reverts in 2): arm_a's known Cerberus minor"),
    "cerberus|run_r_f005-005": ("SUBTLE", "the lifted, curled paw lands flat in one frame (paw 66, paw only); tiny at game scale"),
    "cerberus|run_r_f036-036": ("SUBTLE", "same loop-end paw curl as run L (not viewed alone)"),
    "cerberus|rush_l_f036-038": ("SUBTLE", "2-frame paw curl at the loop end (paw 92, reverts in 2), same as run"),
    "cerberus|rush_r_f005-005": ("SUBTLE", "same paw landing snap as run R f5 (not viewed alone)"),
    "cerberus|rush_r_f038-038": ("SUBTLE", "same loop-end paw curl as rush L (not viewed alone)"),
    "evelyn|combo_r_f049-050": ("YES", "sword jumps to her right side and up at the face and back (hand 122, fore 94, prop 102, az 163), inside the strike; the known armfix item"),
    "evelyn|combo_r_f081-081": ("NO", "continuous fast swing (hand 47)"),
    "evelyn_judged|verdict_r_f065-065": ("YES", "one-frame snap into the plant (fore 69, hand 49) that stays: the known whip into the plant"),
    "evelyn_judged|twohand_r_f104-104": ("NO", "the same plant spread over about 3 frames (fore 48); reads natural"),
    "gideon|kneel_l_f051-051": ("NO", "shield turns over as he kneels, continuous (fore 34)"),
    "gideon|shieldwall_bash_r_f060-060": ("NO", "quick sword raise that settles (upper 33)"),
    "gideon|stagger_r_f048-048": ("SUBTLE", "hitch, not a branch flip: the straight sword arm (flex 18) moves 18/frame, stalls on f47 (3), jumps 46 on f48, stalls on f49 (1): the sword goes from out-left to down in one frame"),
    "gideon|vigil_l_f042-043": ("NO", "shield arm; the shield barely moves on screen"),
    "gideon_hoh|shieldthrow_r_f039-040": ("NO", "empty R arm counter-swing during the throw (fore 53), natural"),
    "gideon_hoh|swordcombo_r_f019-021": ("YES", "blade jumps from long down-left to hidden to up-right in one frame (upper 128 at f20)"),
    "gideon_hoh|swordcombo_r_f033-037": ("YES", "inside the strike: the arm rolls and the blade pops every frame (165 at f37)"),
    "gideon_hoh|swordcombo_r_f053-058": ("YES", "blade direction changes every frame (hand 156 at f57)"),
    "gideon_hoh|swordcombo_r_f067-074": ("YES", "blade flicks f72-74 (upper 169 at f72)"),
    "gideon_hoh|swordcombo_r_f090-092": ("NO", "smooth fast overhead wind-up (fore 49)"),
    "gideon_hoh|swordcombo_r_f122-123": ("YES", "the arm rolls dark and the sword jumps horizontal for one frame and back (upper 157, reverts in 1)"),
    "gideon_hoh|swordcombo_r_f138-151": ("YES", "blade length and direction jitter for about 8 frames: a roll spin (upper 124 at f148)"),
    "gorger|chop_l_f006-006": ("SUBTLE", "one-frame ham tip on f6 (tips in toward the belly, back on f7): arm_a's known L lead-in, inside the crossfade"),
    "gorger|club_l_f007-007": ("SUBTLE", "same one-frame ham tip on f6"),
    "gorger|devour_l_f006-006": ("SUBTLE", "shared L lead-in: the same one-frame ham tip"),
    "gorger|feast_l_f006-006": ("SUBTLE", "shared L lead-in: the same one-frame ham tip"),
    "gorger|rats_l_f006-006": ("SUBTLE", "shared L lead-in: the same one-frame ham tip"),
    "gorger|retch_l_f006-006": ("SUBTLE", "shared L lead-in: the same one-frame ham tip"),
    "gorger|roar_l_f006-006": ("SUBTLE", "shared L lead-in: the same one-frame ham tip"),
    "gorger|forks_l_f091-092": ("NO", "meat arm flung out sideways, continuous (hand 58)"),
    "gorger|roar_r_f001-001": ("SUBTLE", "cleaver tips about 45 deg inward on f1 and back on f2 (clip start; the crossfade likely hides it)"),
    "inquisitor|roar_r_f002-002": ("SUBTLE", "one-frame wrist flip on f1: hand 30 there (f1) and 30 back (f2); the hammer jumps toward the camera for one frame (clip start; likely under the crossfade)"),
    "inquisitor|shackle_l_f084-087": ("NO", "shackle hand lifts steadily (prop 38)"),
    "lazarus|chop_r_f038-040": ("NO", "continuous fast chop: overhead, out left, down-left, at the leg (hand 91; the elbow extends 120 to 5)"),
    "lazarus|emerge_l_f068-073": ("NO", "shield turns from edge-on to flat over 5 frames, smooth (50/frame)"),
    "lazarus|graves_l_f048-049": ("NO", "shield arm raised fast, continuous (52)"),
    "lazarus_chained|emerge_l_f068-073": ("NO", "same clip data as lazarus emerge: smooth shield turn"),
    "lucia|dive_r_f044-045": ("NO", "fast swing that settles (hand 52)"),
    "malakar|block_l_f003-003": ("NO", "L hand comes from the hip to the haft (straight arm, hand 66): a fast grab"),
    "malakar|block_r_f003-004": ("NO", "axe brought across the body, continuous"),
    "malakar|chop_l_f014-015": ("NO", "smooth axe raise"),
    "malakar|march_l_f053-053": ("NO", "L hand regrips the haft during the chop, continuous"),
    "malakar|march_r_f052-053": ("NO", "overhead chop: the axe goes from overhead to the floor in 2 frames, one direction (hand 69)"),
    "malakar|sweep_l_f050-050": ("NO", "axe sweeps left, down, right: continuous"),
    "ravus|cuts_r_f038-039": ("SUBTLE", "the sabre rolls about 160 deg about its own line (hand 102, prop line only 24): the curve and knuckle-bow flip side, then come back"),
}


def evs(e):
    r = "" if e["revert"] is None else " rev%d" % e["revert"]
    span = "f%d" % e["f0"] if e["f0"] == e["f1"] else "f%d-%d" % (e["f0"], e["f1"])
    return "%s %s %s %.0f@f%d%s%s" % (span, e["cls"], e["bone"], e["step"], e["f"], r, " IN" if e["inwin"] else "")


def main():
    jobs = {}
    for g in GIDS:
        p = W + "/jobs_final/%s_jobs.json" % g
        if os.path.exists(p):
            for j in json.load(open(p)):
                jobs.setdefault((g, j["clip"], j["arm"]), []).append(j)
    used = set()
    summ, det = [], []
    for g in GIDS:
        d = json.load(open(W + "/out/%s_flips.json" % g))
        os.makedirs(PUB + "/" + g, exist_ok=True)
        shutil.copy(W + "/out/%s_flips.txt" % g, PUB + "/%s/%s_flips.txt" % (g, g))
        rows = [r for r in d["rows"] if r["n_flag"]]
        nev = sum(len(r["events"]) for r in rows)
        cls = {}
        for r in rows:
            for e in r["events"]:
                cls[e["cls"]] = cls.get(e["cls"], 0) + 1
        vs = []
        for r in rows:
            short = r["clip"][len(g) + 1:] if r["clip"].startswith(g + "_") else r["clip"]
            for j in jobs.get((g, r["clip"], r["arm"]), []):
                k = "%s|%s" % (g, j["tag"])
                used.add(k)
                vs.append(V[k][0])
            evtxt = "; ".join(evs(e) for e in r["events"])
            strips = []
            for j in jobs.get((g, r["clip"], r["arm"]), []):
                k = "%s|%s" % (g, j["tag"])
                strips.append("[%s](%s/%s/%s_%s.jpg) **%s**: %s" % (j["tag"].split("_")[-1], RAW, g, g, j["tag"], V[k][0], V[k][1]))
            det.append("| %s | %s | %s | %d | %s | %s |" % (g, short, r["arm"].upper(), r["n_flag"], evtxt, "<br>".join(strips)))
        nyes = vs.count("YES")
        nsub = vs.count("SUBTLE")
        summ.append("| %s | %s | %d | %d | %s | %d | %d | %s |" % (
            g, "yes" if g in ARMFIX else "", len(rows), nev, ", ".join("%s %d" % (c, n) for c, n in sorted(cls.items())) or "-",
            nyes, nsub, "[table](%s/%s/%s_flips.txt)" % (RAW, g, g)))
    miss = set(V) - used
    assert not miss, miss
    head = open(W + "/tools/readme_head.md", encoding="utf-8").read()
    out = [head, "", "## Per Guardian", "",
           "| Guardian | arm-fix worker | flagged clip-arms | events | classes | strips YES | strips SUBTLE | full table |",
           "|---|---|---|---|---|---|---|---|"] + summ + [
           "", "## Every flagged clip and arm", "",
           "Events: frames, class, bone with the largest step, degrees@jump frame, frames to revert, IN = inside a strike window. "
           "Strips: every 60 fps frame around the event (rows: game camera x2, side 45 deg x2, close-up); verdict by eye.", "",
           "| Guardian | clip | arm | flagged frames | events | strips (by-eye verdict) |", "|---|---|---|---|---|---|"] + det
    open(PUB + "/README.md", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
    print("README", len(det), "rows;", len(used), "strips")


if __name__ == "__main__":
    main()
