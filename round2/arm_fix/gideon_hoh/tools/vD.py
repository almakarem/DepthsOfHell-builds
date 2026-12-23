"""vD.py DUMP.npz GLB : throw option D. The whole right arm turned about the shoulder about ONE axis fixed in the CHEST's frame
(glTF chest node; swivel.py AXIS), angle per frame = a smooth single-peak profile over f43-60 (eases of >= 4 frames each side)
that clears the hammer from the helm by 3 cm at gp_face/gp_fl/gp_fr/game (front points) and game2d (any depth) on every frame,
plus the 3D gap hammer -> helm verts. Prints the best axes with their profiles (swivel spec) and the fist move at the release f56."""
import sys, os; sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2], 'gideon_hoh_throw', '40', '62']
sys.path.insert(0, 'E:/armfix_work/gideon_hoh/tools')
exec(open('E:/armfix_work/gideon_hoh/tools/vtilt.py').read().split("if __name__ == '__main__':")[0])
VW = ('gp_face', 'gp_fl', 'gp_fr', 'game')
def body(f):
    b = np.radians(float(D['base%d' % f])); fw = np.array([np.sin(b), -np.cos(b), 0.]); up = np.array([0, 0, 1.]); rt = np.cross(fw, up)
    return np.stack([rt, up, fw], 1)
def g2b(v): return np.array([v[0], -v[2], v[1]])
def axw(f, a):   # chest-local glTF axis -> Blender world
    return g2b(qrot(wr[f, ix['chest']], np.asarray(a, float)))
def evalf(f, R, full=False):
    c, X, ph, V = PRE[f]; s = bl(wp[f, ix['upperarm.r']]); Y = s+(X-s)@R.T; out = {}
    for v in VW + ('game2d',):
        d, r, u, Hh = V['game' if v == 'game2d' else v]; P = np.stack([Y@r, Y@u], 1)
        if v == 'game2d': out[v] = sdist(Hh, P).min()
        else:
            fr = (Y-c)@d > 0; out[v] = sdist(Hh, P[fr]).min() if fr.any() else 9.0
        if not full and out[v] < 0.03: break
    if full:
        Hd = D['H%d' % f]; Yd = Y[::4]; m3 = 9.0
        for a in range(0, len(Yd), 400): m3 = min(m3, np.sqrt(((Yd[a:a+400, None]-Hd[None, ::2])**2).sum(-1)).min())
        out['3d'] = m3; out['fist'] = np.linalg.norm((s+(ph-s)@R.T)-ph)
    return out
def ok(f, a, th): return min(evalf(f, qm(axang(axw(f, a), np.array(float(th))))).values()) >= 0.03
MUST = [f for f in FR if min(evalf(f, np.eye(3), True)[v] for v in VW + ('game2d',)) < 0.03]
print('source frames under 3 cm:', MUST, flush=True)
N = 260; k = np.arange(N)+0.5; ph_ = np.arccos(1-2*k/N); th_ = np.pi*(1+5**0.5)*k
AXS = np.stack([np.cos(th_)*np.sin(ph_), np.sin(th_)*np.sin(ph_), np.cos(ph_)], 1)
cand = []
for a in AXS:
    bb = body(50).T @ axw(50, a)
    if abs(bb[0]) < 0.5: continue   # mostly about his right axis (lay-back), as the C search found
    need = {}
    for f in MUST:
        got = None
        for th in range(2, 36, 2):
            if ok(f, a, th): got = th; break
        if got is None: break
        need[f] = got
    if len(need) < len(MUST): continue
    cand.append((max(need.values()), a, need, bb))
cand.sort(key=lambda c: c[0]); print('axes clearing every source-crossing frame with <= 34:', len(cand), flush=True)
def profile(need):
    F = np.arange(40, 63); m = np.array([need.get(f, 0)+1.0 for f in F]); pk = int(np.argmax(m)); p = m.copy()
    for i in range(1, pk+1): p[i] = max(p[i], p[i-1])                     # rise to the peak, then fall: single peak
    for i in range(len(F)-2, pk-1, -1): p[i] = max(p[i], p[i+1])
    f0 = min(need); f1 = max(need)
    for i, f in enumerate(F):                                             # eases: 4 frames before f0, 4 after f1
        if f < f0: p[i] = p[F.tolist().index(f0)] * max(0.0, 1 - (f0-f)/4.0) ** 1.0 * (1 if f >= f0-4 else 0)
        if f > f1: p[i] = p[F.tolist().index(f1)] * max(0.0, 1 - (f-f1)/4.0) * (1 if f <= f1+4 else 0)
    q = p.copy()
    for i in range(1, len(F)-1): q[i] = max(p[i], (p[i-1]+2*p[i]+p[i+1])/4)
    return dict(zip(F.tolist(), np.round(q, 1).tolist()))
res = []
for mx, a, need, bb in cand[:40]:
    P = profile(need); bad = []; m3 = 9; fist = 0; mvw = 9
    for f in FR:
        e = evalf(f, qm(axang(axw(f, a), np.array(P.get(f, 0.0)))), True)
        mv = min(e[v] for v in VW + ('game2d',)); mvw = min(mvw, mv); m3 = min(m3, e['3d'])
        if mv < 0.03: bad.append(f)
        if f == 56: fist = e['fist']
    step = max(abs(P[f+1]-P[f]) for f in range(40, 62))
    res.append((len(bad), max(P.values()), fist, a, bb, P, bad, mvw, m3, step))
res.sort(key=lambda r: (r[0], r[1], r[2]))
for nb, mx, fist, a, bb, P, bad, mvw, m3, step in res[:8]:
    spec = ','.join('%d:%g' % (f, v) for f, v in P.items() if v > 0 or P.get(f-1, 0) > 0 or P.get(f+1, 0) > 0)
    print('AXIS %.3f,%.3f,%.3f  body(right,up,fwd)@f50 %+.2f %+.2f %+.2f  peak %.0f  max step %.1f/frame  fist@f56 %.1f cm  min 2D/3D-view gap %.3f  3D %.3f  frames under 3 cm %s\n  spec %s' % (
        *a, *bb, mx, step, fist*100, mvw, m3, bad, spec), flush=True)
