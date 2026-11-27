# Sanity check of the lower bounds: for every n with an exhaustive run (all connected graphs with max degree 4
# and 2n-2 <= m <= 2n), each class bound must be <= the true class minimum.
import re, glob
from lb2 import bounds
for fn in sorted(glob.glob('../out/wd4_*.txt'), key=lambda s: int(re.findall(r'\d+', s)[-1])):
    rows = [l.split() for l in open(fn) if l.startswith('n ')]
    if not rows: continue
    n = int(rows[0][1]); b = bounds(n); act = {r[3]: int(r[5]) for r in rows}
    reg = act.get('clique[]'); line = []
    for k in ['[2]', '[33]', '[31]', '[22]', '[332]']:
        a = act.get('clique' + k.replace('[', '[')); 
        if a is None: continue
        line.append('%s bound %d actual %d %s' % (k, b[k], a, 'ok' if b[k] <= a else 'VIOLATION'))
    nonreg = min(v for kk, v in act.items() if kk != 'clique[]')
    print('n', n, '4-regular min', reg, 'non-regular min', nonreg, '|', '; '.join(line))
