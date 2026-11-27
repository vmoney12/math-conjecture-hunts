"""Independence polynomial of the zero-divisor graph Gamma(Z_n).
Vertices: nonzero zero divisors of Z_n (x with 1 < gcd(x,n) < n); x ~ y (x != y) iff n | xy.
Classes by d = gcd(x,n) (proper divisors 1<d<n), class size phi(n/d). Two classes d,d' are completely joined
iff n | d d'; class d is a clique iff n | d^2, else an independent set.
I(G;x) = sum over sets S of pairwise non-joined classes of prod_{d in S} w_d, with
w_d = s_d x (clique class) or (1+x)^{s_d} - 1 (independent class).
Usage: python3 zdindep.py N1 N2   -> checks unimodality and log-concavity for n in [N1,N2] with at least 2 vertices.
"""
import sys
from math import gcd, comb
from functools import lru_cache
from sympy import totient, divisors


def padd(a, b):
    if len(a) < len(b):
        a, b = b, a
    r = list(a)
    for i, v in enumerate(b):
        r[i] += v
    return r


def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        if u == 0:
            continue
        for j, v in enumerate(b):
            r[i + j] += u * v
    return r


def indep_poly(n):
    ds = [d for d in divisors(n) if 1 < d < n]
    k = len(ds)
    if k == 0:
        return None
    s = [int(totient(n // d)) for d in ds]
    w = []
    for d, sd in zip(ds, s):
        if (d * d) % n == 0:
            w.append([0, sd])
        else:
            w.append([0] + [comb(sd, i) for i in range(1, sd + 1)])
    nbr = [0] * k
    for i in range(k):
        for j in range(k):
            if i != j and (ds[i] * ds[j]) % n == 0:
                nbr[i] |= 1 << j

    sys.setrecursionlimit(10000)

    @lru_cache(maxsize=None)
    def I(mask):
        if mask == 0:
            return (1,)
        v = (mask & -mask).bit_length() - 1
        a = I(mask & ~(1 << v))
        b = I(mask & ~(1 << v) & ~nbr[v])
        return tuple(padd(list(a), pmul(w[v], list(b))))

    P = list(I((1 << k) - 1))
    nv = sum(s)
    assert P[1] == nv, (n, P[1], nv)
    return P, nv


def unimodal(P):
    i = 0
    while i + 1 < len(P) and P[i + 1] >= P[i]:
        i += 1
    while i + 1 < len(P) and P[i + 1] <= P[i]:
        i += 1
    return i == len(P) - 1


def logconcave(P):
    bad = []
    for i in range(1, len(P) - 1):
        if P[i] * P[i] < P[i - 1] * P[i + 1]:
            bad.append(i)
    return bad


if __name__ == '__main__':
    N1, N2 = int(sys.argv[1]), int(sys.argv[2])
    nonuni = []
    nonlc = 0
    cnt = 0
    for n in range(N1, N2 + 1):
        r = indep_poly(n)
        if r is None:
            continue
        P, nv = r
        if nv < 2:
            continue
        cnt += 1
        u = unimodal(P)
        lc = logconcave(P)
        if not lc:
            pass
        else:
            nonlc += 1
        if not u:
            nonuni.append(n)
            print('NONUNIMODAL', n, 'vertices', nv, 'poly', P, flush=True)
        if lc and (n < 200 or nonlc <= 50):
            print('NONLC', n, 'vertices', nv, 'positions', lc[:10], flush=True)
    print('SUMMARY n in', N1, N2, 'graphs', cnt, 'nonunimodal', len(nonuni), nonuni[:20], 'non-log-concave', nonlc)
