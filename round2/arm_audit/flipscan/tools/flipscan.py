"""flipscan.py -- WORLD-space IK-branch flip scan (read-only), every Guardian clip, both arms, every 60 fps frame.

  python flipscan.py GID [GID ...] [--root WT] [--out DIR] [--clips a,b]

Per frame, in the chest's frame (Cerberus fleg chain: the 'front' bone), so a body turn does not count:
  upper  world rotation step of upperarm.<s>            (Cerberus: fleg.<s>)
  fore   world rotation step of lowerarm.<s>            (fleg_fore.<s>)
  hand   world rotation step of hand.<s>                (fleg_paw.<s>)
  prop   angle step of the prop line handslot.<s> +Y    (held hands only, while the slot is shown; Cerberus: none)
  pole   step of the elbow pole (unit offset of the elbow from the shoulder-wrist line), at flex > 30 on both frames
  az     step of the elbow az (k19 elb3_rule idea: the forearm's direction about the upper arm, from joint positions),
         flex > 30 on both frames
  pole and az are FLAGGED only at 60 < flex < 150 on both frames (well defined there); at 30-60 they are info only.
Steps are scaled to one 60 fps frame. FK = arm_a's Rig (handoff/tools/arm_audit/arm_audit.py).
FLAG: a frame whose step on any of upper/fore/hand/prop/pole/az is > 45, or > 30 outside the strike windows
(arm_a / snaps2: [hit-0.20, hit+0.10], [whoosh|swish-0.10, +0.10]).
Flagged frames of one arm are grouped into EVENTS (gap <= 3 frames). Per event, on the bone with the largest step:
  jump frame f (largest step), revert k = first k in 1..12 with angle(q[f-1], q[f+k]) < 0.5 * step[f]
  CHATTER 3+ frames over 45 that go back and forth (net < 0.6 x path): IK branch chatter / roll spin
  FLIP   reverts within 1-3 frames (the pose goes there and back: an IK branch picked on single frames)
  HOLD   reverts after 4-12 frames (an excursion onto the other branch and back)
  SNAP   does not revert, an impulse (spike >= 2.5): a one-frame branch switch that stays
  SWING  does not revert, smooth (a fast swing that continues)
  spike  = step[f] / median of the 6 neighbouring steps (f-3..f+3 without f and f+k): a flip is an impulse (>>1).
"""
import argparse
import json
import os
import sys

import numpy as np

AA_DIR = "C:/Users/TheAMSA/Documents/Projects/handoff/tools/arm_audit"
sys.path.insert(0, AA_DIR)
import arm_audit as AA  # noqa: E402

GIDS = ("abbess aria bell_ringer cerberus evelyn evelyn_judged gideon gideon_hoh gorger inquisitor isaac lazarus "
        "lazarus_chained lilith lucia malakar olivier ravus").split()
T_ANY, T_OUT = 45.0, 30.0
GAP = 3
CLS = ("FLIP", "CHATTER", "SNAP", "HOLD", "SWING")
Y = np.array([0.0, 1.0, 0.0])


def qang(a, b):
    return np.degrees(2 * np.arccos(np.clip(np.abs(np.sum(a * b, -1)), 0, 1)))


def vang(a, b):
    return np.degrees(np.arccos(np.clip(np.sum(a * b, -1), -1, 1)))


def azd(a, b):
    d = np.abs(np.asarray(a) - np.asarray(b)) % 360
    return np.minimum(d, 360 - d)


def unit(v):
    return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-12)


