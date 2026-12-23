"""vtilt.py DUMP.npz GLB CLIP F0 F1 : search a hand tilt (axis fixed in the hand's own glTF frame, angle th) that clears the
held prop from the helm at the hips-facing game-pitch views (visor_gp: gp_face/gp_fl/gp_fr, front points and 2D, + fixed game).
Uses the Blender dump (helm + prop verts, hand matrix per frame) and rotates the prop points about the hand origin."""
import sys, os; sys.path.insert(0, 'E:/armfix_work/gideon_hoh/tools')
from armlib import *
D = np.load(sys.argv[1]); g = G(sys.argv[2]); an = sys.argv[3]; F0, F1 = int(sys.argv[4]), int(sys.argv[5])
ix = {n: i for i, n in enumerate(g.names)}; t, wp, wr, _, _ = fk(g, an)
def bl(v): v = np.asarray(v); return np.stack([v[..., 0], -v[..., 2], v[..., 1]], -1)
def rd(z, x):
    z, x = np.radians(z), np.radians(x); v = np.array([0, -np.cos(x), -np.sin(x)])
    return np.array([v[0]*np.cos(z)-v[1]*np.sin(z), v[0]*np.sin(z)+v[1]*np.cos(z), v[2]])
def hull(P):
    P = sorted(map(tuple, P))
    def half(pts):
        h = []
        for p in pts:
            while len(h) >= 2 and (h[-1][0]-h[-2][0])*(p[1]-h[-2][1])-(h[-1][1]-h[-2][1])*(p[0]-h[-2][0]) <= 0: h.pop()
            h.append(p)
        return h
    lo, up = half(P), half(P[::-1]); return np.array(lo[:-1]+up[:-1])
def sdist(H, Q):
    E0 = H; E1 = np.roll(H, -1, 0); e = E1-E0; L = np.linalg.norm(e, axis=1); n = np.stack([e[:, 1], -e[:, 0]], 1)/L[:, None]
    side = np.einsum("qkd,kd->qk", Q[:, None, :]-E0[None], n); inside = (side <= 0).all(1)
    tq = np.clip(np.einsum("qkd,kd->qk", Q[:, None, :]-E0[None], e)/(L**2)[None], 0, 1)
    C = E0[None]+tq[..., None]*e[None]; d = np.linalg.norm(Q[:, None, :]-C, axis=2).min(1)
    return np.where(inside, -d, d)
PROP = os.environ.get('PROP', 'hammer')
FR = [f for f in range(F0, F1+1) if 'P_%s_%d' % (PROP, f) in D.files]
def views(base): return {'gp_face': rd(base, -38), 'gp_fl': rd(base-45, -38), 'gp_fr': rd(base+45, -38), 'game': rd(45, -38),
                         'eye_fl': rd(base-45, 0), 'eye_front': rd(base, 0), 'eye_fr': rd(base+45, 0)}
PRE = {}
for f in FR:
    Hd = D['H%d' % f]; c = Hd.mean(0); X = D['P_%s_%d' % (PROP, f)][::2]; ph = D['M_hand.r_%d' % f][:3, 3]
    V = {}
    for v, d in views(float(D['base%d' % f])).items():
        d = d/np.linalg.norm(d); r = np.cross([0, 0, 1.], d); r /= np.linalg.norm(r); u = np.cross(d, r)
        V[v] = (d, r, u, hull(np.stack([Hd@r, Hd@u], 1)))
    PRE[f] = (c, X, ph, V)
    if f == FR[0]: print('hand pos check (blender dump vs fk): %.4f m' % np.linalg.norm(ph-bl(wp[f, ix['hand.r']])))
def gaps(f, Rw):
    c, X, ph, V = PRE[f]; Y = ph+(X-ph)@Rw.T; out = {}
    for v, (d, r, u, Hh) in V.items():
        P = np.stack([Y@r, Y@u], 1); fr = (Y-c)@d > 0
        out[v] = sdist(Hh, P[fr]).min() if fr.any() else 9.0
        if not v.startswith('eye'): out[v+'2d'] = sdist(Hh, P).min()
    return out
def qm(q):
    x, y, z, w = q; return np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]])
def Rworld(f, a, th):
    aw = bl(qrot(wr[f, ix['hand.r']], a)); aw /= np.linalg.norm(aw); return qm(axang(aw, np.array(th)))
if __name__ == '__main__':
    print('prop', PROP, 'frames', FR[0], FR[-1])
    for f in FR:
        gg = gaps(f, np.eye(3)); print('src f%d ' % f+' '.join('%s %.3f' % (k, v) for k, v in gg.items() if v < 0.05))
    # fibonacci axes (hemisphere: +-th covers the rest)
    N = 160; k = np.arange(N)+0.5; ph_ = np.arccos(1-k/N); th_ = np.pi*(1+5**0.5)*k
    AXS = np.stack([np.cos(th_)*np.sin(ph_), np.sin(th_)*np.sin(ph_), np.cos(ph_)], 1)
    MUST = [f for f in FR if min(v for kk, v in gaps(f, np.eye(3)).items() if kk.startswith('gp') or kk.startswith('game')) < 0.03]
    print('frames to clear', MUST)
    res = []
    for a in AXS:
        for th in (-30, -25, -20, -16, -12, -8, 8, 12, 16, 20, 25, 30):
            m = 9; m2 = 9
            for f in MUST:
                gg = gaps(f, Rworld(f, a, th))
                m = min(m, min(gg[x] for x in ('gp_face', 'gp_fl', 'gp_fr', 'game')))
                m2 = min(m2, min(gg[x] for x in ('gp_face2d', 'gp_fl2d', 'gp_fr2d', 'game2d')))
                if m < 0.0: break
            res.append((abs(th), th, a, m, m2))
    ok = sorted([r for r in res if r[3] >= 0.03], key=lambda r: (r[0], -min(r[3], r[4])))
    print('candidates clearing gp >= 3 cm:', len(ok))
    for r in ok[:25]: print('th %4d axis %6.2f %6.2f %6.2f  gp %.3f  2d %.3f' % (r[1], *r[2], r[3], r[4]))
    np.save(os.path.splitext(sys.argv[1])[0]+'_cands.npy', np.array([[r[1], *r[2], r[3], r[4]] for r in ok]))
