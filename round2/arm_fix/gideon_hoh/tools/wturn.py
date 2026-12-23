"""wturn.py GLB [clips] : the WORLD-space check. Per clip and arm, the turn per 60 fps frame of the upper arm, the forearm, the
hand and the prop line (handslot +Y) measured in the CHEST's frame (so a body turn does not count). A one-frame IK branch flip
shows as a whole-arm turn of 60-170 deg that the local gates (hand vs forearm) can not see.
FLIP: any frame > 60 deg (any bone).  FAST: a frame > 45 deg outside the strike windows ([hit-0.20, +0.10], [whoosh+-0.10]).
Verdict PASS = no FLIP and no FAST frame."""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from armlib import *
g = G(sys.argv[1]); rig = Rig(g); ix = rig.ix
cl = sys.argv[2].split(',') if len(sys.argv) > 2 and sys.argv[2] else sorted(g.anims)
EV = json.load(open(os.environ.get('EVENTS', 'E:/armfix_work/gideon_hoh/wt/data/guardian_events/gideon_hoh.json')))
Y = np.array([0, 1., 0]); allok = True
print('%-24s %s | %-14s %-14s %-14s %-14s | %4s %4s | verdict' % ('clip', 'a', 'upperarm', 'forearm', 'hand', 'prop line', 'FLIP', 'FAST'))
for an in cl:
    t, wp, wr, loc, rot = fk(g, an); tt = t-t[0]; T = len(t)
    W = []
    for e in (EV.get(an) or {}).get('events', []):
        if e.get('e') == 'hit': W.append((e['t']-0.20, e['t']+0.10))
        elif e.get('e') in ('whoosh', 'swish'): W.append((e['t']-0.10, e['t']+0.10))
    inw = np.array([any(a <= x <= b for a, b in W) for x in tt])
    ch = wr[:, ix['chest']]
    for s in 'lr':
        cols = []; worst = np.zeros(T)
        for b in ('upperarm', 'lowerarm', 'hand'):
            q = qmul(qconj(ch), wr[:, ix[b+'.'+s]]); d = np.r_[0, qang(q[:-1], q[1:])]; worst = np.maximum(worst, d)
            cols.append('%5.1f @f%-4d' % (d.max(), d.argmax()))
        v = qrot(qconj(ch), qrot(wr[:, ix['handslot.'+s]], np.tile(Y, (T, 1))))
        d = np.r_[0, np.degrees(np.arccos(np.clip(np.sum(v[:-1]*v[1:], 1), -1, 1)))]
        tr = g.tracks(an).get(('handslot.'+s, 'scale'))
        if tr is not None and len(tr[1]) == T: d = np.where(np.linalg.norm(tr[1], axis=1)/np.sqrt(3) >= 0.5, d, 0)
        worst = np.maximum(worst, d); cols.append('%5.1f @f%-4d' % (d.max(), d.argmax()))
        nf = int((worst > 60).sum()); nfa = int(((worst > 45) & ~inw).sum()); ok = nf == 0 and nfa == 0; allok &= ok
        print('%-24s %s | %s | %4d %4d | %s%s' % (an, s, ' '.join(cols), nf, nfa, 'PASS' if ok else 'FAIL',
              '' if ok else '  frames ' + ' '.join('f%d' % f for f in np.flatnonzero((worst > 60) | ((worst > 45) & ~inw))[:30])))
print('WORLD', 'PASS' if allok else 'FAIL')