def scan(gid, root, clips=None):
    ft = AA.load_ft(root)
    gd = os.path.join(root, "assets/characters/guardians", gid)
    g = ft.Glb(os.path.join(gd, gid + "_clips.glb"))
    mm = json.load(open(os.path.join(root, "data/mob_models.json"), encoding="utf-8"))[gid].get("tripo", {})
    held = {}
    for h in mm.get("held") or []:
        b = h.get("bone", "")
        if b.startswith("handslot."):
            held.setdefault(b[-1], []).append(os.path.basename(h["glb"]))
    evp = os.path.join(root, "data/guardian_events", gid + ".json")
    events = json.load(open(evp, encoding="utf-8")) if os.path.exists(evp) else {}
    rig = AA.Rig(ft, g, gid)
    ref = "front" if gid == "cerberus" else "chest"
    sides = [s for s in "lr" if all(rig.n(b, s) in g.idx for b in ("upperarm", "lowerarm", "hand"))]
    qm, qc, qr = ft.qmul, ft.qconj, ft.qrot
    rows, frames = [], {}
    for an in sorted(g.anims):
        if clips and an not in clips:
            continue
        ia, T = rig.T(an)
        NT = len(T)
        tt = T - T[0]
        dt = np.r_[1 / 60.0, np.diff(T)]
        k60 = (1 / 60.0) / np.maximum(dt, 1e-4)
        W = AA.windows(events, an)
        inw = np.array([any(a0 <= x <= b0 for a0, b0 in W) for x in tt])
        C = rig.world(an, ref, T)[1]
        Cc = qc(C)
        for s in sides:
            n = lambda b: rig.n(b, s)  # noqa: E731
            Sp, Uw = rig.world(an, n("upperarm"), T)
            Lp, Lw = rig.world(an, n("lowerarm"), T)
            Hp, Hw = rig.world(an, n("hand"), T)
            tip = n("wrist") if n("wrist") in g.idx and n("wrist") != n("hand") else n("hand")
            Wp = rig.world(an, tip, T)[0]
            st, Q = {}, {}
            for key, q in (("upper", Uw), ("fore", Lw), ("hand", Hw)):
                qq = qm(Cc, q)
                Q[key] = qq
                st[key] = np.r_[0, qang(qq[:-1], qq[1:])] * k60
            slot = n("handslot")
            has_prop = bool(held.get(s)) and slot in g.idx and gid != "cerberus"
            if has_prop:
                Sw = rig.world(an, slot, T)[1]
                v = qr(Cc, qr(Sw, np.tile(Y, (NT, 1))))
                Q["prop"] = v
                d = np.r_[0, vang(v[:-1], v[1:])] * k60
                vis = rig.scale(an, slot, T) >= 0.5
                d = np.where(vis & np.r_[True, vis[:-1]], d, 0)
                st["prop"] = d
            # elbow geometry (chest frame)
            sp, ep, wp = (qr(Cc, p - rig.world(an, ref, T)[0]) for p in (Sp, Lp, Wp))
            u = unit(ep - sp)
            lv = unit(wp - ep)
            flex = vang(u, lv)
            axis = unit(wp - sp)
            off = (ep - sp) - np.sum((ep - sp) * axis, -1, keepdims=True) * axis
            pole = unit(off)
            Q["pole"] = pole
            ok30 = (flex > 30) & np.r_[False, flex[:-1] > 30]
            st["pole"] = np.where(ok30, np.r_[0, vang(pole[:-1], pole[1:])] * k60, 0)
            # elbow az (k19 elb3_rule idea, from the joint positions so it is rig-agnostic): the forearm's direction
            # (elbow->wrist) in the upper arm's frame, as an angle about the shoulder->elbow line; |p| = sin(flex)
            uu = unit(qr(qc(Uw), Lp - Sp))
            vv = unit(qr(qc(Uw), Wp - Lp))
            pp = vv - np.sum(vv * uu, -1, keepdims=True) * uu
            zr = np.tile([0.0, 0.0, 1.0], (NT, 1))
            zr = unit(zr - np.sum(zr * uu, -1, keepdims=True) * uu)
            xr = np.cross(uu, zr)
            az = np.degrees(np.arctan2(np.sum(pp * xr, -1), np.sum(pp * zr, -1))) * (-1 if s == "l" else 1)
            dz = np.abs(np.diff(az))
            dz = np.r_[0.0, np.minimum(dz, 360 - dz)]
            st["az"] = np.where(ok30, dz * k60, 0)
            Q["az"] = az
            keys = [k for k in ("upper", "fore", "hand", "prop", "pole", "az") if k in st]
            # az / pole are only well defined (and only flagged) at 60 < flex < 150 on both frames (arm_b's POP uses
            # flex > 60); at 30-60 they are reported as info. The world steps are flagged at any flex.
            okp = (flex > 60) & (flex < 150)
            okp = okp & np.r_[False, okp[:-1]]
            worst = np.max([np.where(okp, st[k], 0) if k in ("az", "pole") else st[k] for k in keys], 0)
            flag = (worst > T_ANY) | ((worst > T_OUT) & ~inw)
            # events
            ev = []
            fl = np.flatnonzero(flag)
            groups = []
            for f in fl:
                if groups and f - groups[-1][-1] <= GAP:
                    groups[-1].append(f)
                else:
                    groups.append([f])
            for grp in groups:
                a0, a1 = grp[0], grp[-1]
                # the bone with the largest step in the event
                wk = [k for k in ("upper", "fore", "hand", "prop") if k in st]
                fw = [k for k in wk if (st[k][a0:a1 + 1] > T_OUT).any()]
                best = max(fw or keys, key=lambda k: st[k][a0:a1 + 1].max())
                f = a0 + int(np.argmax(st[best][a0:a1 + 1]))
                sf = float(st[best][f])
                q = Q[best]
                ang = vang if best in ("prop", "pole") else azd if best == "az" else qang
                rev = None
                for kk in range(1, 13):
                    if f + kk >= NT:
                        break
                    if ang(q[f - 1], q[f + kk]) < 0.5 * sf:
                        rev = kk
                        break
                nb = [i for i in range(f - 3, f + 4) if 0 < i < NT and i != f and (rev is None or i != f + rev)]
                med = float(np.median(st[best][nb])) if nb else 0.0
                spike = sf / max(med, 1.0)
                big = int((st[best][a0:a1 + 1] > T_ANY).sum())
                path = float(st[best][a0:a1 + 1].sum())
                net = float(ang(q[a0 - 1], q[a1])) if a0 > 0 else path
                if big >= 3 and net < 0.6 * path:
                    cls = "CHATTER"
                elif rev is not None and rev <= 3:
                    cls = "FLIP"
                elif rev is not None:
                    cls = "HOLD"
                elif spike >= 2.5:
                    cls = "SNAP"
                else:
                    cls = "SWING"
                per = {k: (round(float(st[k][a0:a1 + 1].max()), 1), int(a0 + np.argmax(st[k][a0:a1 + 1]))) for k in st}
                ev.append(dict(f0=int(a0), f1=int(a1), f=int(f), t=round(float(tt[f]), 3), bone=best, step=round(sf, 1),
                               revert=rev, cls=cls, spike=round(spike, 1), big=big, path=round(path, 0), net=round(net, 0), inwin=bool(inw[f]), per=per,
                               nflag=int(flag[a0:a1 + 1].sum()), flex=round(float(flex[f]), 0)))
            r = dict(clip=an, arm=s, frames=NT, holds=has_prop, n_flag=int(flag.sum()), events=ev,
                     max={k: (round(float(st[k].max()), 1), int(np.argmax(st[k]))) for k in st},
                     n_cls={c: sum(1 for e in ev if e["cls"] == c) for c in CLS}, windows=W)
            rows.append(r)
            frames[(an, s)] = dict(t=tt, inw=inw.astype(int), flex=flex, az=az, worst=worst, flag=flag.astype(int),
                                   **{"st_" + k: v for k, v in st.items()})
    return dict(gid=gid, ref=ref, sides=sides, held=held, rows=rows), frames


