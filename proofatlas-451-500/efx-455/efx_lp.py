#!/usr/bin/env python3
"""Cutting-plane adversary for additive EFX counterexamples.
Keeps a pool of allocations that are (nearly) EFX for the current valuations, assigns each a violated
envy triple (i, j, g), and solves an LP that pushes every pooled allocation to violate its triple by margin t.
Repeats with the true min over all allocations (computed by efx_enum)."""
import sys, subprocess, numpy as np, random, time
from scipy.optimize import linprog
n, m = int(sys.argv[1]), int(sys.argv[2]); V0 = np.loadtxt(sys.argv[3]); seed=int(sys.argv[4]); tlimit=float(sys.argv[5])
random.seed(seed); np.random.seed(seed)
ENUM = './efx_enum'
LO = 0.002   # lower bound on a normalised value (avoid degenerate zero goods)
def enum(V, eps):
    inp = '\n'.join(' '.join('%.15g' % x for x in row) for row in V)
    out = subprocess.run([ENUM, str(n), str(m), str(eps)], input=inp, capture_output=True, text=True).stdout.split('\n')
    near = []; mn = None
    for line in out:
        if line.startswith('MIN'): mn = float(line.split()[1]); continue
        if not line.strip(): continue
        code, mx, i, j, g = line.split(); near.append((code, float(mx), int(i), int(j), int(g)))
    return mn, near
def triples(V, code):
    # all violation values for allocation code under normalised V: list of (viol, i, j, g)
    W = V / V.sum(axis=1, keepdims=True)
    a = [int(c) for c in code]; res = []
    for i in range(n):
        own = sum(W[i][g] for g in range(m) if a[g] == i)
        for j in range(n):
            if j == i: continue
            Xj = [g for g in range(m) if a[g] == j]
            if len(Xj) < 2: continue
            tot = sum(W[i][g] for g in Xj)
            for g in Xj: res.append((tot - W[i][g] - own, i, j, g))
    res.sort(reverse=True); return res
def solve(pool, V, delta):
    W = V / V.sum(axis=1, keepdims=True)
    nv = n*m + 1; c = np.zeros(nv); c[-1] = -1.0
    A = []; b = []
    for code, (i, j, g) in pool.items():
        row = np.zeros(nv); a = [int(ch) for ch in code]
        for h in range(m):
            if a[h] == j and h != g: row[i*m+h] -= 1.0
            if a[h] == i: row[i*m+h] += 1.0
        row[-1] = 1.0; A.append(row); b.append(0.0)   # own - (Xj - g) + t <= 0
    Aeq = np.zeros((n, nv)); beq = np.ones(n)
    for i in range(n): Aeq[i, i*m:(i+1)*m] = 1.0
    bounds = [(max(LO, W[i][g]-delta), min(1.0, W[i][g]+delta)) for i in range(n) for g in range(m)] + [(None, 1.0)]
    r = linprog(c, A_ub=np.array(A), b_ub=np.array(b), A_eq=Aeq, b_eq=beq, bounds=bounds, method='highs')
    if r.status != 0: return None, None
    return r.x[:-1].reshape(n, m), r.x[-1]
t0 = time.time(); V = V0 / V0.sum(axis=1, keepdims=True); best = -1e9; pool = {}
mn, near = enum(V, 0.01); print('start min', mn, 'near', len(near), flush=True)
it = 0; stuck = 0
while time.time() - t0 < tlimit:
    it += 1
    for code, mx, i, j, g in near:
        if code not in pool: pool[code] = (i, j, g)
    Vn, t = solve(pool, V, 0.05)
    if Vn is None: print('LP failed'); break
    mn2, near2 = enum(Vn, 0.01)
    if mn2 > best:
        best = mn2; np.savetxt('lp_best_s%d.txt' % seed, Vn, fmt='%.15g')
    print('it %d pool %d lp_t %.3g true_min %.6g near %d best %.6g' % (it, len(pool), t, mn2, len(near2), best), flush=True)
    if mn2 > 0:
        print('CANDIDATE COUNTEREXAMPLE'); np.savetxt('candidate_s%d.txt' % seed, Vn, fmt='%.17g'); break
    if t <= 1e-9:
        stuck += 1
        # re-choose triples: for each pooled allocation take a random one of its top-3 violated triples
        for code in list(pool):
            tr = triples(Vn, code)[:3]; v, i, j, g = random.choice(tr); pool[code] = (i, j, g)
        if stuck > 30: print('stuck; stop'); break
    V = Vn; near = near2
print('done best', best)
