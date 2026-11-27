#!/usr/bin/env python3
"""Exact checks that the graphs below break the Brouwer-type bound
   M_k(G) <= W(G) + C(k+2,3)   (sum of the k largest distance signless Laplacian eigenvalues)
Two independent code paths:
  CHECK 1: Ky Fan certificate. For any full-rank n x k matrix X, trace((X^T X)^{-1} X^T M X) <= M_k.
           X is a rounded, scaled copy of numerical eigenvectors; the trace is computed in exact rationals.
  CHECK 2: exact integer characteristic polynomial, real roots isolated in rational intervals (Sturm/Vincent,
           via sympy), sum of the lower endpoints of the k largest roots.
Distances in CHECK 1 come from BFS, in CHECK 2 from Floyd-Warshall (no shared code)."""
import sys
from fractions import Fraction
from math import comb
from collections import deque
import numpy as np
import sympy as sp

def bfs_dist(n, edges):
    adj = [[] for _ in range(n)]
    for a, b in edges: adj[a].append(b); adj[b].append(a)
    D = []
    for s in range(n):
        d = [-1]*n; d[s] = 0; q = deque([s])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if d[v] < 0: d[v] = d[u]+1; q.append(v)
        assert min(d) >= 0, "graph not connected"
        D.append(d)
    return D

def fw_dist(n, edges):
    INF = 10**9
    d = [[0 if i == j else INF for j in range(n)] for i in range(n)]
    for a, b in edges: d[a][b] = d[b][a] = 1
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if d[i][k] + d[k][j] < d[i][j]: d[i][j] = d[i][k] + d[k][j]
    assert max(max(r) for r in d) < INF
    return d

def dq(D):
    n = len(D); return [[(sum(D[i]) if i == j else 0) + D[i][j] for j in range(n)] for i in range(n)]

def check1(n, edges, k, scale=10**6):
    D = bfs_dist(n, edges); M = dq(D); W = sum(map(sum, D))//2
    w, V = np.linalg.eigh(np.array(M, float))
    X = sp.Matrix([[int(round(V[i, n-1-j]*scale)) for j in range(k)] for i in range(n)])
    Ms = sp.Matrix(M)
    G = X.T*X; assert G.det() != 0
    t = (G.inv()*(X.T*Ms*X)).trace()
    bound = W + comb(k+2, 3)
    return W, bound, sp.Rational(t), sp.Rational(t) > bound

def check2(n, edges, k):
    D = fw_dist(n, edges); M = sp.Matrix(dq(D)); W = sum(map(sum, D))//2
    x = sp.symbols('x'); p = sp.Poly(M.charpoly(x).as_expr(), x)
    assert all(c.is_integer for c in p.all_coeffs())
    iv = sorted(p.intervals(eps=sp.Rational(1, 10**9)), key=lambda t: t[0][0], reverse=True)
    roots = []
    for (a, b), mult in iv: roots += [(sp.Rational(a), sp.Rational(b))]*mult
    assert len(roots) == n
    low = sum(r[0] for r in roots[:k]); bound = W + comb(k+2, 3)
    return W, bound, low, low > bound

GRAPHS = {
 # name: (n, edges, k)
 "T6: spider S(3,1,1) = path 0-1-2-3-4 plus leaf 5 on vertex 1": (6, [(0,1),(1,2),(2,3),(3,4),(1,5)], 3),
 "U6: triangle 0-1-2 with path 0-3-4-5 attached":                 (6, [(0,1),(1,2),(0,2),(0,3),(3,4),(4,5)], 3),
 "B6: graph6 EQj_ (7 edges, two cycles)":                           (6, [(0,2),(0,4),(0,5),(1,3),(1,5),(2,4),(2,5)], 3),
 "T20: path on 19 vertices plus leaf on vertex 1":                 (20, [(i,i+1) for i in range(18)]+[(1,19)], 13),
}
ok = True
for name, (n, e, k) in GRAPHS.items():
    W, b, t, r1 = check1(n, e, k)
    W2, b2, low, r2 = check2(n, e, k)
    assert W == W2 and b == b2
    print(f"{name}\n  n={n} k={k} W={W} bound W+C(k+2,3)={b}")
    print(f"  CHECK 1 Ky Fan lower bound M_k >= {t} = {float(t):.6f}  breaks bound: {r1}")
    print(f"  CHECK 2 root-interval lower bound M_k >= {float(low):.9f}  breaks bound: {r2}")
    ok &= r1 and r2
print("ALL CONFIRMED" if ok else "NOT CONFIRMED"); sys.exit(0 if ok else 1)
