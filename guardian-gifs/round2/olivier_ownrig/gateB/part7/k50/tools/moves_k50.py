    # --- (olivier) his four wings, posed in his chest's frame ------------------
    # out: the wing swung outward in his frontal plane (+ spreads the upper
    # wing from its raised fold toward level); fwd: swept forward (+) or back
    # (-) about his up axis; opn: the wing's hand (its long hanging primaries)
    # swung outward (+ unfolds). The lower pair (wing_low*) takes lout / lfwd /
    # lopn (defaults: lout 0, lfwd = fwd, lopn = 0.8 opn). A value may be a
    # (left, right) pair.
    W0 = {"wing": (ev("w0_o", 65.0), ev("w0_f", 0.0), ev("w0_n", 0.0)), "wing_low": (ev("wl0_o", 0.0), ev("wl0_f", 0.0), ev("wl0_n", 0.0))}
    WLIM = {"o": (-25.0, 75.0), "f": (-35.0, 45.0), "n": (-15.0, float(ev("w_nmax", 70.0)))}

    def _pk(v, s_):
        return v[0 if s_ == "l" else 1] if isinstance(v, tuple) else v

    def _cl(v, k_):
        return max(WLIM[k_][0], min(WLIM[k_][1], v))

    # (k38, review fix3 r1: an upper wing seen edge-on rose over his head like a raised third arm) per clip,
    # windows (clip fractions) where the upper wings are spread out toward level (out >= the floor): never
    # above his head's silhouette at the game camera; eased over the ramp at each end
    WFL = {"ledger": [(-1.0, 2.0, ev("wf_lg", 85.0))], "tithe": [(0.12, 0.34, ev("wf_ti", 80.0)), (0.6, 0.92, ev("wf_ti", 80.0))],
           "coins": [(0.5, 0.95, ev("wf_cs", 92.0))], "sweep": [(0.38, 0.54, ev("wf_sw", 75.0))]}
    WFR = float(ev("wf_ramp", 0.07))
    # (k40) extra floor windows over the low fold (bows, turns and spreads where the far wing still rose above his crown)
    for k_, v_ in dict(ev("wfl_x", {"slam": [[0.3, 0.9, 85]], "phase": [[0.38, 0.92, 85]], "coins": [[0.1, 0.55, 88]], "hook": [[0.33, 0.62, 85]],
                                 "sweep": [[0.3, 0.4, 80], [0.58, 0.88, 84]], "tithe": [[0.34, 0.58, 84], [-1.0, 0.03, 75]], "glide": [[0.1, 0.85, 80]]})).items():
        WFL[k_] = WFL.get(k_, []) + [tuple(w_) for w_ in v_]

    def wfloor():
        fl_ = 0.0
        for a_, b_, v_ in WFL.get(CUR[0], ()) if ev("wf_on", 1) else ():
            t_ = KT[0]
            w_ = 1.0 if a_ <= t_ <= b_ else max(0.0, 1.0 - min(abs(t_ - a_), abs(t_ - b_)) / WFR)
            fl_ = max(fl_, w_ * v_)
        return fl_

    def wings(out=0.0, fwd=0.0, opn=0.0, lout=0.0, lfwd=None, lopn=None, w0k=1.0):
        # (k40, coordinator ruling after review fix3 r2: the rest/idle upper wing stood edge-on above his crown and read
        # as a raised arm in every blend from/to rest) the upper wing's "out" is mapped onto a folded-low base: a keyed
        # out o becomes W0o + o (75 - W0o) / 75 (o = 0 -> W0o, 75 -> 75), so every clip keeps its wing beats, compressed
        # into the low fold, and the tip stays under his crown on screen. w0k scales the fold (death eases it off as he falls).
        f = F()
        wf_ = wfloor()
        ay, az = f.R @ V(0, 1, 0), f.R @ V(0, 0, 1)
        lfwd = fwd if lfwd is None else lfwd
        if lopn is None:
            lopn = (0.8 * opn[0], 0.8 * opn[1]) if isinstance(opn, tuple) else 0.8 * opn
        for s_ in "lr":
            sx = 1.0 if s_ == "l" else -1.0
            for root, hand_, o_, f_, n_ in (("wing", "wing_hand", out, fwd, opn), ("wing_low", "wing_low_hand", lout, lfwd, lopn)):
                if root == "wing" and ev("w0_map", 1):
                    w0o_ = W0[root][0] * w0k
                    o_ = _pk(o_, s_)
                    o_ = _cl(w0o_ + o_ * (75.0 - w0o_) / 75.0 if o_ < 75.0 else o_, "o")
                    # (k40) the hand's unfold lifts the primaries above the low-folded wing: scaled by w0_nk (per clip w0_nk_<clip>)
                    nk_ = 1.0 + (ev("w0_nk_" + CUR[0], ev("w0_nk", 1.0)) - 1.0) * w0k
                    n_ = _pk(n_, s_)
                    n_ = n_ * nk_ if n_ > 0 else n_
                    f_ = _pk(f_, s_) + ev("w0_fx_" + CUR[0], 0.0) * w0k
                else:
                    o_ = _cl(_pk(o_, s_) + W0[root][0], "o")
                # (k39) per-side scale of the floor for Coin Spray (wf_cs_lk; 1.0 = both wings, as installed: the left at 75
                # brought it onto his head more often in the limb gate)
                wfs_ = wf_ * ev("wf_cs_lk", 1.0) if (CUR[0] == "coins" and s_ == "l") else wf_
                if root == "wing" and wfs_ > 0.0 and wfs_ > o_:
                    o_ = wfs_
                if root == "wing" and wfs_ > 0.0:
                    n_ = max(_pk(n_, s_), min(WLIM["n"][1], wfs_ * ev("wf_nk", 0.3)))
                    f_ = _pk(f_, s_) + ev("wf_f", 25.0) * min(1.0, wfs_ / 50.0)
                f_ = _cl(_pk(f_, s_) + W0[root][1], "f")
                n_ = _cl(_pk(n_, s_) + W0[root][2], "n")
                if f_:
                    P.turn(root + "." + s_, az, -f_ * sx)
                if o_:
                    P.turn(root + "." + s_, ay, o_ * sx)
                P._update()
                if n_:
                    P.turn(hand_ + "." + s_, ay, -n_ * sx)
                    P._update()

    def breath_w(ph, a=1.0):
        # the slow wing breath: the four wings ease out and in
        wings(out=a * (1.5 + 2.0 * math.sin(ph)), opn=a * (2.0 + 3.0 * math.sin(ph + 0.5)), lout=0.0, lopn=a * (1.5 + 2.5 * math.sin(ph + 0.9)))

    # --- (olivier) the props he holds per clip ----------------------------------
    def aim_prop(side, v_loc, d, lim=60.0):
        """the hand turned about its slot (at most lim deg) so the prop's
        slot-local direction v_loc points nearer the world direction d"""
        P._update()
        M_ = slot_w(side)
        g_ = piv_(side, M_)
        cur = (M_.to_3x3() @ V(*v_loc)).normalized()
        nd_ = Vector(tuple(d)).normalized()
        ang_ = cur.angle(nd_)
        if ang_ < 1e-3:
            return
        if ang_ > math.radians(lim):
            nd_ = cur.slerp(nd_, math.radians(lim) / ang_).normalized()
        rq_ = cur.rotation_difference(nd_)
        hw_ = P.rig.matrix_world @ P.pb["hand." + side].matrix
        P.pb["hand." + side].matrix = P.rig.matrix_world.inverted() @ (
            Matrix.Translation(g_) @ rq_.to_matrix().to_4x4() @ Matrix.Translation(-g_) @ hw_)
        P._update()

    def to_slot(side, tgt, pole=None, it=4):
        """the arm solved so its hand slot lands on the world point tgt"""
        for _ in range(it):
            P._update()
            err = V(*tgt) - P.head("handslot." + side)
            if err.length < 0.004:
                break
            sh = P.head("upperarm." + side)
            G = P.head("lowerarm." + side) + (P.pb["lowerarm." + side].tail - P.pb["lowerarm." + side].head)
            G = P.pb["lowerarm." + side].tail + err
            pl = pole if pole is not None else (P.head("lowerarm." + side) - (sh + G) / 2)
            two_bone(P, "upperarm." + side, "lowerarm." + side, G, pl.normalized() if pl.length > 1e-6 else V(SX(side), 0.3, -0.5))
            P._update()

    def grip_l(d=-0.32, curl=1.0):
        """(two-handed) the left fist on the Balance's pole, d m along it from
        the right fist (- below), its slot along the pole"""
        P._update()
        M_ = slot_w("r")
        ax_ = (M_.to_3x3() @ V(0, 1, 0)).normalized()
        tgt = M_.translation + ax_ * d
        to_slot("l", tgt, pole=V(0.6, 0.4, -0.6))
        P.aim("hand.l", (tgt - P.head("hand.l")) if (tgt - P.head("hand.l")).length > 0.02 else F().R @ V(0, -1, 0))
        P._update()
        aim_prop("l", (0, 1, 0), ax_, 80.0)
        to_slot("l", tgt, pole=V(0.6, 0.4, -0.6), it=2)
        fingers(P, "l", curl)

    def pt(x, y, z):
        """a point in his chest's frame (x his left, y back, z up) from the chest's head, in the world"""
        return P.head("chest") + F().R @ V(x, y, z)

    def fist_on(side, tgt, d_, pole):
        # the arm solved to the target, the hand turned across the pole's
        # line, the forearm rolled to set the slot's axis on it, the hand
        # turned the rest of the way (wrist inside its cap)
        for _ in range(2):
            to_slot(side, tgt, pole=pole)
            fa_ = (P.pb["lowerarm." + side].tail - P.pb["lowerarm." + side].head).normalized()
            hd_ = (fa_ - d_ * fa_.dot(d_))
            if hd_.length > 1e-3:
                P.aim("hand." + side, (0.8 * fa_ + 0.2 * hd_.normalized()).normalized())
                P._update()
            roll_to(side, d_, int(ev("fo_rng_" + side, 38 if side == "r" else 45)))
            aim_prop(side, (0, 1, 0), d_, 30.0)
        to_slot(side, tgt, pole=pole, it=2)
        fingers(P, side, 1.0)

    # (k43, coordinator ruling: a MIXED staff grip, one palm over, one under) in the two-handed holds of
    # Interest and Slam the right fist holds the pole UNDERHAND: overhand it needed 126-147 deg of forearm
    # twist (wrist gate roll fails, k41/k42 re-grip trials). The fist is posed with its slot's +Y along
    # -pole, then the slot is turned 180 deg about the hand's forearm-side axis through the pole's point
    # in the slot (RVP, the Balance's mount): the Balance as before, its pole in the reversed fist.
    # REGRIP[clip] = (a, b, c, d) clip fractions: underhand from b to c; over a..b and c..d the right
    # fist lets go and turns over (fingers open) while the left fist carries the Balance (floor_pass).
    REGRIP = {"slam": tuple(ev("rv_sl", (0.03, 0.16, 0.74, 0.88))), "interest": tuple(ev("rv_ci", (0.16, 0.24, 0.8, 0.86)))} if ev("rv_on", 1) else {}
    RVP = V(*ev("rv_p", (0.04, 0.0, -0.01)))
    RVAX = {}

    def rv_state(t=None):
        """0 overhand, 1 underhand, (e, a, b) regripping: e 0..1 toward underhand over the window a..b"""
        w_ = REGRIP.get(CUR[0])
        if not w_:
            return 0
        t = (TNOW[0] if FPASS[0] else KT[0]) if t is None else t
        a_, b_, c_, d_ = w_
        if b_ - 1e-4 <= t <= c_ + 1e-4:
            return 1
        if a_ < t < b_:
            return ((t - a_) / (b_ - a_), a_, b_)
        if c_ < t < d_:
            return ((d_ - t) / (d_ - c_), c_, d_)
        return 0

    def two_hands(rt, lt):
        """(two-handed) the right fist at rt, the left at lt (world points),
        the Balance's pole through both, its head beyond the right fist"""
        d_ = (V(*rt) - V(*lt)).normalized()
        if rv_state() == 1:
            fist_on("r", rt, -d_, V(-0.8, 0.4, -0.4))
            if CUR[0] not in RVAX:
                fa_ = P.pb["lowerarm.r"].tail - P.pb["lowerarm.r"].head
                lo_ = P.pb["handslot.r"].matrix.to_3x3().inverted() @ fa_
                RVAX[CUR[0]] = "X" if abs(lo_.x) >= abs(lo_.z) else "Z"
                RVF[CUR[0]] = Matrix.Translation(RVP) @ Matrix.Rotation(math.pi, 4, RVAX[CUR[0]]) @ Matrix.Translation(-RVP)
                print("REGRIP %s: flip about slot %s (forearm in the slot frame %s)" % (CUR[0], RVAX[CUR[0]], tuple(round(v, 2) for v in lo_.normalized())))
            set_slot("r", slot_w("r") @ RVF[CUR[0]])
        else:
            fist_on("r", rt, d_, V(-0.8, 0.4, -0.4))
        M_ = slot_w("r")
        g_, ax_ = piv_("r", M_), (M_.to_3x3() @ V(0, 1, 0)).normalized()
        q_ = g_ + ax_ * (V(*lt) - g_).dot(ax_)
        fist_on("l", q_, ax_, V(0.8, 0.4, -0.4))

    SLID_ = [0, -1.0, 0.0, "", None]
    SLID_D = {}   # (tn rounded) -> the grip point along the pole that frame

    def two_l(short, tn, full_only=False):
        """(gate B review r2) the slam: after the floor pass, each frame, the
        left fist set back on the Balance's pole below the right one (the keys
        alone let it drift off the pole between them), faded in and out"""
        if short not in ("slam", "interest"):
            return
        # (k36) the Balance slid through the fists: each frame the pole set back through the right
        # fist's own grip point (the slot's slide keeps its length; blends between keys with
        # different slides left the pole up to 8 cm off the fist)
        RG_ = isinstance(rv_state(tn), tuple)   # (k43) the right fist regripping: the left carries the Balance
        if ev("tl_rsnap", 1.0) > 0.0 and not RG_:
            P._update()
            Mr_, Hr_ = slot_w("r"), inhand("r")
            axr_ = (Mr_.to_3x3() @ V(0, 1, 0)).normalized()
            Mr_.translation = Hr_.translation + axr_ * (Mr_.translation - Hr_.translation).dot(axr_)
            set_slot("r", Mr_)
        a0, a1, b1, b0 = ev("tl_w", (0.03, 0.1, 0.86, 0.95)) if short == "slam" else ev("tl_wci", (0.04, 0.11, 0.86, 0.9) if ev("ci_tk", 1) else (0.04, 0.11, 0.9, 0.96))
        w_ = 0.0 if tn <= a0 or tn >= b0 else (min(1.0, (tn - a0) / (a1 - a0)) if tn < a1 else (1.0 if tn <= b1 else (b0 - tn) / (b0 - b1)))
        if w_ <= 0.0:
            return
        w_ = w_ * w_ * (3 - 2 * w_)
        if full_only and w_ < 0.999:
            return
        P._update()
        # (gate B part 6) the hands as they PLAY: the clip keys no hand
        # translation, so the pole and the left fist are placed on the hands
        # with it zeroed (aim_prop's turn about the grip leaves one: up to 15 cm)
        TRUE_ = ev("tl_true", 1.0) > 0.0
        if TRUE_:
            hand_true("r")
            hand_true("l")
        M_ = slot_w("r")
        g_, ax_ = piv_("r", M_), (M_.to_3x3() @ V(0, 1, 0)).normalized()
        cur_ = slot_w("l").translation.copy()

        def place_l(tgt_):
            fist_on("l", tgt_, ax_, V(0.8, 0.4, -0.4))
            if TRUE_:
                for _ in range(3):
                    hand_true("l")
                    to_slot("l", tgt_, pole=V(0.8, 0.4, -0.4), it=3)
                    hand_true("l")
            P._update()
        # where the pole passes out of his left arm's reach, the pole turned in
        # the right fist toward it (its head stays beyond the right fist)
        sh_ = P.head("upperarm.l")
        n_ = g_ + ax_ * (sh_ - g_).dot(ax_)
        lo_, hi_ = ev("tl_turnw", (0.99, 0.995))
        if (n_ - sh_).length > ev("tl_reach", 0.62) and not (lo_ < tn < hi_) and not LC_HOT[0] and not RG_:
            L_ = sh_ + (n_ - sh_).normalized() * ev("tl_reach", 0.62)
            aim_prop("r", (0, 1, 0), (g_ - L_).normalized(), ev("tl_tdeg", 25.0) * w_)
            if TRUE_:
                hand_true("r")
            M_ = slot_w("r")
            g_, ax_ = piv_("r", M_), (M_.to_3x3() @ V(0, 1, 0)).normalized()
        # (the point of the pole nearest his left shoulder: within his reach)
        q_ = g_ + ax_ * max(-0.9, min(-0.25, (P.head("upperarm.l") - g_).dot(ax_) + ev("tl_off", 0.2)))
        keep_ = arm_keep("l")
        CAPQ = ("arm_across", "arm_in", "forearm_roll", "wrist", "elbow", "shoulder_raise")

        def over_():
            m_ = HD_.measure(P.pb)
            return sum(max(0.0, v - Q.CAPS[q.split(".")[0]]) for q, v in m_.items() if q.split(".")[0] in CAPQ and q.endswith(".l"))
        # (gate B part 6) where the fist on the pole point would pass his
        # range, the grip SLIDES along the pole (nearest in-range point) so
        # the fist stays on the pole; backing off toward the keyed arm (off
        # the pole) is the last resort
        if w_ < 0.999:
            SLID_[4] = None
        if w_ >= 0.999 and ev("tl_slide", 1.0) > 0.0:
            d0_ = (q_ - g_).dot(ax_)
            # (the grip slides smoothly: the search starts where it held last frame)
            if SLID_[4] is not None and ev("tl_keep", 1.0) > 0.0:
                d0_ = max(-0.9, min(ev("tl_top", -0.2), SLID_[4]))
            best_ = None
            for i_ in range(0, int(ev("tl_sn", 10)) + 1):
                for sg_ in ((1,) if i_ == 0 else (1, -1)):
                    d_ = d0_ + sg_ * i_ * ev("tl_ss", 0.03)
                    if d_ > ev("tl_top", -0.2) or d_ < -0.9:
                        continue
                    P.put(keep_)
                    P._update()
                    place_l(g_ + ax_ * d_)
                    o_ = over_() + 200.0 * max(0.0, (slot_w("l").translation - (g_ + ax_ * d_)).length - 0.012)
                    # (a jump along the pole costs too: the slide stays smooth)
                    o_ += ev("tl_jw", 20.0) * (abs(d_ - SLID_[4]) if SLID_[4] is not None else 0.0)
                    if best_ is None or o_ < best_[0] - 1e-6:
                        best_ = (o_, d_)
                    if o_ <= 0.0:
                        break
                if best_ is not None and best_[0] <= 0.0:
                    break
            if best_ is not None:
                SLID_[1], SLID_[2] = best_
                P.put(keep_)
                P._update()
                place_l(g_ + ax_ * best_[1])
                m_ = HD_.measure(P.pb)
                SLID_[3] = " ".join("%s=%.0f/%.0f" % (q, v, Q.CAPS[q.split(".")[0]]) for q, v in m_.items() if q.split(".")[0] in CAPQ and q.endswith(".l") and v > Q.CAPS[q.split(".")[0]])
            if best_ is not None:
                q_ = g_ + ax_ * best_[1]
                SLID_[4] = best_[1]
                if not full_only:
                    SLID_D[round(tn, 3)] = best_[1]
                SLID_[0] += 1 if best_[0] <= 0.0 else 0
        for ww_ in (w_, 0.8 * w_, 0.6 * w_, 0.4 * w_, 0.0):
            P.put(keep_)
            P._update()
            if TRUE_:
                hand_true("l")
            if ww_ <= 0.0:
                break
            if ww_ >= 0.999:
                place_l(q_)
            else:
                to_slot("l", cur_.lerp(q_, ww_), pole=V(0.8, 0.4, -0.4))
                fingers(P, "l", 0.6 + 0.4 * ww_)
            P._update()
            # (gate B) never past his proven range: backed off toward the keyed arm
            m_ = HD_.measure(P.pb)
            if not any(v > Q.CAPS[q.split(".")[0]] for q, v in m_.items() if q.split(".")[0] in CAPQ and q.endswith(".l")):
                break
        P._update()
        # (gate B part 6) the left fist closed round the pole: at z8 its
        # fingers read open beside it (GRIP alone); faded with the hold
        fk_ = float(ev("tl_fist", 1.0)) * w_
        # only where the slot is ON the pole: off it (out of his reach in the
        # strike) the hand stays the open reaching grip (k31), not a fist in air
        sl_ = slot_w("l").translation - g_
        ln_ = (sl_ - ax_ * sl_.dot(ax_)).length
        f0_, f1_ = ev("tl_fon", (0.02, 0.06))
        fk_ *= max(0.0, min(1.0, (f1_ - ln_) / (f1_ - f0_)))
        if fk_ > 0.0:
            import rig_a_grip as _RG
            import gmoves as _GM
            C_ = {"finger": tuple(ev("tl_fc", (76.0, 70.0, 54.0))), "thumb": tuple(ev("tl_tc", (50.0, 54.0, 42.0)))}
            for b_, kd_, k_ in _RG.bones("l"):
                if b_ in P.pb:
                    g0_ = _RG.GRIP[kd_][k_]
                    P.pb[b_].rotation_mode = "QUATERNION"
                    P.pb[b_].rotation_quaternion = _GM._finger_q(P, b_, kd_, g0_ + fk_ * (C_[kd_][k_] - g0_))
            P._update()
        if os.environ.get("TL_DBG"):
            print("TLDBG %.3f w %.2f miss %.3f reach %.3f sh-q %.3f" % (tn, w_, (slot_w("l").translation - q_).length,
                  (P.head("upperarm.l") - P.head("hand.l")).length, (P.head("upperarm.l") - q_).length))
            s_l_ = slot_w("l").translation - g_
            print("TLDBG2 %.3f line %.3f d %.3f slid %d best %.1f @ %.2f %s" % (tn, (s_l_ - ax_ * s_l_.dot(ax_)).length, s_l_.dot(ax_), SLID_[0], SLID_[1], SLID_[2], SLID_[3]))

    # (gate B part 4) the Balance kept out of his robe and legs: after the
    # floor pass, each frame, the pole turned about the right fist (the push
    # level, so a pan on the floor stays down) until no point of it is inside
    # or within LC_M of the robe/legs mesh; the left fist re-set after it
    LEGS_ = {}
    LC_M = float(ev("lc_m", 0.025))
    LC_SKIP = float(ev("lc_skip", 0.2))

    def _legs_now():
        dg = _bpy.context.evaluated_depsgraph_get()
        if not LEGS_:
            for o in _bpy.data.objects:
                if o.type != "MESH" or o.parent != P.rig:
                    continue
                gi_ = {g.index: g.name for g in o.vertex_groups}
                msk_ = []
                for v in o.data.vertices:
                    g_ = max(v.groups, key=lambda g: g.weight, default=None)
                    b_ = gi_.get(g_.group, "").split(".")[0] if g_ is not None else ""
                    msk_.append(b_ in ("hips", "upperleg", "lowerleg", "thigh_tw", "knee_h", "foot", "toes") or b_.startswith("kilt"))
                msk_ = _np.array(msk_)
                if msk_.any():
                    LEGS_[o.name] = msk_
        X_, N_ = [], []
        for nm_, msk_ in LEGS_.items():
            o = _bpy.data.objects[nm_]
            ev_ = o.evaluated_get(dg)
            m_ = ev_.to_mesh()
            co = _np.empty(len(m_.vertices) * 3, _np.float32)
            nr = _np.empty(len(m_.vertices) * 3, _np.float32)
            m_.vertices.foreach_get("co", co)
            m_.vertices.foreach_get("normal", nr)
            ev_.to_mesh_clear()
            R3 = _np.array(o.matrix_world.to_3x3())
            co = co.reshape(-1, 3) @ R3.T + _np.array(o.matrix_world.translation)
            nr = nr.reshape(-1, 3) @ R3.T
            X_.append(co[msk_])
            N_.append(nr[msk_])
        X_, N_ = _np.concatenate(X_), _np.concatenate(N_)
        N_ = N_ / _np.maximum(1e-9, _np.linalg.norm(N_, axis=1))[:, None]
        return X_, N_

    LC_N = [0]
    LC_HOT = [False]
    # (two-handed: the slam's pole is set by both fists, so its keys keep it off
    # his legs; the pass only measures it there)
    LC_DRY = ("slam",)
    LC_ON = ("stagger", "sweep", "slam")
    LC_DRYN = []

    def hand_true(side):
        pb_ = P.pb["hand." + side]
        if pb_.location.length > 1e-6:
            pb_.location = (0.0, 0.0, 0.0)
            P._update()

    def legs_clear(short, side="r"):
        LC_HOT[0] = False
        # (only the clips that carry the Balance against his robe: in his stand,
        # walk and the other clips it never touches it, and a turn there would
        # only jerk the pans' springs)
        if short not in LC_ON or let_go(side):
            return 0
        # (gate B part 5) the clips key no hand translation (keyed_of keeps only
        # rotations there), but aim_prop turns the hand about the grip and so
        # moves it: up to 9 cm off what plays. Measured and turned here on the
        # pose as it plays (the two-handed slam only measured: its left fist is
        # set on the pole as the generator sees it)
        if short not in LC_DRY:
            hand_true(side)
        # (the robe as a volume: per 5 cm height band, its centre and, in each of
        # 16 directions round it, how far out its mesh reaches; a point of the
        # Balance nearer the centre than that (+LC_M) is inside or against it)
        X_, N_ = _legs_now()
        BZ_, NB_ = 0.05, 16
        zb_ = _np.floor(X_[:, 2] / BZ_).astype(int)
        cen_, rad_ = {}, {}
        # (gate B part 5) each band's reach from the verts within LC_BW bands of
        # it: the robe's big faces span several bands, so a band's own verts
        # missed the surface between them (the pole was through his hip while
        # the model read it clear)
        LC_BW = int(ev("lc_bw", 2))
        for b_ in _np.unique(zb_):
            m_ = _np.abs(zb_ - b_) <= LC_BW
            c_ = X_[m_, :2].mean(0)
            d_ = X_[m_, :2] - c_
            th_ = ((_np.arctan2(d_[:, 1], d_[:, 0]) + math.pi) / (2 * math.pi) * NB_).astype(int) % NB_
            rr_ = _np.zeros(NB_)
            _np.maximum.at(rr_, th_, _np.linalg.norm(d_, axis=1))
            for k_ in range(NB_):
                if rr_[k_] == 0.0:
                    rr_[k_] = min(rr_[(k_ - 1) % NB_], rr_[(k_ + 1) % NB_])
            cen_[int(b_)], rad_[int(b_)] = c_, rr_
        pp_ = pts(side)[::3]
        # (the pole's long faces have their vertices only at its rings: points
        # along its axis every 2 cm, so a pole through his hip is seen)
        y0_, y1_ = float(pp_[:, 1].min()), float(pp_[:, 1].max())
        ax_pts_ = _np.zeros((int((y1_ - y0_) / 0.02) + 1, 3))
        ax_pts_[:, 1] = _np.linspace(y0_, y1_, len(ax_pts_))
        pp_ = _np.concatenate([pp_, ax_pts_])
        H_ = _np.c_[pp_, _np.ones(len(pp_))]
        tot_ = 0.0
        for it_ in range(10):
            P._update()
            M_ = slot_w(side)
            g_ = M_.translation.copy()
            Y_ = (H_ @ _np.array(M_).T)[:, :3]
            worst_ = None
            for y_ in Y_:
                b_ = int(math.floor(y_[2] / BZ_))
                if b_ not in cen_:
                    continue
                y_ = V(*y_)
                if (y_ - g_).length < LC_SKIP:
                    continue
                c_ = cen_[b_]
                dx_, dy_ = y_.x - c_[0], y_.y - c_[1]
                r_ = math.hypot(dx_, dy_)
                k_ = int((math.atan2(dy_, dx_) + math.pi) / (2 * math.pi) * NB_) % NB_
                need_ = rad_[b_][k_] + LC_M - r_
                if need_ > 0 and (worst_ is None or need_ > worst_[0]):
                    worst_ = (need_, y_, V(dx_ / max(r_, 1e-6), dy_ / max(r_, 1e-6), 0.0))
            if worst_ is None:
                break
            need_, y_, n_ = worst_
            if os.environ.get("LC_DBG") and short not in LC_DRY:
                print("LCDBG %s it %d tot %.1f need %.3f y %.2f %.2f %.2f dgrip %.2f" % (short, it_, tot_, need_, y_.x, y_.y, y_.z, (y_ - g_).length))
            if short in LC_DRY:
                LC_DRYN.append(round(need_, 3))
                if os.environ.get("LC_DBG"):
                    print("LCDRY %s y %.2f %.2f %.2f grip %.2f %.2f %.2f n %.2f %.2f %.2f need %.3f" % ((short,) + tuple(y_) + tuple(g_) + tuple(n_) + (need_,)))
                return 0
            nh_ = V(n_.x, n_.y, 0.0)
            if nh_.length < 0.3:
                nh_ = n_
            nh_ = nh_.normalized()
            r_ = y_ - g_
            q_ = r_.rotation_difference(r_ + nh_ * (need_ + 0.004))
            ang_ = min(math.degrees(q_.angle), 8.0)
            if tot_ + ang_ > 45.0:
                break
            ax_ = (M_.to_3x3() @ V(0, 1, 0)).normalized()
            q_ = Quaternion(q_.axis, math.radians(ang_))
            aim_prop(side, (0, 1, 0), q_ @ ax_, ang_ + 0.5)
            hand_true(side)
            tot_ += ang_
        if os.environ.get("LC_DBG"):
            M_ = slot_w(side)
            Y_ = (H_ @ _np.array(M_).T)[:, :3]
            nin_ = 0
            for y_ in Y_:
                b_ = int(math.floor(y_[2] / BZ_))
                if b_ in cen_:
                    c_ = cen_[b_]
                    k_ = int((math.atan2(y_[1] - c_[1], y_[0] - c_[0]) + math.pi) / (2 * math.pi) * NB_) % NB_
                    nin_ += int(math.hypot(y_[0] - c_[0], y_[1] - c_[1]) < rad_[b_][k_])
            print("LCEND %s tot %.1f inside_after %d grip %s hips %s" % (short, tot_, nin_, tuple(round(v, 3) for v in M_.translation), tuple(round(v, 3) for v in P.rig.matrix_world @ P.pb["hips"].head)))
        if tot_ > 0:
            LC_N[0] += 1
            LC_HOT[0] = True
            floor_slide(side, TIPC.get(short, TIP))
        return tot_

    def floor_slide(side, clear):
        """a held prop's low end set back over the floor by sliding it up
        through the fist (the hand stays put: no arm jerk)"""
        P._update()
        lo_ = prop_low(side)
        if lo_ >= clear - 0.002:
            return
        ax_ = (slot_w(side).to_3x3() @ V(0, 1, 0)).normalized()
        if abs(ax_.z) < 0.2:
            return
        slide(side, max(-0.15, min(0.15, (clear - lo_) / ax_.z)))

    # (gate B part 4, pops) a one-frame jump of a hand, foot or the hips that
    # its neighbours two frames off do not share (a per-frame floor fix, an
    # arm lift, a helper flip) re-blended over the frames round it: eased
    # from the frame SPK_R before to the frame SPK_R after; dropped props stay
    # where they lie, held props off the floor
    SPK_B = ("hips", "hand.l", "hand.r", "foot.l", "foot.r")
    SPK_V = float(ev("spk_v", 0.04))
    SPK_R = int(ev("spk_r", 4))
    SPK_ABS = float(ev("spk_abs", 0.14))

    def retime(name, out):
        """(k37) the slam's down-swing re-timed along its own path: the same poses, sampled so the
        fastest point (handslot.r, the Balance's head 0.6 m up the pole) moves at a steadier pace
        (k36: 0.156 m/frame @42 with a near stop at the f49 key); the window's end frames stay put
        (the impact frame does not move)"""
        if name != prefix + "_slam" or ev("rt_on", 1.0) <= 0.0:
            return out
        a, b = (int(x) for x in ev("rt_win", (26, 55)))
        TRK = ("handslot.r", "hand.r", "handslot.l", "hand.l")
        pos = []
        for i in range(a, b + 1):
            P.put(out[i][1])
            P._update()
            pos.append([P.head(b_).copy() for b_ in TRK])
        d = [max((pos[i + 1][k] - pos[i][k]).length for k in range(len(TRK))) for i in range(b - a)]
        n = b - a
        lo_ = ev("rt_lo", 0.4)

        def taus(vt):
            return [max(x / vt, lo_) for x in d]
        v0, v1 = 0.01, 1.0
        for _ in range(60):
            vm = 0.5 * (v0 + v1)
            if sum(taus(vm)) > n:
                v0 = vm
            else:
                v1 = vm
        tau = taus(v1)
        for _ in range(int(ev("rt_sm", 3))):
            tau = [0.25 * tau[max(i - 1, 0)] + 0.5 * tau[i] + 0.25 * tau[min(i + 1, n - 1)] for i in range(n)]
        ed = int(ev("rt_edge", 3))
        for i in range(min(ed, n)):
            w_ = (i + 0.5) / ed
            tau[i] = 1.0 + (tau[i] - 1.0) * w_
            tau[n - 1 - i] = 1.0 + (tau[n - 1 - i] - 1.0) * w_
        mid = [i for i in range(n) if ed <= i < n - ed]
        fix = n - sum(tau[i] for i in range(n) if i not in mid)
        sm = sum(tau[i] for i in mid)
        for i in mid:
            tau[i] *= fix / sm
        T = [0.0]
        for x in tau:
            T.append(T[-1] + x)

        def mix(sa, sb, w):
            return {bn: (sa[bn][0].lerp(sb[bn][0], w), sa[bn][1].slerp(sb[bn][1], w)) for bn in sa}
        new = list(out)
        for j in range(1, n):
            tj = float(j)
            i = max(k for k in range(n) if T[k] <= tj)
            f_ = min(1.0, (tj - T[i]) / max(tau[i], 1e-6))
            new[a + j] = (out[a + j][0], mix(out[a + i][1], out[a + i + 1][1], f_))
        vb = []
        for i in range(a, b + 1):
            P.put(new[i][1])
            P._update()
            vb.append([P.head(b_).copy() for b_ in TRK])
        d2 = [max((vb[i + 1][k] - vb[i][k]).length for k in range(len(TRK))) for i in range(n)]
        print("retime: %s f%d-%d max step %.3f@%d -> %.3f@%d (tau %s)" % (name, a, b, max(d), a + 1 + d.index(max(d)), max(d2), a + 1 + d2.index(max(d2)),
                                                                     " ".join("%.2f" % x for x in tau)))
        return new

    def despike(name, out):
        if os.environ.get("NO_DESPIKE") or len(out) < 6:
            return out
        short = name[len(prefix) + 1:]
        n_ = len(out)
        tot_ = 0
        for pass_ in range(4):
            Pz, Sl = [], []
            for t_, s_ in out:
                P.put(s_)
                P._update()
                Pz.append([P.head(b_).copy() for b_ in SPK_B])
                Sl.append({sd: slot_w(sd).copy() for sd in SIDES if let_go(sd)})
            v = [[0.0] * len(SPK_B)] + [[(Pz[i][k] - Pz[i - 1][k]).length for k in range(len(SPK_B))] for i in range(1, n_)]
            flag = []
            for i in range(1, n_):
                for k in range(len(SPK_B)):
                    nb_ = [v[j][k] for j in (i - 2, i + 2) if 1 <= j < n_]
                    if (v[i][k] > SPK_V and v[i][k] > 1.8 * max(nb_ + [0.0])) or v[i][k] > SPK_ABS:
                        flag.append(i)
                        break
            if not flag:
                break
            wins = []
            for i in flag:
                a, b = max(0, i - 1 - SPK_R), min(n_ - 1, i + SPK_R)
                if wins and a <= wins[-1][1]:
                    wins[-1] = (wins[-1][0], b)
                else:
                    wins.append((a, b))
            # (k44, pops) a window never straddles a regrip window's end frame: it is split there, so the end
            # frames (the reversed grip's eased Balance meets the bound one) are kept as they are
            if REGRIP.get(short) and ev("rv_dsplit", 1):
                L_ = max(out[-1][0], 1e-6)
                ends_ = set()
                for w0_, w1_ in ((REGRIP[short][0], REGRIP[short][1]), (REGRIP[short][2], REGRIP[short][3])):
                    tn_ = [out[j_][0] / L_ for j_ in range(n_)]
                    ends_.add(max([j_ for j_ in range(n_) if tn_[j_] <= w0_ + 1e-6] or [0]))
                    ends_.add(min([j_ for j_ in range(n_) if tn_[j_] >= w1_ - 1e-6] or [n_ - 1]))
                sw_ = []
                for a, b in wins:
                    cut_ = [a] + sorted(e_ for e_ in ends_ if a < e_ < b) + [b]
                    sw_ += list(zip(cut_[:-1], cut_[1:]))
                wins = sw_
            print("despike %s pass %d windows %s" % (name, pass_, wins))
            for a, b in wins:
                if b - a < 2:
                    continue
                A_, B_ = out[a][1], out[b][1]
                # (the slam: only windows wholly inside the two-handed hold get
                # the left fist re-set; a window reaching into the fade keeps
                # the blend, or the hand would snap off the pole at its edge)
                tw_ = ev("tl_w", (0.03, 0.1, 0.86, 0.95))
                rp_ = all(tw_[1] <= out[x_][0] / max(out[-1][0], 1e-6) <= tw_[2] for x_ in (a, b))
                for j in range(a + 1, b):
                    u = (j - a) / float(b - a)
                    e = u * u * (3 - 2 * u)
                    cur_ = out[j][1]
                    snap = {bn: ((A_[bn][0].lerp(B_[bn][0], e), A_[bn][1].slerp(B_[bn][1], e)) if bn in A_ and bn in B_ else cur_[bn]) for bn in cur_}
                    P.put(snap)
                    P._update()
                    for sd, M in Sl[j].items():
                        set_slot(sd, M)
                    # (k44, pops) the reversed grip's clips: a frame whose right slot is held (bound in the fist,
                    # not let go in a regrip window) keeps its own slot binding, not a blend of the window ends'
                    # (one end can be a regrip frame's world-set slot: the Balance jumped at the window's end)
                    if REGRIP.get(short) and ev("rv_keep", 0) and "r" not in Sl[j] and "handslot.r" in cur_:
                        P.pb["handslot.r"].location = cur_["handslot.r"][0].copy()
                        P.pb["handslot.r"].rotation_quaternion = cur_["handslot.r"][1].copy()
                        P._update()
                    if short != "death":
                        for sd in SIDES:
                            if sd not in Sl[j]:
                                floor_slide(sd, TIPC.get(short, TIP))
                        legs_clear(short)
                        # (gate B part 6) the slam's left fist set back on the
                        # re-blended pole (a blend of two grips is off the pole)
                        if rp_ and ev("tl_despike", 1.0) > 0.0:
                            # (the grip searched from where it held in the frames
                            # the window blends between, not from the clip's end)
                            def near_(t0_):
                                k_ = min(SLID_D, key=lambda x_: abs(x_ - t0_)) if SLID_D else None
                                return SLID_D[k_] if k_ is not None and abs(k_ - t0_) < 0.012 else None
                            da_ = near_(out[a][0] / max(out[-1][0], 1e-6))
                            db_ = near_(out[b][0] / max(out[-1][0], 1e-6))
                            SLID_[4] = (da_ + (db_ - da_) * e) if (da_ is not None and db_ is not None) else None
                            two_l(short, out[j][0] / max(out[-1][0], 1e-6), full_only=True)
                    lows = body_lows()
                    lo_ = min(lows.values()) if lows else 0.0
                    if lo_ < 0.0:
                        P.shift(0, 0, 0.002 - lo_)
                        P._update()
                        for sd, M in Sl[j].items():
                            set_slot(sd, M)
                    out[j] = (out[j][0], {bn: (P.pb[bn].location.copy(), P.pb[bn].rotation_quaternion.copy()) for bn in cur_})
                tot_ += b - a - 1
        print("despike: %s %d frames re-blended; legs_clear turned the Balance on %d frames; dry %d frames worst %.3f" % (name, tot_, LC_N[0], len(LC_DRYN), max(LC_DRYN + [0.0])))
        del LC_DRYN[:]
        LC_N[0] = 0
        return out

    def _segd(X_, a_, b_):
        ab_ = b_ - a_
        t_ = _np.clip(((X_ - a_) @ ab_) / max(1e-9, ab_ @ ab_), 0.0, 1.0)
        return _np.linalg.norm(X_ - (a_ + t_[:, None] * ab_), axis=1)

    TILT = tuple(ev("ac_tilt", (12.0,)))
    SLV = float(ev("ac_slv", 0.1))   # (the bell sleeve round the forearm, m)

    def arm_clear(side="r", rng=(0, 15, -15, 30, -30), hr=0.13, tilt=True):
        """(gate B prop_gate: Balance through own forearm) the hand spun about the
        pole (spin_hand) to the turn whose crossbar, chains and pans keep out of
        his own forearm and upper arm (the sleeve) and his chest; ties go to the
        smallest turn"""
        P._update()
        pp_ = pts(side)[::5]
        if not len(pp_):
            return
        H_ = _np.c_[pp_, _np.ones(len(pp_))]
        Wm = P.rig.matrix_world
        def j(b, t=False):
            pb_ = P.pb[b]
            return _np.array((Wm @ (pb_.tail if t else pb_.head))[:])
        best_ = None
        # (gate B 2) and the hand tipped a little (TILT deg, four ways) on the
        # wrist: the pole off the bell sleeve; a tip costs a little score
        M0_ = slot_w(side)
        ax0_ = (M0_.to_3x3() @ V(0, 1, 0)).normalized()
        e1_ = ax0_.orthogonal().normalized()
        e2_ = ax0_.cross(e1_).normalized()
        tilts = [(0.0, None)] + ([(tt_, e_) for tt_ in TILT for e_ in (e1_, -e1_, e2_, -e2_)] if tilt else [])
        snap_ = P.pb["hand." + side].matrix_basis.copy()   # (aim_prop and spin_hand turn only the hand)
        for tt_, e_ in tilts:
            P.pb["hand." + side].matrix_basis = snap_.copy()
            P._update()
            if tt_:
                aim_prop(side, (0, 1, 0), (ax0_ * math.cos(math.radians(tt_)) + e_ * math.sin(math.radians(tt_))), tt_ + 1.0)
            for d_ in rng:
                spin_hand(side, d_)
                X_ = (H_ @ _np.array(slot_w(side)).T)[:, :3]
                wr_, el_, sh_ = j("hand." + side), j("lowerarm." + side), j("upperarm." + side)
                f7_ = wr_ + (el_ - wr_) * min(1.0, 0.07 / max(1e-6, _np.linalg.norm(el_ - wr_)))
                sc_ = int((_segd(X_, f7_, el_) < SLV).sum() + (_segd(X_, el_, sh_) < 0.09).sum()
                          + (_segd(X_, j("spine"), j("chest", True)) < 0.17).sum() + 2 * (_segd(X_, j("head"), j("head", True)) < hr).sum())
                sc_ += 0.4 * tt_
                spin_hand(side, -d_)
                if best_ is None or sc_ < best_[0]:
                    best_ = (sc_, d_, tt_, e_)
        P.pb["hand." + side].matrix_basis = snap_.copy()
        P._update()
        if best_[2]:
            aim_prop(side, (0, 1, 0), (ax0_ * math.cos(math.radians(best_[2])) + best_[3] * math.sin(math.radians(best_[2]))), best_[2] + 1.0)
        spin_hand(side, best_[1])

    FOOTC = float(ev("foot_c", 0.045))

    def foot_set(clear=None, smax=0.3):
        """the Balance slid along itself through his fist (at most smax m)
        until its spiked foot stands `clear` above the floor (standing staff)"""
        clear = FOOTC if clear is None else clear
        P._update()
        M_ = slot_w("r")
        ax_ = (M_.to_3x3() @ V(0, 1, 0)).normalized()
        if ax_.z > 0.75:
            s_ = -(prop_low("r") - clear) / ax_.z
            slide("r", max(-smax, min(smax, s_)))

    # (step 1) the cradle: the ledger against his left breast, his forearm
    # under it and the hand under its foot (concept O concept.jpg)
    RL = dict(a=ev("rl_a", 8.0), e=ev("rl_e", 74.0), o=ev("rl_o", 0.36), fo=ev("rl_fo", -0.64))

    def cradle(da=0.0, de=0.0, **kw):
        k = dict(RL, **kw)
        sag("l", k.pop("a") + da, k.pop("e") + de, wr=ev("rl_wr", -12.0), **k)
        fingers(P, "l", ev("rl_curl", 0.55))
        LASTA["l"] = LASTA["l"][:2] + ("cradle",)

    # the open ledger held up before him in the left palm (ledger, tithe)
    def book_l(k=0.0, up=0.0):
        vec("l", (0.28, -0.35 - 0.05 * up, -0.85 + 0.2 * up), ev("bk_l", (-0.36, -0.9, 0.12)), wr=-18)
        fingers(P, "l", 0.45)

    # --- (olivier) step 1 mounts: solved on his ready / cradle / writing poses
    def mount_report():
        """OL_MOUNT=1: the mob_models held transforms for the cradled ledger,
        the open ledger and the quill, from target placements on the posed
        hands; and the Balance's spin on its pole that keeps the pans readable
        and clear of him. Printed, not written."""
        conv = Matrix.Rotation(-math.pi / 2, 4, "X")

        def euler_of(L):
            e_ = L.to_3x3().normalized().to_euler("ZXY")
            return [round(math.degrees(e_.x), 2), round(math.degrees(e_.y), 2), round(math.degrees(e_.z), 2)]

        def local_of(side, T, sc):
            L = slot_w(side).inverted() @ T @ conv.inverted()
            return [round(c, 4) for c in L.translation], euler_of(L)

        def frame(x, y, z, at):
            M = Matrix((V(*x).normalized(), V(*y).normalized(), V(*z).normalized())).transposed().to_4x4()
            M.translation = V(*at)
            return M
        rest()
        P._update()
        print("MOUNTDBG B.U %.3f leg %.3f hand.l %s slot.l %s slot.r %s chest %s" % (B.U, B.leg, tuple(round(c, 3) for c in P.head("hand.l")),
              tuple(round(c, 3) for c in slot_w("l").translation), tuple(round(c, 3) for c in slot_w("r").translation),
              tuple(round(c, 3) for c in P.head("chest"))))
        # the closed ledger: front cover (+Y) to the camera, spine (its origin,
        # the book reaching -X from it) on his inner side, the book upright,
        # its top leaned back on his breast and rolled toward his left shoulder
        sl = slot_w("l").translation
        bx = V(*ev("lg_x", (-1.0, 0.0, 0.0)))
        tilt_b, roll_b = math.radians(ev("lg_tb", 12.0)), math.radians(ev("lg_rl", 12.0))
        zb = Matrix.Rotation(-roll_b, 3, "Y") @ Matrix.Rotation(-tilt_b, 3, "X") @ V(0, 0, 1)
        yb = V(0, -1, 0)
        xb = yb.cross(zb).normalized()
        yb = zb.cross(xb).normalized()
        ctr = V(*ev("lg_at", (0.0, 0.0, 0.0)))
        at = V(sl.x + ev("lg_dx", -0.12), sl.y + ev("lg_dy", 0.03), sl.z + ev("lg_dz", 0.24)) + ctr
        T = frame(xb, yb, zb, at)
        print("MOUNT olivier_ledger pos %s rot %s" % local_of("l", T, ev("lg_sc", 0.9808)))
        # the open ledger (read face +Y up toward his face, the pages' top +Z
        # away from him, origin under the spine's middle on his palm) and the
        # quill (nib down on the page, +Z up and back past his knuckles)
        lg_rest()
        P._update()
        sl = slot_w("l").translation
        yb = her(*ev("lo_y", (0.0, 0.5, 0.86)))
        zb = her(*ev("lo_z", (0.0, -0.86, 0.5)))
        xb = yb.cross(zb).normalized()
        T = frame(xb, zb.cross(xb), zb, sl + her(*ev("lo_at", (-0.03, -0.06, 0.11))))
        print("MOUNT olivier_ledger_open pos %s rot %s" % local_of("l", T, 0.9808))
        lg_write(0, 0.0)
        P._update()
        sr = slot_w("r").translation
        zq = her(*ev("qz", (-0.3, 0.35, 0.88))).normalized()
        yq = her(-1.0, 0.0, 0.0)
        yq = (yq - zq * yq.dot(zq)).normalized()
        xq = yq.cross(zq).normalized()
        T = frame(xq, yq, zq, sr + her(*ev("q_at", (0.0, -0.015, -0.01))))
        L_ = slot_w("r").inverted() @ T @ conv.inverted()
        print("MOUNT olivier_quill pos %s rot %s" % local_of("r", T, 1.0))
        nib = (L_.to_3x3() @ conv.to_3x3() @ V(0, 0, -1)).normalized()
        print("MOUNT q_nib %.4f %.4f %.4f" % tuple(nib))
        rest()
        P._update()
        # the Balance's spin on its pole (mob_models rot [0, a, 0]): the
        # crossbar across him, the inner pan in front, clear of his body
        pr = pts("r")
        dg = _bpy.context.evaluated_depsgraph_get()
        import mathutils.kdtree as _kd
        body = []
        BN = []
        for o in _bpy.data.objects:
            if o.type == "MESH" and o.parent == P.rig:
                gi_ = {g.index: g.name for g in o.vertex_groups}
                ev_ = o.evaluated_get(dg)
                m_ = ev_.to_mesh()
                for v, v0 in zip(m_.vertices, o.data.vertices):
                    g_ = max(v0.groups, key=lambda g: g.weight, default=None)
                    nm_ = gi_.get(g_.group, "") if g_ is not None else ""
                    if nm_.endswith(".r") and nm_.split(".")[0] in ("hand", "wrist", "handslot", "index_1", "index_2", "index_3", "middle_1",
                                                                    "middle_2", "middle_3", "ring_1", "ring_2", "ring_3", "pinky_1", "pinky_2",
                                                                    "pinky_3", "thumb_1", "thumb_2", "thumb_3", "forearm_tw", "lowerarm", "sleeve"):
                        continue
                    body.append(o.matrix_world @ v.co)
                    BN.append(nm_)
                ev_.to_mesh_clear()
        kd = _kd.KDTree(len(body))
        for i, p in enumerate(body):
            kd.insert(p, i)
        kd.balance()
        M_ = slot_w("r")
        h_ = next(h for h in _mm[prefix]["tripo"]["held"] if h["glb"].endswith("/olivier_balance.glb"))
        r0 = h_.get("rot", [0, 0, 0])
        for a_ in range(0, 360, 15):
            R_ = Matrix.Rotation(math.radians(a_ - r0[1]), 4, "Y")
            A_ = _np.array(M_ @ R_)
            W_ = pr[::7] @ A_[:3, :3].T + A_[:3, 3]
            fd_ = [(kd.find(V(*p)), p) for p in W_]
            (co_, ix_, dmin), pw_ = min(fd_, key=lambda x: x[0][2])
            near_ = sorted(set(BN[x[0][1]] + "@%.2f" % x[1][2] for x in fd_ if x[0][2] < 0.06))[:6]
            # the crossbar's direction (prop X) in the world
            cb = (M_.to_3x3() @ R_.to_3x3() @ (Matrix.Rotation(math.radians(r0[1]), 3, "Y") @ V(1, 0, 0))).normalized()
            print("MOUNT balance spin %3d: body min %.3f crossbar (%.2f %.2f %.2f) low %.3f at z %.2f %s %s" % (a_, dmin, cb.x, cb.y, cb.z, float(W_[:, 2].min()), pw_[2], BN[ix_], near_))

    def fist(side, k=1.0):
        """(k34) the right fist closed round the pole (the full-clip review: an
        open hand, fingers splayed on the staff in hook, interest, coins):
        the left fist's closed curl (two_l), keyed with the pose"""
        if not ev("fr_on", 1) or k <= 0.0:
            return
        import rig_a_grip as _RG
        import gmoves as _GM
        C_ = {"finger": tuple(ev("fr_fc", (76.0, 70.0, 54.0))), "thumb": tuple(ev("fr_tc", (50.0, 54.0, 42.0)))}
        P._update()
        for b_, kd_, k_ in _RG.bones(side):
            if b_ in P.pb:
                g0_ = _RG.GRIP[kd_][k_]
                P.pb[b_].rotation_mode = "QUATERNION"
                P.pb[b_].rotation_quaternion = _GM._finger_q(P, b_, kd_, g0_ + k * (C_[kd_][k_] - g0_))
        P._update()

    # --- his stance ------------------------------------------------------------
    def fist_r(k=1.0):
        fist("r", k)

    # (k34) Ledger Lines and Tithe: his LEFT fist holds the Balance upright at his left side (his
    # idle hold mirrored; mob_models stow on handslot.l), the open ledger lying on that forearm
    def bal_l(da=0.0, de=0.0, wup=0.0):
        k_ = dict(RR)
        k_["o"] = ev("bl_o", k_["o"])
        sag("l", k_.pop("a") + da, k_.pop("e") + de, **k_)
        up_ = her(ev("bl_lo", 0.25), 0.0, 1.0)
        if wup:
            # (k36, tithe) the pole stood up in the WORLD (his lean and turn no longer tip it across his robe)
            up_ = (V(up_.x * ev("bw_k", 0.3), up_.y * ev("bw_k", 0.3), 0.0) + V(0, 0, 1)).normalized()
        roll_to("l", up_, 75)
        turn_hand("l", up_, ev("bw_tl", 45.0) if wup else ev("rr_tl", 30.0))
        hand_true("l")
        fist("l")

    def spin_pole(side, deg):
        """(k38) the Balance turned about its own pole in the fist (the slot spun about the pole's axis
        line, the hand unmoved: a round pole turns in a closed fist without any change to the grip)"""
        if not deg:
            return
        P._update()
        M_ = slot_w(side)
        ax_ = (M_.to_3x3() @ V(0, 1, 0)).normalized()
        c_ = M_ @ V(0.04 if side == "l" else 0.04, 0.0, 0.01 if side == "l" else -0.01)
        set_slot(side, Matrix.Translation(c_) @ Matrix.Rotation(math.radians(deg), 4, ax_) @ Matrix.Translation(-c_) @ M_)

    BALP_ = []

    def BALP():
        if not BALP_:
            BALP_.append(held_pts(KEYS["r"]))
        return BALP_[0]

    CBL_ = []

    def cb_local():
        """the crossbar's direction in the r-slot frame (from the Balance's points: its top's widest spread)"""
        if not CBL_:
            X_ = _np.array(BALP())
            top_ = X_[X_[:, 1] > X_[:, 1].max() - 0.12]
            c_ = top_ - top_.mean(0)
            _, _, vt_ = _np.linalg.svd(c_[:, [0, 2]], full_matrices=False)
            CBL_.append(V(float(vt_[0][0]), 0.0, float(vt_[0][1])).normalized())
        return CBL_[0]

    def bal_hi(k=1.0):
        """(k38, the coordinator's ledger hold) the LEFT fist high on the planted Balance: at his chest, the arm
        out to his left front and clearly extended; the pole stood on the floor (foot tk_foot above it) leaning a
        little out, its crossbar turned (lh_cb deg from fore-aft toward outward) above his shoulder line, away
        from his head; the closed ledger is tucked under that arm (mob_models: chest mount, drawn in ledger)"""
        up_ = (V(0, 0, 1) + her(*ev("lh_lean", (0.1, 0.0, 0.0)))).normalized()
        tl_ = pt(*ev("lh_t", (0.66, -0.45, 0.02)))  # (k40) the fist 10 lower on the pole: closed round it, below the crossbar  # (k39) the left arm clearly extended
        fist_on("l", tl_, up_, V(0.8, 0.4, -0.4))
        hand_true("l")
        P._update()
        for _ in range(3):
            A_ = _np.array(slot_w("l") @ LH_L @ LH_R.inverted())
            lo_ = float((BALP() @ A_[:3, :3].T + A_[:3, 3])[:, 2].min())
            ax_ = (slot_w("l").to_3x3() @ V(0, 1, 0)).normalized()
            if abs(lo_ - ev("lh_foot", 0.012)) < 0.002:
                break
            slide("l", (ev("lh_foot", 0.012) - lo_) / max(0.3, ax_.z))
        # the crossbar turned about the pole to the wanted heading (in his chest's horizontal plane)
        A_ = slot_w("l") @ LH_L @ LH_R.inverted()
        ax_ = (slot_w("l").to_3x3() @ V(0, 1, 0)).normalized()
        cb_ = A_.to_3x3() @ cb_local()
        a_ = math.radians(ev("lh_cb", 20.0))
        want_ = her(math.sin(a_), -math.cos(a_), 0.0)
        cb_ = (cb_ - ax_ * cb_.dot(ax_)).normalized()
        want_ = (want_ - ax_ * want_.dot(ax_)).normalized()
        ang_ = math.degrees(math.atan2(ax_.dot(cb_.cross(want_)), cb_.dot(want_)))
        if ang_ > 90.0:
            ang_ -= 180.0
        if ang_ < -90.0:
            ang_ += 180.0
        spin_pole("l", ang_)
        fist("l", k)

    # (the right hold mirrored: pos (x, y, -z), rot [0, -90, 0] = D R diag(1, 1, -1) in the slot's pre-glTF frame)
    LH_L = (Matrix.Translation(V(0.04, ev("bl_sl", 0.0), 0.01)) @ Euler((0.0, math.radians(-90), 0.0), "ZXY").to_matrix().to_4x4())
    LH_R = (Matrix.Translation(V(0.04, 0.0, -0.01)) @ Euler((0.0, math.radians(90), 0.0), "ZXY").to_matrix().to_4x4())

    def book_pt(x, y, z):
        """a point on the open ledger lying on his left forearm (handslot.l frame: -x toward the elbow, +y up the pole)"""
        P._update()
        return slot_w("l") @ V(x, y, z)

    def base(drop=0.03, look=0.0, k=0.0, lean=1.0, turn=0.0, chest=-1.0, head=4.0):
        stand(P, B, drop=drop + 0.004 * k, lean=lean, chest=chest, head=(head, look, 0), width=1.0, l=(0.0, 0.03), r=(0.0, -0.03),
              yaw=6, turn=turn)

    def rest(look=0.0, k=0.0, sw=0.0, wk=None):
        base(look=look, k=k)
        ready_r(de=1.5 * k)
        cradle(da=1.5 * sw, de=2.0 * k)
        if wk is None:
            wings()
        else:
            breath_w(wk)

    def idle(t, ph):
        # the accountant's stillness: the breath, a slow look along his
        # ledger's line, the four wings easing out and in
        rest(look=5 * math.sin(ph), k=math.sin(ph * 2), sw=math.sin(ph + 1.0), wk=ph)
        breathe(P, 0.5 + 0.5 * math.sin(ph * 2))
    loop(P, prefix + "_idle", 3.6, idle, n=12)

    def walk(t, ph):
        # stately: a short measured step, the Balance carried upright, its
        # foot just off the floor, the ledger cradled
        walk_feet(P, B, t, stride=ev("w_st", 0.3) * B.U, lift=0.04 * B.U, width=1.0, yaw=6, drop=0.03, bob=0.008, sway=0.01,
                  lean=1, turn=2.5 * math.sin(ph), head=(4, -2 * math.sin(ph)))
        ready_r(da=2 * math.cos(ph), de=-1.5 * math.cos(ph))
        cradle(da=-2 * math.cos(ph), de=1.5 * math.cos(ph))
        wings(out=1.0 + 1.5 * math.sin(2 * ph), opn=2.0 + 2.0 * math.sin(2 * ph + 0.6), lopn=1.5 + 2.0 * math.sin(2 * ph + 1.0))
    loop(P, prefix + "_walk", 1.5, walk, n=16)

    # glide (his dash): crouch, one great downbeat of all four wings that
    # lifts him a hand off the floor, a short lean-forward glide, the landing
    GL_H = float(ev("gl_h", 0.13))

    def gl_pose(lift=0.0, ln=0.0, dr=0.03, wo=0.0, wf=0.0, wn=0.0, lo=0.0, trail=0.0):
        stand(P, B, drop=dr - lift / max(B.leg, 1e-3), lean=ln, chest=-2 + 0.3 * ln, head=(2 - 0.5 * ln, 0, 0), width=1.0,
              l=(0.0, 0.03 + 0.05 * trail), r=(0.0, -0.01 + 0.1 * trail), yaw=6, lz=0.3 * trail * lift / max(B.U, 1e-3),
              rz=0.6 * trail * lift / max(B.U, 1e-3))
        ready_r(da=-4 * trail, de=-6 * trail)
        cradle(de=4 * trail)
        wings(out=wo, fwd=wf, opn=wn, lout=lo)
    oneshot(P, prefix + "_glide", 1.1, [(0.0, lambda: rest()), (0.12, lambda: gl_pose(0.0, 6, 0.08, wo=-12, wf=-18, wn=-6)),
                                        (0.22, lambda: gl_pose(0.4 * GL_H, 10, 0.05, wo=10, wf=12, wn=20, trail=0.5)),
                                        (0.32, lambda: gl_pose(GL_H, 16, 0.03, wo=45, wf=22, wn=50, lo=8, trail=1.0)),
                                        (0.5, lambda: gl_pose(GL_H, 18, 0.03, wo=52, wf=6, wn=58, lo=10, trail=1.0)),
                                        (0.68, lambda: gl_pose(0.75 * GL_H, 16, 0.03, wo=48, wf=0, wn=55, lo=8, trail=0.9)),
                                        (0.82, lambda: gl_pose(0.0, 6, 0.08, wo=20, wf=-4, wn=22, trail=0.2)),
                                        (0.92, lambda: gl_pose(0.0, 2, 0.05, wo=6, wn=6)), (1.0, lambda: rest())])

    # turn: the head leads, then the chest and hips, a small step round of
    # each foot, the wings dragged a beat behind (the game turns his node)
    def tn_pose(h=0.0, c=0.0, st=0.0, wd=0.0):
        stand(P, B, drop=0.035, lean=1, chest=-1, turn=c, head=(4, h, 0), width=1.0, l=(0.03 * st, 0.03 + 0.05 * st),
              r=(0.02 * st, -0.03 - 0.05 * st), yaw=6)
        ready_r(da=2 * st)
        cradle(da=-2 * st)
        wings(out=2 + 3 * abs(wd), fwd=(-6 * wd, 6 * wd), opn=4 * abs(wd))
    oneshot(P, prefix + "_turn", 0.9, [(0.0, lambda: rest()), (0.18, lambda: tn_pose(22, 4, 0.0, 0.3)), (0.4, lambda: tn_pose(26, 16, 0.6, 1.0)),
                                       (0.62, lambda: tn_pose(14, 12, 1.0, 0.7)), (0.82, lambda: tn_pose(4, 4, 0.4, 0.2)), (1.0, lambda: rest())])

    # hit: rocked back, the head snapped back, the Balance arm thrown out and
    # up (the Balance kept upright), the ledger clutched in, the wings flared
    def h_rock():
        stand(P, B, drop=0.06, lean=-12, chest=-9, turn=12, width=1.05, l=(0.0, 0.09), r=(0.0, -0.02), yaw=6, head=(-16, -4, -7),
              shift=(0.0, 0.05))
        sag("r", 18, 82, o=0.95, upw=1.0)
        # (review k11) the Balance kept standing: its butt never swung down into the floor
        aim_prop("r", (0, 1, 0), her(-0.1, 0.0, 1.0), 45.0)
        foot_set(clear=0.12)
        cradle(da=2, de=0)
        wings(out=18, fwd=8, opn=22, lopn=18)
    oneshot(P, prefix + "_hit", 0.5, [(0.0, lambda: rest()), (0.26, h_rock), (1.0, lambda: rest())])

    # stagger: knocked off balance, the Balance tips away out of his loosened
    # fist, he leans after it and catches it, then stands it upright again
    def st_pose(k=0.0, tip=0.0, catch=1.0, lean=0.0):
        stand(P, B, drop=0.06 + 0.03 * k, lean=lean, chest=-4 * k, turn=10 * k, side=-5 * tip, width=1.08,
              l=(0.0, 0.08 * k), r=(-0.03 * k, -0.02 + 0.12 * k), yaw=6, head=(-10 * k + 8 * tip, -6 * tip, -6 * k))
        sag("r", 16 + 8 * tip, 84 - 10 * tip, o=0.62 + 0.4 * tip, upw=1.0)
        foot_set(clear=0.08)
        if tip:
            aim_prop("r", (0, 1, 0), her(-math.sin(math.radians(48 * tip)), -0.15 * tip, math.cos(math.radians(48 * tip))), 60.0)
            arm_clear()
        fingers(P, "r", catch)
        cradle(da=4 * k, de=3 * k)
        wings(out=10 + 20 * k, fwd=-6 * k + 10 * tip, opn=12 + 22 * k, lopn=10 + 18 * k)
    oneshot(P, prefix + "_stagger", 1.6, [(0.0, lambda: rest()), (0.1, lambda: st_pose(1.0, 0.0, 1.0, -12)),
                                          (0.24, lambda: st_pose(1.0, 0.55, 0.45, -6)), (0.36, lambda: st_pose(0.8, 1.0, 0.35, 4)),
                                          (0.48, lambda: st_pose(0.7, 0.85, 1.0, 6)), (0.62, lambda: st_pose(0.5, 0.3, 1.0, 2)),
                                          (0.8, lambda: st_pose(0.2, 0.0, 1.0, 0)), (1.0, lambda: rest())])

    # --- the Balance attacks -----------------------------------------------------
    # Two-Beat Sweep: the Balance swung flat at his right, then swept across
    # before him (pans flung out at its tilt: beat one), wound back over and
    # swept back across lower and later (beat two)
    def sw_pose(side=1.0, tl=50.0, k=1.0, hi=0.0, tn=0.0, lean=6.0, wl=0.0):
        # side +1: the Balance out at his right (the start / beat two's end),
        # -1: swept across to his left front (beat one)
        stand(P, B, drop=0.07, lean=lean, chest=2, turn=tn, width=1.1, l=(0.0, 0.06), r=(0.0, -0.08), yaw=6,
              head=(2, -10 * side, 0))
        if side > 0:
            # (gate B part 5) the fist held out off his right hip (the pole by the fist was in his robe)
            u_ = ev("sw_u", (0.75, -0.45, -0.3))
            vec("r", (u_[0], u_[1], u_[2] + 0.2 * hi), (0.8, -0.55, 0.05 + 0.25 * hi))
        else:
            vec("r", (0.25, -0.8, -0.35 + 0.15 * hi), (-0.25, -0.95, 0.05 + 0.2 * hi))
        d_ = her(SX("r") * side * math.sin(math.radians(tl)) * 0.92, -0.38 * math.sin(math.radians(tl)), math.cos(math.radians(tl)))
        aim_prop("r", (0, 1, 0), d_, 80.0)
        # (gate B part 4) out at his right the Balance is choked up through the
        # fist: the tilted pole's butt end short of his robe and legs
        slide("r", ev("sw_sl", 0.35) * max(0.0, side))
        arm_clear()
        fist_r()
        # (review k11) the ledger stays cradled in his left arm (a free hand left it floating)
        cradle(da=3 * wl, de=2 * k)
        wings(out=(12 + 14 * k * max(0, -side), 12 + 14 * k * max(0, side)), fwd=(10 * side, -10 * side), opn=16 + 14 * k)
    oneshot(P, prefix + "_sweep", 2.0, [(0.0, lambda: rest()), (0.14, lambda: sw_pose(1.0, 30, 0.3, 0.6, 22, 2, 0.6)),
                                        (0.27, lambda: sw_pose(1.0, 42, 0.6, 0.8, 30, 0, 1.0)),
                                        (0.32, tw(lambda: sw_pose(1.0, 42, 0.6, 0.8, 30, 0, 1.0), lambda: sw_pose(-1.0, 55, 1.0, 0.5, -26, 10, 0.4), 0.5)),
                                        (0.36, lambda: sw_pose(-1.0, 55, 1.0, 0.5, -26, 10, 0.4)),
                                        (0.44, lambda: sw_pose(-1.0, 50, 0.8, 0.6, -32, 8, 0.6)),
                                        (0.54, lambda: sw_pose(-1.0, 35, 0.5, 1.0, -20, 2, 1.0)),
                                        (0.62, tw(lambda: sw_pose(-1.0, 35, 0.5, 1.0, -20, 2, 1.0), lambda: sw_pose(1.0, 60, 1.0, 0.0, 26, 12, 0.2), 0.5)),
                                        (0.66, lambda: sw_pose(1.0, 60, 1.0, 0.0, 26, 12, 0.2)),
                                        (0.74, lambda: sw_pose(1.0, 52, 0.8, 0.1, 30, 8, 0.4)),
                                        (0.88, tw(lambda: sw_pose(1.0, 30, 0.4, 0.3, 12, 3, 0.5), lambda: rest(), 0.5)), (1.0, lambda: rest())])

    # Weighing Slam: the ledger to his belt, both hands up the pole, the
    # Balance raised high at his right front, rising on it; then slammed down
    # ahead so a pan crashes on the foe's side; he holds, then stands it up
    def sl_up(k=0.0):
        stand(P, B, drop=0.03 - 0.02 * k, lean=-4 * k, chest=-6 * k, width=1.06, l=(0.0, 0.05), r=(0.0, -0.06), yaw=6, turn=-8 * k,
              head=(-12 * k, 6 * k, 0))
        # (k34) the left fist out on his left (sl_lx 0.13 -> 0.3): the pole tilted, its pans clear of his head (8.1 cm) and wings (20 cm)
        # (k36) t35r adopted: the right fist out (-0.36) and lower, the left nearer his middle, the Balance slid 0.65 m up
        # through both fists (crossbar and pans beside his right shoulder); hand turns pivot on the fist (piv_), not the slid slot
        # raised in both fists in front of his right brow, the pole near upright (head above and behind him),
        # its foot out in front: never across his face
        two_hands(pt(ev("sl_rx", -0.36) - ev("sl_rxk", 0.06) * k, ev("sl_ry", -0.32) + 0.02 * k, ev("sl_rz", 0.22) + ev("sl_rzk", 0.24) * k),
                  pt(ev("sl_lx", 0.10) + 0.02 * k, ev("sl_ly", -0.42), ev("sl_lz", -0.2) + ev("sl_lzk", 0.12) * k))
        slide("r", ev("sl_sl", 0.65) * k ** ev("sl_slp", 1.0))
        spin_hand("r", ev("sl_spin", 0.0) * k)
        arm_clear(rng=tuple(ev("sl_rng", (0, 10, -10, 20, -20))), hr=0.24, tilt=False)
        wings(out=-8 - 10 * k, fwd=-14 * k, opn=-4 + 30 * k, lopn=20 * k)

    def sl_down(k=0.0, br=0.0):
        stand(P, B, drop=0.1 + 0.03 * k, lean=22 + 6 * k - 3 * br, chest=8 + 4 * k, width=1.12, l=(0.0, 0.1), r=(0.0, -0.14), yaw=6,
              turn=10, head=(10, -10, 0))
        # (gate B part 4/5) the left fist further out and forward: the pole's butt end clear of his robe (part 5: -0.85, his left thigh)
        two_hands(pt(-0.34, -0.72 - 0.05 * k, -0.18 - 0.1 * k + 0.06 * br), pt(ev("sd_lx", 0.18), ev("sd_ly", -0.85), -0.36 - 0.06 * k))
        # (gate B part 4: the pole's butt was 0.1 m into his hip in the hold) the
        # Balance slid forward through both fists, its butt clear of him
        slide("r", ev("sd_sl", 0.42))
        wings(out=40 + 6 * k, fwd=26 + 6 * k, opn=46 + 8 * k, lout=4, lopn=40)
    # (gate B part 4, pops) the down-swing spread over 0.32..0.46 (was 0.38..0.46: 0.3 m a frame at the hands)
    # (k37) the down-swing's in-between keys as params (time, blend): k36 (0.36, 0.3), (0.41, 0.75) gave handslot.r 0.156 m/frame @42
    SLK_ = [(t_, tw(lambda: sl_up(1.0), lambda: sl_down(0.0), w_)) for t_, w_ in ev("sl_keys", ((0.36, 0.3), (0.41, 0.75)))]
    # (k47, review r5 HIGH 1: the ledger popped from his hand to his hip and back) the left hand carries the
    # ledger down to his left hip (the under-arm carry: forearm forward at his side, the book standing on it
    # against his hip) and hangs it on his belt hook there (mob_models: the hip-hook ledger, swap window
    # SL_HOOK frames 6..112: the same pose both ends), then goes to the pole; at the end it takes it back.
    def sl_tuck(fn):
        def f_():
            fn()
            sag("l", ev("tk_a", 0.0), ev("tk_e", 20.0), o=ev("tk_o", 0.35), fo=ev("tk_fo", 0.1), rout=ev("tk_rt", 90.0), wr=ev("tk_wr", 0.0))
            fingers(P, "l", ev("rl_curl", 0.55))
        return f_
    oneshot(P, prefix + "_slam", 2.0, [(0.0, lambda: rest()), (0.1, lambda: sl_up(0.3))]
                                      + ([(REGRIP["slam"][1], lambda: sl_up(0.55))] if "slam" in REGRIP else []) + [(0.22, lambda: sl_up(0.85)), (ev("sl_t1", 0.3), lambda: sl_up(1.0))]
                                      + SLK_ + [(HIT + 0.04, lambda: sl_down(1.0)),
                                       (0.54, lambda: sl_down(1.0, 1.0)), (0.62, lambda: sl_down(0.8, 0.0)),
                                       (0.74, tw(lambda: sl_down(0.6), lambda: sl_up(0.3), 0.5))]
                                       + ([(REGRIP["slam"][3], tw(lambda: sl_up(0.3), lambda: rest(), 0.25))] if "slam" in REGRIP else []) + [(0.88, tw(lambda: sl_up(0.2), lambda: rest(), 0.6)),
                                       (1.0, lambda: rest())])

    # Collection Hook: the Balance drawn back, thrust out at the foe (a pan's
    # chain whips out to hook him), held, then hauled hard back to him
    def hk_draw(k=0.0):
        stand(P, B, drop=0.06, lean=-4, chest=-3, width=1.06, l=(0.0, 0.08), r=(0.0, -0.12), yaw=6, turn=18 + 6 * k, head=(2, -10, 0))
        vec("r", (0.85, 0.05 + 0.1 * k, -0.35), (0.6, -0.4, 0.55 + 0.1 * k))
        aim_prop("r", (0, 1, 0), her(-0.35, 0.25 * k, 1.0), 60.0)
        arm_clear()
        cradle(da=-2 * k, de=2)
        fist_r()
        wings(out=6 + 6 * k, fwd=-10 * k, opn=8 + 6 * k)

    def hk_thrust(k=0.0):
        stand(P, B, drop=0.11, lean=ev("ht_lean", 19) + 3 * k, chest=6, width=1.14, l=(0.0, 0.12), r=(0.0, -0.2), yaw=6, turn=-18, head=(-6, 8, 0))
        vec("r", ev("ht_u", (0.55, -0.85, 0.02)), (ev("ht_lx", 0.3), -0.95, ev("ht_lz", 0.06) + 0.03 * k))
        # (k47, review r5 HIGH 5: the Balance swept across his torso and face) the thrust further forward and lower
        aim_prop("r", (0, 1, 0), her(*ev("ht_dir", (-0.3, -0.9, 0.34))), 80.0)
        slide("r", ev("hk_sl", 0.25))
        arm_clear()
        cradle(da=3, de=3)
        fist_r()
        wings(out=24, fwd=22, opn=30, lopn=26)

    def hk_haul(k=0.0):
        stand(P, B, drop=0.07, lean=-12 - 3 * k, chest=-7, width=1.08, l=(0.0, 0.08), r=(0.0, -0.06), yaw=6, turn=16, head=(-6, -8, 0))
        vec("r", ev("hh_u", (0.7, 0.4, -0.55)), ev("hh_l", (0.85, 0.3, 0.3)))  # (k39) hauled further back; (k49, r5 HIGH: the raised fist swung the upper pan over his forehead) the fist hauled out low at his right side, under his shoulder
        # (gate B part 4: the crossbar and a pan's chain were through his sleeve
        # at the end of the haul) the Balance's head leant further out
        aim_prop("r", (0, 1, 0), her(-ev("hh_out", 0.9), 0.35, 1.0), 60.0)
        arm_clear()
        cradle(da=-6, de=2)
        fist_r()
        wings(out=(14 + 6 * k, ev("hh_wo", 30.0)), fwd=(-16 - 6 * k, ev("hh_wf", -30.0)), opn=(20, ev("hh_wn", 20.0)), lopn=(16, ev("hh_lwn", 16.0)), lout=(0, ev("hh_lwo", 0.0)),
              lfwd=(-16 - 6 * k, ev("hh_lwf", -30.0)))
    def hk_home():
        # (gate B part 5: on the way home the slerped wrist swung the pole up
        # through his sleeve, f96-101) a solved in-between: near the rest, the
        # Balance still leant out off the forearm, turned clear of it
        tween_a(lambda: hk_haul(1.0), lambda: rest(), ev("hm_w", 0.75))
        aim_prop("r", (0, 1, 0), her(-ev("hm_out", 0.3), ev("hm_fw", 0.15), 1.0), 60.0)
        spin_hand("r", ev("hm_spin", 45.0))
        if ev("hm_ac", 1):
            arm_clear()
        fist_r()
    def hk_mid():
        """(k47) the draw -> thrust in-between: the Balance swung out at his right side, its head off his face"""
        tween_a(lambda: hk_draw(1.0), hk_thrust, 0.5)
        aim_prop("r", (0, 1, 0), her(*ev("hm_dir", (-0.8, -0.45, 0.4))), 80.0)
        arm_clear()
        fist_r()
    oneshot(P, prefix + "_hook", 1.8, [(0.0, lambda: rest()), (0.16, hk_draw), (0.3, lambda: hk_draw(1.0)),
                                       (0.35, hk_mid), (0.4, hk_thrust), (0.52, lambda: hk_thrust(1.0)),
                                       (ev("hk_t1", 0.58), tw(lambda: hk_thrust(1.0), hk_haul, ev("hk_tw", 0.5))), (ev("hk_t2", 0.65), hk_haul), (0.72, lambda: hk_haul(1.0)),
                                       (0.86, tw(lambda: hk_haul(1.0), lambda: rest(), ev("hm_w0", 0.4))), (0.93, hk_home), (1.0, lambda: rest())])

    # Coin Spray: the Balance presented out before him, the beam tipped (the
    # pans pour), swept from his right across to his left, then righted
    def cs_pose(sw=0.0, tip=0.0, k=1.0):
        # sw: -1 his right .. +1 his left; tip: the pole tilted (the beam tipped) toward the sweep
        stand(P, B, drop=0.07 + 0.02 * k, lean=ev("cs_lean", 8.0) + ev("cs_leank", 4.0) * k, chest=ev("cs_chest", 4.0), width=1.1, l=(0.0, 0.05), r=(0.0, -0.1), yaw=6, turn=-22 * sw,
              head=(8, 14 * sw, 0), side=6 * sw)
        vec("r", (0.65 - 0.4 * sw, -0.72, -0.05 + 0.2 * k), (0.3 - 0.55 * sw, -0.9, 0.35 + 0.15 * k))
        aim_prop("r", (0, 1, 0), her(SX("r") * (-sw) * math.sin(math.radians(tip)) * 0.0 + math.sin(math.radians(tip)) * (-0.2 + sw),
                                     -0.25, math.cos(math.radians(tip))), 70.0)
        arm_clear()
        # (k34) the pole's butt off the floor (it trailed along it): slid up through the fist
        slide("r", ev("cs_sl", 0.15) * k)
        cradle(da=2 * k, de=2)
        fist_r()
        wings(out=(20 + 12 * max(0.0, sw), 20 + 12 * max(0.0, -sw)), fwd=(8, ev("cs_rwf", 8.0)), opn=(26, ev("cs_rwn", 26.0)), lopn=22)
    oneshot(P, prefix + "_coins", 1.7, [(0.0, lambda: rest()), (0.18, lambda: cs_pose(-0.8, 10, 0.5)), (0.32, lambda: cs_pose(-1.0, 34, 1.0)),
                                        (HIT + 0.06, lambda: cs_pose(-0.1, 52, 1.0)), (0.6, lambda: cs_pose(0.6, 56, 1.0)),
                                        (0.7, lambda: cs_pose(1.0, 50, 1.0)), (0.8, lambda: cs_pose(0.8, 8, 0.7)),
                                        (0.9, tw(lambda: cs_pose(0.6, 0, 0.5), lambda: rest(), 0.5)), (1.0, lambda: rest())])

    # Compound Interest: gathered low, then the Balance thrust up to the sky
    # at arm's length, his face raised, the wings lifted and spread; held
    # while the rain is called (a tremor), then home
    def ci_gather(k=0.0):
        stand(P, B, drop=0.07 + 0.03 * k, lean=8 * k, chest=6 * k, width=1.06, l=(0.0, 0.05), r=(0.0, -0.05), yaw=6, head=(14 * k, 0, 0))
        sag("r", 22 - 6 * k, 74 + 10 * k, o=ev("ci_o", 0.75), upw=1.0)
        foot_set(clear=0.05)
        cradle(de=2 * k)
        wings(out=-10 * k, fwd=-12 * k, opn=-6 * k, lopn=-6 * k)

    def ci_raise(k=0.0, tr=0.0):
        stand(P, B, drop=0.02, lean=-6 - 2 * k, chest=-8 - 2 * k + 1.5 * tr, width=1.08, l=(0.0, 0.05), r=(0.0, -0.05), yaw=6,
              head=(-24 - 4 * k + 2 * tr, 4 * tr, 0))
        # (k38, review fix3 r1: the crossbar and chains crossed his head on screen) the slam's hold: both fists
        # on the pole, the Balance raised beside his right shoulder, slid up through the fists (the ledger at his belt)
        two_hands(pt(ev("ci_rx", -0.55) - 0.02 * tr, ev("ci_ry", -0.30), ev("ci_rz", 0.30) - 0.12 * (1.0 - k) + 0.015 * tr),
                  pt(ev("ci_lx", 0.12), ev("ci_ly", -0.42), ev("ci_lz", -0.06)))
        slide("r", ev("ci_sl", 0.45))  # (k40) lower and further out: beside him from every view
        arm_clear(rng=tuple(ev("sl_rng", (0, 10, -10, 20, -20))), hr=0.24, tilt=False)
        fist_r()
        fist("l")
        wings(out=8 + 3 * tr, fwd=-10, opn=44 + 4 * tr, lopn=34 + 4 * tr)
    # (k38) wound up and set down through the slam's two-handed wind-up (sl_up): the Balance never crosses his face
    # (k40, review fix3 r2 HIGH A: from behind the wind-up laid the pan and crossbar across his head) ci_wu 0: the slam's
    # high wind-up (sl_up) is skipped; the Balance rises straight from his rest grip into the lowered two-fist hold
    CIW_ = [(0.12, lambda: sl_up(0.3)), (0.24, lambda: sl_up(0.85))] if ev("ci_wu", 0) else [(0.16, lambda: tw(lambda: rest(), lambda: ci_raise(0.0), ev("rv_ci_a", 0.3))())]
    def ci_take():
        """(k50, coordinator: the Compound Interest book went belt -> hand in ~3 frames, a teleport) his left hand,
        off the pole, reaches down to the closed ledger tucked at his left flank (tuck48's chest-socketed tuck) and
        takes it there: the slot set where tuck48 keys it for the tucked book (the book in his hand as it hangs); the post-pass (k50/tuck50.py) carries the book
        from this frame rigidly with the hand up into its cradle"""
        rest()
        to_slot("l", P.head("chest") + V(*ev("ci_tk_p", (0.398, -0.144, -0.647))), pole=V(0.8, 0.4, -0.4))
        P._update()
    CITK_ = [(ev("ci_tk_t", 0.94), ci_take)] if ev("ci_tk", 1) else []
    oneshot(P, prefix + "_interest", 2.4, [(0.0, lambda: rest())] + CIW_ + ([(REGRIP["interest"][1], lambda: ci_raise(0.0))] if "interest" in REGRIP else []) + [(0.32, lambda: ci_raise(0.0)),
                                           (0.38, ci_raise), (HIT + 0.08, lambda: ci_raise(1.0, 1.0)), (0.6, lambda: ci_raise(1.0, -1.0)),
                                           (0.7, lambda: ci_raise(1.0, 0.8)), (0.8, lambda: ci_raise(1.0, 0.0))] + ([(0.88, lambda: sl_up(0.6)),
                                           (0.94, tw(lambda: sl_up(0.2), lambda: rest(), 0.6))] if ev("ci_wu", 0) else ([(REGRIP["interest"][3], tw(lambda: ci_raise(0.0), lambda: rest(), ev("rv_ci_d", 0.7)))] + CITK_ if "interest" in REGRIP else [(0.9, tw(lambda: ci_raise(0.0), lambda: rest(), 0.5))])) + [(1.0, lambda: rest())])

    # Judgement of Worth: he rises off the floor, all four wings spread to
    # their widest, the Balance raised high at his right with its beam level,
    # the ledger held aloft at his left; a long hold, then he settles
    JW_H = float(ev("jw_h", 0.22))

    def clav_lift(side, deg):
        """(k47) the clavicle (shoulder bone) turned about his chest's fore-aft axis so the shoulder rises deg"""
        if not deg or "shoulder." + side not in P.pb:
            return
        P._update()
        b_ = P.pb["shoulder." + side]
        g_ = P.rig.matrix_world @ b_.head
        ax_ = F().R @ V(0, -1, 0)
        hw_ = P.rig.matrix_world @ b_.matrix
        z0_ = P.head("upperarm." + side).z
        for s_ in (1.0, -1.0):
            b_.matrix = P.rig.matrix_world.inverted() @ (Matrix.Translation(g_) @ Matrix.Rotation(math.radians(s_ * deg), 4, ax_) @ Matrix.Translation(-g_) @ hw_)
            P._update()
            if P.head("upperarm." + side).z > z0_ + 1e-4:
                return
        b_.matrix = P.rig.matrix_world.inverted() @ hw_
        P._update()

    def jw_pose(k=0.0, lift=0.0, dr=0.0):
        stand(P, B, drop=0.03 - lift * JW_H / max(B.leg, 1e-3), lean=-3 * k, side=ev("jw_side", 5.0) * k + 1.5 * dr, chest=-5 * k + 1.5 * dr, width=1.0, l=(0.0, 0.02), r=(0.0, -0.02),
              yaw=6, head=(-10 * k, 2 * dr, 0), lz=0.25 * lift * JW_H / max(B.U, 1e-3), rz=0.25 * lift * JW_H / max(B.U, 1e-3))
        ju_, jl_ = ev("jw_u", (0.95, -0.2, 0.5)), ev("jw_l", (0.62, -0.25, 0.85))  # (k39) the fist higher, clear of the wing at yaw 45
        # (k47, review r5 HIGH 4: the raised arm locked straight and frozen 1.9 s) the elbow bent ~20 deg (the
        # forearm nearer upright than the upper arm), the right clavicle lifted, and a slow sway (dr) through the arm
        jb_ = ev("jw_bend", (-0.12, -0.03, 0.12))  # (k48) -0.22 -> -0.12
        clav_lift("r", ev("jw_clav", 0.0) * k)  # (k48) 9 -> 0: shoulder_raise.r 144 > cap 140
        vec("r", (ju_[0] + 0.04 * dr, ju_[1] - 0.03 * dr, ju_[2] + 0.35 * k + 0.05 * dr),
            (jl_[0] + jb_[0] * k - 0.06 * dr, jl_[1] + jb_[1] * k, jl_[2] + 0.2 * k + jb_[2] * k + 0.04 * dr))
        aim_prop("r", (0, 1, 0), her(-0.12, 0.0, 1.0), 60.0)
        spin_hand("r", ev("jw_spin", 0.0) * k)  # (k39) crossbar kept off his head on screen (yaw 45: 71 -> 4 frames)
        # (review r3) the ledger lifted up out of its cradle (a sag pose like the
        # cradle's: the blends in and out never drop it through his waist or flip it)
        cradle(da=ev("jl_da", 0.0) * k, de=ev("jl_de", 0.0) * k)
        wings(out=(60 * k + 1.5 * dr, ev("jw_ro", 75.0) * k + 1.5 * dr), fwd=(8 * k, ev("jw_rf", -35.0) * k), opn=(62 * k + 2 * dr, ev("jw_rn", 62.0) * k + 2 * dr), lout=(12 * k, ev("jw_rlo", 12.0) * k),
              lfwd=(22 * k, ev("jw_rlf", -25.0) * k), lopn=66 * k + 2 * dr)
    oneshot(P, prefix + "_judgement", 3.2, [(0.0, lambda: rest()), (0.14, lambda: jw_pose(0.25, 0.0)), (0.28, lambda: jw_pose(0.7, 0.5)),
                                            (HIT, lambda: jw_pose(1.0, 1.0)), (0.45, lambda: jw_pose(1.0, 1.0, -0.7)), (0.55, lambda: jw_pose(1.0, 1.0, 1.0)),
                                            (0.67, lambda: jw_pose(1.0, 1.0, -1.0)), (0.78, lambda: jw_pose(1.0, 1.0, 0.6)),
                                            (0.84, lambda: jw_pose(0.6, 0.4)), (0.9, tw(lambda: jw_pose(0.25, 0.0), lambda: rest(), 0.35)),
                                            (0.95, tw(lambda: jw_pose(0.25, 0.0), lambda: rest(), 0.8)), (1.0, lambda: rest())])

    # --- the ledger clips: the Balance stood beside him (stowed upright at
    # his right), the open ledger in his left palm, the quill in his right
    QNIB = V(*ev("q_nib", (0.2593, -0.9377, -0.2312)))

    def lg_base(k=0.0, look=-18.0, o=0.0):
        stand(P, B, drop=0.035 + 0.02 * o, lean=3 + ev("lo_lean", 4.0) * o, chest=4 + ev("lo_chest", 0.0) * o, width=1.0, l=(0.0, 0.03), r=(0.0, -0.03), yaw=6, head=(-look, 4 * k, 0), turn=ev("lg_turn", 0))

    def lg_rest():
        lg_base()
        bal_hi()
        # (gate B) the quill hand low at his right side, out of the open book
        vec("r", ev("lr_u", (0.45, -0.15, -0.88)), ev("lr_l", (0.14, -0.75, 0.55)))
        fist("r", ev("lq_fk", 1.0))
        wings()

    def ti_rest():
        """(k38) the Tithe's start: the k37 rest of the ledger clips (Balance at his left hip, quill hand low)"""
        lg_base()
        bal_l()
        vec("r", ev("lr_u", (0.45, -0.15, -0.88)), ev("lr_l", (0.14, -0.75, 0.55)))
        fingers(P, "r", 0.8)
        wings()

    def book_out(o):
        # (gate B part 6) the open ledger held OUT and UP toward the foe,
        # away from his chest (the flick read as idle at yaw 0, IoU 0.76)
        if o <= 0.0:
            return book_l()
        u0_, f0_ = V(0.28, -0.35, -0.85), V(*ev("bk_l", (-0.36, -0.9, 0.12)))
        u1_, f1_ = V(*ev("bo_u", (0.2, -0.9, -0.1))), V(*ev("bo_f", (-0.15, -0.7, 0.65)))
        vec("l", tuple(u0_.lerp(u1_, o)), tuple(f0_.lerp(f1_, o)), wr=-18)
        fingers(P, "l", 0.45)

    def lg_write(line=0, u=0.0, flick=0.0):
        # the quill across the page at line `line` (0..2), u 0..1 along it,
        # then flicked up and out at the line's end
        o_ = ev("lo_w", 0.6) + (1.0 - ev("lo_w", 0.6)) * flick
        lg_base(k=u, look=-20 - 2 * line + ev("lo_look", 14.0) * o_, o=o_)
        bal_hi()
        # (k34) the lines written in the air before his right breast (no reach across to the book on
        # his left forearm: arm_across.r cap 0), each flicked out to his right
        tgt = pt(ev("lw_ax", -0.12) - ev("lw_au", 0.22) * u, ev("lw_ay", -0.55), ev("lw_az", -0.12) - 0.07 * line + 0.1 * flick)
        # (k34) the flick opens the pose: the quill hand out to his right, off the book (no arms folded over the chest)
        tgt = tgt + F().R @ V(*[c_ * flick for c_ in ev("fl_out", (-0.45, -0.12, 0.08))])
        vec("r", (0.5, -0.45, -0.75), (-0.2, -0.9, 0.35))
        to_slot("r", tgt, pole=V(-0.8, 0.4, -0.4))
        # (k36) the hand and nib turned only as far as his wrist allows (k34b: wrist.r 39 > 35 on 27
        # frames): the hand eased back toward the forearm's line until the wrist is inside its cap
        snw_ = P.pb["hand.r"].matrix_basis.copy()
        fa_ = (P.pb["lowerarm.r"].tail - P.pb["lowerarm.r"].head).normalized()
        fa_ = (P.rig.matrix_world.to_3x3() @ fa_).normalized()
        hd_ = (F().R @ V(0.2, -0.8, -0.5 + 0.6 * flick)).normalized()
        for w_ in (1.0, 0.85, 0.7, 0.55, 0.4, 0.25, 0.1, 0.0):
            P.pb["hand.r"].matrix_basis = snw_.copy()
            P._update()
            P.aim("hand.r", fa_.slerp(hd_, w_) if w_ < 1.0 else hd_)
            P._update()
            if w_ > 0.0:
                aim_prop("r", tuple(QNIB), F().R @ V(-0.1 - 0.15 * flick, -0.8 + 0.3 * flick, -0.6 + 0.5 * flick), 60.0 * w_)
            if HD_.measure(P.pb).get("wrist.r", 0.0) <= Q.CAPS["wrist"] - ev("lw_wm", 2.0):
                break
        fist("r", ev("lq_fk", 1.0))
        wings(out=2 + ev("lo_wo", 0.0) * flick, opn=3 + ev("lo_wp", 0.0) * flick)
    LGK = [(0.0, lg_rest), (0.12, lambda: lg_write(0, 0.0)), (0.2, lambda: lg_write(0, 0.0))]
    for i_, h_ in enumerate((0.36, 0.56, 0.76)):
        LGK += [(h_ - 0.1, lambda i_=i_: lg_write(i_, 0.15)), (h_ - 0.03, lambda i_=i_: lg_write(i_, 0.85)),
                (h_, lambda i_=i_: lg_write(i_, 1.0, 1.0)), (h_ + 0.05, lambda i_=i_: lg_write(i_, 1.0, 0.6))]

    # Tithe: the quill drawn back by his ear, then levelled at the foe at
    # arm's length; then the ledger snapped shut against his breast
    def bal_t():
        """(k47, review r5 HIGH 3: the open ledger at his cheek, a pan over his head) the Tithe's left fist lower
        and out before his left breast: the open ledger on that forearm at his chest, forward of it; the Balance's
        foot kept on the floor (slid through the fist), its crossbar turned fore-aft (pans off his head)"""
        bal_l(da=ev("tb_da", 22.0), de=ev("tb_de", -38.0), wup=1.0)
        P._update()
        for _ in range(3):
            A_ = _np.array(slot_w("l") @ LH_L @ LH_R.inverted())
            lo_ = float((BALP() @ A_[:3, :3].T + A_[:3, 3])[:, 2].min())
            ax_ = (slot_w("l").to_3x3() @ V(0, 1, 0)).normalized()
            if lo_ >= ev("tb_foot", 0.02) - 0.002:
                break
            slide("l", (ev("tb_foot", 0.02) - lo_) / max(0.3, ax_.z))
        A_ = slot_w("l") @ LH_L @ LH_R.inverted()
        ax_ = (slot_w("l").to_3x3() @ V(0, 1, 0)).normalized()
        cb_ = A_.to_3x3() @ cb_local()
        want_ = her(0.0, -1.0, 0.0)
        cb_ = (cb_ - ax_ * cb_.dot(ax_)).normalized()
        want_ = (want_ - ax_ * want_.dot(ax_)).normalized()
        ang_ = math.degrees(math.atan2(ax_.dot(cb_.cross(want_)), cb_.dot(want_)))
        ang_ = ang_ - 180.0 if ang_ > 90.0 else (ang_ + 180.0 if ang_ < -90.0 else ang_)
        spin_pole("l", ang_)
        fist("l")

    def pinch(side):
        """(k47) the quill pinched: index and thumb closed on it, the other fingers curled under"""
        import rig_a_grip as _RG
        import gmoves as _GM
        for b_, kd_, k_ in _RG.bones(side):
            if b_ not in P.pb:
                continue
            c_ = (48.0, 52.0, 30.0)[k_] if kd_ == "thumb" else ((40.0, 45.0, 25.0)[k_] if "index" in b_ else (80.0, 92.0, 60.0)[k_])
            P.pb[b_].rotation_quaternion = _GM._finger_q(P, b_, kd_, c_)
        P._update()

    def ti_draw(k=0.0):
        lg_base(k=0.0, look=-8)
        bal_t()
        vec("r", (ev("td_o", 0.6), 0.15, -0.2 + 0.4 * k), (0.2, -0.3, 0.95))
        aim_prop("r", tuple(QNIB), F().R @ V(0.0, -1.0, 0.25), 60.0)
        pinch("r")
        wings(out=4 + 6 * k, fwd=-8 * k, opn=6 + 8 * k)

    def ti_point(k=0.0):
        stand(P, B, drop=0.06, lean=ev("tp_lean", 12), chest=3, width=1.1, l=(0.0, 0.08), r=(0.0, -0.14), yaw=6, turn=ev("tp_turn", -24), head=(2, 10, 0))
        bal_t()
        vec("r", (0.25, -0.95, 0.22 + 0.03 * k), (0.12, -0.98, 0.22 + 0.03 * k))
        aim_prop("r", tuple(QNIB), F().R @ V(0.05, -1.0, 0.05), 80.0)
        pinch("r")
        wings(out=(34, 20), fwd=tuple(ev("tp_wf", (-8, 14))), opn=40, lopn=30)  # (k37) left wings less forward (26 -> -8): off the open ledger

    def ti_take():
        """(k34) the hand-off at the snap: the right fist closes on the pole above the left one; the
        Balance passes to it there (its slot set on the Balance as the left fist holds it: no jump)"""
        stand(P, B, drop=0.06, lean=6, chest=5, width=1.06, l=(0.0, 0.05), r=(0.0, -0.08), yaw=6, turn=-8, head=(10, 4, 0))
        # the left fist brings the pole before his middle, upright (no arm across), the right closes above it
        # (k36) upright in the world, its foot set on the floor (k34b: 4.8 cm under it at the hand-off)
        up_ = her(0.0, 0.0, 1.0).lerp(V(0, 0, 1), ev("tk_wup", 0.5)).normalized()
        tl_ = pt(*ev("tk_l", (0.06, -0.8, -0.12)))
        for _ in range(3):
            fist_on("l", tl_, up_, V(0.8, 0.4, -0.4))
            hand_true("l")
            fist("l")
            P._update()
            Ml_ = slot_w("l")
            A_ = _np.array(Ml_ @ LH_L @ LH_R.inverted())
            lo_ = float((BALP() @ A_[:3, :3].T + A_[:3, 3])[:, 2].min())
            if abs(lo_ - ev("tk_foot", 0.012)) < 0.003:
                break
            tl_ = tl_ + V(0, 0, ev("tk_foot", 0.012) - lo_)
        Ml_ = slot_w("l")
        ax_ = (Ml_.to_3x3() @ V(0, 1, 0)).normalized()
        fist_on("r", Ml_.translation + ax_ * ev("tk_up", 0.15), ax_, V(-0.8, 0.4, -0.4))
        hand_true("r")
        set_slot("r", Ml_ @ LH_L @ LH_R.inverted())
        fist("r")
        # (k38) the wings keyed here too (they were left at the rest fold: an upper wing rose over his head)
        wings(out=10, fwd=-6, opn=6, lopn=4)

    def post(fn):
        def f_():
            o_ = TNOW[0]
            TNOW[0] = 1.0
            fn()
            TNOW[0] = o_
        return f_

    def ti_snap(k=0.0):
        stand(P, B, drop=0.06, lean=4 + 3 * k, chest=6, width=1.06, l=(0.0, 0.05), r=(0.0, -0.06), yaw=6, turn=-4, head=(14, 0, 0))
        vec("l", (0.3, -0.38, -0.87), ev("ts_l", (-0.45, -0.88, 0.12)), wr=-30 - 30 * k)
        fingers(P, "l", 0.7)
        ready_r()
        fist("r")
        wings(out=-6 - 4 * k, fwd=-14, opn=-6, lopn=-4)
    def ti_rel():
        """(k37) after the hand-off the left hand lets go of the pole out to his left side (fingers open),
        then rises to his breast outside the pole (k36: it rose straight up through the pole and the right fist)"""
        ti_take()
        bal_l(wup=1.0)
        fingers(P, "l", ev("tr_fg", 0.25))
    def ti_part():
        """(k37) after the hand-off the right fist carries the Balance off to his right side first; the
        left hand stays where it held the pole, opened, and only then rises to his breast"""
        ti_take()
        ready_r()
        fist("r")
        fingers(P, "l", ev("tr_fg", 0.25))
    if ev("tr_on", 0.0) > 1.5:
        TIK_ = [(0.67, post(ti_take)), (ev("tr_t", 0.73), post(ti_part)), (ev("tr_t2", 0.79), post(tw(ti_part, lambda: ti_snap(1.0), 0.55))),
                (ev("tr_t3", 0.84), post(lambda: ti_snap(1.0)))]
    elif ev("tr_on", 0.0) > 0.0:
        TIK_ = [(0.67, post(ti_take)), (ev("tr_t", 0.71), post(ti_rel)), (ev("tr_t2", 0.77), post(tw(ti_rel, lambda: ti_snap(1.0), 0.55))),
                (ev("tr_t3", 0.83), post(lambda: ti_snap(1.0)))]
    else:
        TIK_ = [(0.67, post(ti_take)), (0.75, post(tw(ti_take, lambda: ti_snap(1.0), 0.55))), (0.81, post(lambda: ti_snap(1.0)))]
    def lg_meet():
        """(k41, coordinator: at the flick's end the Balance travels in a held arc, never loose between his hands)
        his rest hold (the Balance planted in his right fist, as the idle has it) with the LEFT fist still closed
        on its pole lm_d below the right one: both fists on the pole, the left slot keyed onto the right one's
        drawing (mob_models swaps the Balance to the right hand at lm_t, and the quill is put away there)"""
        rest()
        # both fists before his middle (the slam's two-handed hold, gentler): the pole from his left hip up
        # through the right fist, its head out to his right
        two_hands(pt(*ev("lm_r", (-0.3, -0.5, -0.08))), pt(*ev("lm_l", (0.1, -0.55, -0.3))))
        hand_true("l")
        fist("l")
        fist("r")
        P._update()
        set_slot("l", slot_w("r") @ LH_R @ LH_L.inverted())

    if ev("lg_ho", 2) == 2:
        LGK += [(ev("lm_t0", 0.86), tw(lambda: lg_write(2, 1.0, 0.3), lg_meet, 0.5)), (ev("lm_t", 0.92), lg_meet), (1.0, rest)]
    elif ev("lg_ho", 0):  # (k40 trial, not adopted: the right fist did not reach the pole at the take, 0.43 m)
        # (k40, review fix3 r2 MED: after the clip the closed book popped in at his hip while his hands blended to the
        # idle) the Tithe's hand-off ends the flick: the left fist brings the pole before his middle and the right closes
        # on it (Balance and quill swap 0.88, mob_models), then his left hand comes to his breast where the tucked book
        # passes into the cradle (swap 0.95): the clip ends in his rest, nothing left to blend.
        LGK += [(0.85, tw(lambda: lg_write(2, 1.0, 0.3), ti_take, 0.5)), (0.87, ti_take), (0.91, post(tw(ti_take, lambda: ti_snap(1.0), 0.55))),
                (0.95, post(tw(lambda: ti_snap(1.0), rest, 0.4))), (1.0, post(rest))]
    else:
        LGK += [(0.9, tw(lambda: lg_write(2, 1.0, 0.3), lg_rest, 0.5)), (1.0, lg_rest)]
    oneshot(P, prefix + "_ledger", 2.6, LGK)
    oneshot(P, prefix + "_tithe", 1.8, [(0.0, ti_rest), (0.16, ti_draw), (0.3, lambda: ti_draw(1.0)),
                                        (0.36, tw(lambda: ti_draw(1.0), ti_point, 0.5)), (HIT, ti_point), (0.55, lambda: ti_point(1.0)),
                                        (0.6, tw(lambda: ti_point(1.0), ti_take, 0.5)), (0.65, ti_take)] + TIK_ +
                                       [(0.9, post(tw(ti_snap, rest, 0.5))), (1.0, post(rest))])

    # phase change: the ledger raised high in his left hand, the wings drawn
    # tight; then slammed down into its cradle, a stamp, and the four wings
    # flare open
    def ph_raise(k=0.0):
        stand(P, B, drop=0.03, lean=-4 * k, chest=-6 * k, width=1.04, l=(0.0, 0.04), r=(0.0, -0.04), yaw=6, turn=8 * k, head=(-12 * k, -6, 0))
        ready_r(da=-4 * k)
        cradle(da=ev("pl_da", 0.0) * k, de=ev("pl_de", 0.0) * k)
        wings(out=-14 * k, fwd=-22 * k, opn=-10 * k, lopn=-8 * k)

    def ph_slam(k=0.0, tr=0.0):
        stand(P, B, drop=0.1 - 0.02 * k, lean=14 - 6 * k + 2 * tr, chest=10 - 4 * k, width=1.12, l=(0.0, 0.06), r=(0.0, -0.08), yaw=6,
              turn=-4, head=(16 - 6 * k, 2 * tr, 0))
        ready_r(da=-6, de=6)
        # (review r2) the Balance kept standing while he leans into the stamp
        aim_prop("r", (0, 1, 0), her(-0.08, 0.0, 1.0), 40.0)
        foot_set(clear=0.06)
        cradle(da=-4, de=0)
        wings(out=62 + 3 * tr, fwd=14 + 3 * tr, opn=64 + 4 * tr, lout=10, lfwd=18, lopn=66 + 4 * tr)
    oneshot(P, prefix + "_phase", 2.4, [(0.0, lambda: rest()), (0.14, lambda: ph_raise(0.5)), (0.3, lambda: ph_raise(1.0)), (0.36, lambda: ph_raise(1.0)),
                                        (0.4, tw(lambda: ph_raise(1.0), ph_slam, 0.6)), (HIT + 0.02, ph_slam), (0.52, lambda: ph_slam(0.6, 1.0)),
                                        (0.62, lambda: ph_slam(1.0, -1.0)), (0.74, lambda: ph_slam(1.0, 0.5)),
                                        (0.88, tw(lambda: ph_slam(1.0), lambda: rest(), 0.55)), (1.0, lambda: rest())])

    if os.environ.get("OL_MOUNT"):
        mount_report()
