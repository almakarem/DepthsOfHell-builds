import sys, json
for t in sys.argv[2:]:
    d = json.load(open(sys.argv[1] + "/metric_%s.json" % t))
    out = []
    for c, rows in d.items():
        bl = [r["gl_r_free"] + r["gr_l_free"] for r in rows]
        pk = max(max(r["poke_l"], r["poke_r"]) for r in rows); pr = sum(r["pokerows_l"] + r["pokerows_r"] for r in rows)
        out.append("%s blade mean %.0f max %d | poke max %.1f cm rows %d" % (c, sum(bl) / len(bl), max(bl), pk, pr))
    print(t, " || ".join(out))
