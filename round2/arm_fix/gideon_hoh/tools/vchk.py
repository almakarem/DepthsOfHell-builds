"""vchk.py DUMP.npz SRC.glb NEW.glb : the throw's hammer vs the helm for a built glb, per frame f36-64: the dumped source hammer
verts moved by the change of the hand's world transform (numpy FK, source -> new); views as visor_gp (front points) + game2d,
the eye-level views for info, and the 3D gap to the helm verts. Prints the frames under 3 cm and the minima."""
import sys, os; DUMP, SRC, NEW = sys.argv[1:4]
sys.argv = [sys.argv[0], DUMP, SRC, 'gideon_hoh_throw', '36', '64']
sys.path.insert(0, 'E:/armfix_work/gideon_hoh/tools')
exec(open('E:/armfix_work/gideon_hoh/tools/vtilt.py').read().split("if __name__ == '__main__':")[0])
g2 = G(NEW); _, wp2, wr2, _, _ = fk(g2, 'gideon_hoh_throw')
def qmB(q): return qm(q)
C = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0.]])   # glTF -> Blender
GPV = ('gp_face', 'gp_fl', 'gp_fr', 'game'); EYE = ('eye_fl', 'eye_front', 'eye_fr')
worst = {}; under = []; m3 = 9; fist = {}
for f in FR:
    c, X, ph, V = PRE[f]; h = ix['hand.r']
    R0 = C @ qm(wr[f, h]) @ C.T; R1 = C @ qm(wr2[f, h]) @ C.T; p0 = bl(wp[f, h]); p1 = bl(wp2[f, h])
    Y = p1 + (X - p0) @ (R1 @ R0.T).T; fist[f] = np.linalg.norm(p1 - p0)
    row = {}
    for v, (d, r, u, Hh) in V.items():
        P = np.stack([Y@r, Y@u], 1); fr = (Y-c)@d > 0
        row[v] = sdist(Hh, P[fr]).min() if fr.any() else 9.0
        if v == 'game': row['game2d'] = sdist(Hh, P).min()
        if v in GPV[:3]: row[v+'2d'] = sdist(Hh, P).min()
    Hd = D['H%d' % f]; Yd = Y[::4]; d3 = 9.0
    for a in range(0, len(Yd), 400): d3 = min(d3, np.sqrt(((Yd[a:a+400, None]-Hd[None, ::2])**2).sum(-1)).min())
    row['3d'] = d3; m3 = min(m3, d3)
    for k, v in row.items():
        if k not in worst or v < worst[k][0]: worst[k] = (v, f)
    if min(row[v] for v in GPV + ('game2d',)) < 0.03: under.append((f, {v: round(row[v], 3) for v in GPV + ('game2d',) if row[v] < 0.03}))
print('VCHK %s: frames under 3 cm at the game views (gp_face/gp_fl/gp_fr/game + game2d): %s' % (os.path.basename(NEW), under if under else 'none'))
print('VCHK minima: ' + '  '.join('%s %.3f@f%d' % (k, v[0], v[1]) for k, v in sorted(worst.items())))
print('VCHK fist moved (cm): ' + ' '.join('f%d %.1f' % (f, fist[f]*100) for f in FR if fist[f] > 0.002))