def report(res, out=print):
    out("== %s  ref %s  sides %s  held %s" % (res["gid"], res["ref"], res["sides"], res["held"]))
    for r in res["rows"]:
        mx = " ".join("%s %5.1f@f%-3d" % (k, v[0], v[1]) for k, v in r["max"].items())
        out("%-30s %s %s | flag %3d  %s | %s" % (r["clip"], r["arm"], "held " if r["holds"] else "empty",
            r["n_flag"], " ".join("%s %d" % (c, r["n_cls"][c]) for c in CLS), mx))
        for e in r["events"]:
            out("      f%d-%d (%d flagged, %d>45)  jump f%d t%.3f %-5s %5.1f  %-7s rev %s  spike %.1f path %.0f net %.0f %s flex %.0f | %s" % (
                e["f0"], e["f1"], e["nflag"], e["big"], e["f"], e["t"], e["bone"], e["step"], e["cls"], e["revert"], e["spike"], e["path"], e["net"],
                "IN" if e["inwin"] else "out", e["flex"], " ".join("%s %.0f@%d" % (k, v[0], v[1]) for k, v in e["per"].items())))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("gids", nargs="*")
    ap.add_argument("--root", default="E:/flipscan_work/wt")
    ap.add_argument("--out", default="E:/flipscan_work/out")
    ap.add_argument("--clips", default="")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    for gid in a.gids or GIDS:
        res, fr = scan(gid, a.root, [c for c in a.clips.split(",") if c] or None)
        lines = []
        report(res, lines.append)
        print("\n".join(lines))
        if not a.clips:
            open(os.path.join(a.out, gid + "_flips.txt"), "w").write("\n".join(lines) + "\n")
            json.dump(res, open(os.path.join(a.out, gid + "_flips.json"), "w"), indent=1)
            np.savez_compressed(os.path.join(a.out, gid + "_flipframes.npz"),
                                **{"%s|%s|%s" % (an, s, k): v for (an, s), m in fr.items() for k, v in m.items()})


if __name__ == "__main__":
    main()
