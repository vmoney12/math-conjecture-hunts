# Recompute S(31) as in sextet.py, check it equals g_S31.txt, and write the vertex permutation
# induced by conjugation with a chosen group element (order given on the command line).
import sys
from collections import deque
p = 31; want = int(sys.argv[1]); out = sys.argv[2]
src = open('/mnt/project-files/open-problems/f6-power-of-two-cycles/sextet.py').read()
src = src.split('# girth')[0].replace('p = int(sys.argv[1]); out = sys.argv[2]', 'p = 31; out = "/dev/null"')
g = {}; exec(src, g)
lst, cls, conj, mul, order, els, norm = g['lst'], g['cls'], g['conj'], g['mul'], g['order'], g['els'], g['norm']
n = len(lst); adj = g['adj']
L = open('s31.txt').read().split('\n'); B = [list(map(int, L[1+i].split())) for i in range(n)]
assert all(sorted(B[v]) == sorted(adj[v]) for v in range(n)), "graph differs"
x = next(e for e in els if order(e) == want)
perm = [cls[conj(lst[v], x)] for v in range(n)]
assert sorted(perm) == list(range(n))
for v in range(n):
    assert sorted(perm[w] for w in B[v]) == sorted(B[perm[v]])
fixed = sum(perm[v] == v for v in range(n)); print("element order", want, "fixed points", fixed)
open(out, 'w').write(" ".join(map(str, perm)) + "\n")
