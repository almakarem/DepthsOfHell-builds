"""tables.py : before/after gate tables (markdown) for the publish README, from gates/before_np + gates/after13 (+ visor/clear logs)"""
import re, json, os
G = 'E:/armfix_work/gideon_hoh/gates/'
CH = [('swordcombo', 'r'), ('rapture', 'l'), ('shieldthrow', 'l'), ('shieldthrow', 'r'), ('heaven', 'r'), ('throw', 'r'), ('catch', 'r'), ('javelin', 'r')]
def rows(p, pat):
    d = {}
    for l in open(p, encoding='utf-8', errors='ignore'):
        m = re.match(pat, l)
        if m: d[(m[1], m[2])] = l.rstrip()
    return d
out = []
aa_b = rows(G+'before_np/arm_audit.txt', r'gideon_hoh_(\w+)\s+([lr])\s'); aa_a = rows(G+'after13/arm_audit.txt', r'gideon_hoh_(\w+)\s+([lr])\s')
out.append('### arm_audit (verdict column; full rows in the sheets README of round2/arm_audit)\n\n| clip arm | before | after |\n|---|---|---|')
for c, s in CH:
    b, a = aa_b.get((c, s), ''), aa_a.get((c, s), '')
    out.append('| %s %s | %s | %s |' % (c, s.upper(), b.split('|')[-1].strip(), a.split('|')[-1].strip()))
out.append('\nOther rows unchanged: groundstorm R WRIST 73f (exempt), run R CAP 16/0, thunderstep R CAP 3/0, walk R CAP 1/0.')
ab_b = open(G+'before_np/arm_b.txt').read().strip().splitlines()[-1]; ab_a = open(G+'after13/arm_b.txt').read().strip().splitlines()[-1]
out.append('\n### arm_b\n\nbefore: `%s`, after: `%s`' % (ab_b, ab_a))
wb = rows(G+'before_np/world.txt', r'gideon_hoh_(\w+)\s+([lr]) \|'); wa = rows(G+'after13/world.txt', r'gideon_hoh_(\w+)\s+([lr]) \|')
out.append('\n### World-space turn vs the chest (guardian_lessons §22, `b2/wturn.py`): max deg/frame upper arm / forearm / hand / prop | OVER FAST SPIKE\n\n| clip arm | before | after |\n|---|---|---|')
def wfmt(l):
    p = [x.strip() for x in l.split('|')]; return '%s / %s | %s %s' % (p[1], p[2].split()[-1] if False else p[2], p[2] and '', p[2]) if False else ' | '.join(p[1:]).replace('  ', ' ')
for c, s in CH:
    out.append('| %s %s | %s | %s |' % (c, s.upper(), wfmt(wb.get((c, s), 'x|-|-|-')), wfmt(wa.get((c, s), 'x|-|-|-'))))
jb = rows(G+'before_np/wj2.txt', r'WJ2L? gideon_hoh_(\w+)\s+(fail)'); ja = rows(G+'after13/wj2.txt', r'WJ2L? gideon_hoh_(\w+)\s+(fail)')
out.append('\n### Wrist gate (§19, `b2/wj2.py`, both arms)\n')
for l in open(G+'after13/wj2.txt'):
    if l.startswith('WJ2') and any(c in l for c, _ in CH): pass
b_ = [l.rstrip() for l in open(G+'before_np/wj2.txt') if l.startswith('WJ2')]; a_ = [l.rstrip() for l in open(G+'after13/wj2.txt') if l.startswith('WJ2')]
out.append('before (changed clips):\n```\n'+'\n'.join(l for l in b_ if any('_'+c+' ' in l for c, _ in CH))+'\n```\nafter:\n```\n'+'\n'.join(l for l in a_ if any('_'+c+' ' in l for c, _ in CH))+'\n```')
fb = rows('E:/flipscan_work/out/gideon_hoh_flips.txt', r'gideon_hoh_(\w+)\s+([lr]) held'); fa = rows(G+'after13/flipscan/gideon_hoh_flips.txt', r'gideon_hoh_(\w+)\s+([lr]) held')
def ffmt(l):
    p = [x.strip() for x in l.split('|')]; return (p[1] + ' | ' + p[2]).replace('  ', ' ') if len(p) > 2 else '-'
out.append('\n### World-flip scan (`handoff/tools/arm_audit/flipscan.py`, every frame, both arms): flagged frames and events | largest steps\n\n| clip arm | before | after |\n|---|---|---|')
for c, s in CH:
    out.append('| %s %s | %s | %s |' % (c, s.upper(), ffmt(fb.get((c, s), '')), ffmt(fa.get((c, s), ''))))
nb = sum(1 for k, l in fa.items() if 'flag   0 ' not in l)
out.append('\nAfter: %d of %d clip-arms flagged (every clip, both arms).' % (nb, len(fa)))
print('\n'.join(out))
