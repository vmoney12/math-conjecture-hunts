"""Domination polynomial of the co-maximal graph Gamma(Z_n): vertex set Z_n, a ~ b (a != b) iff gcd(a, b, n) = 1.
Units are adjacent to everything, so D = (1+x)^n - (1+x)^{n-phi(n)} + D(H_n), H_n = graph on nonunits (0 included).
Nonunits are grouped by prime support S (nonempty set of primes of n dividing a); class sizes w_S; classes are
independent sets, classes S, T are completely joined iff S and T are disjoint. A dominating set of H_n chooses a set J
of classes (nonempty subsets of them); every class outside J needs a class of J disjoint from it; a class of J with no
disjoint class in J must be chosen whole (weight x^w), otherwise any nonempty subset ((1+x)^w - 1).
Everything is collected as integer combinations of x^a (1+x)^b and expanded at the end.
Usage: python3 comaxdom.py N1 N2 [maxr]"""
import sys
from math import comb, gcd
from collections import defaultdict
from itertools import combinations
from sympy import factorint, totient


def classes(n):
    f = factorint(n)
    ps = sorted(f)
    r = len(ps)
    S = []
    for mask in range(1, 1 << r):
        w = 1
        for i, p in enumerate(ps):
            a = f[p]
            if mask >> i & 1:
                w *= p ** (a - 1)
            else:
                w *= p ** a - p ** (a - 1)
        S.append((mask, w))
    return S, r


def terms(n):
    S, r = classes(n)
    k = len(S)
    T = defaultdict(int)
    T[(0, n)] += 1
    T[(0, n - int(totient(n)))] -= 1
    for J in range(1, 1 << k):
        Jm = [S[i] for i in range(k) if J >> i & 1]
        ok = True
        for i in range(k):
            if not J >> i & 1:
                mi = S[i][0]
                if not any((mi & m) == 0 for m, _ in Jm):
                    ok = False
                    break
        if not ok:
            continue
        a = 0
        A = []
        for m, w in Jm:
            if any((m & m2) == 0 for m2, _ in Jm):
                A.append(w)
            else:
                a += w
        # prod over A of ((1+x)^w - 1) = sum over subsets: (-1)^{|A|-|T|} (1+x)^{sum T}
        sub = defaultdict(int)
        sub[0] = 1
        for w in A:
            nxt = defaultdict(int)
            for b, c in sub.items():
                nxt[b + w] += c
                nxt[b] -= c
            sub = nxt
        for b, c in sub.items():
            if c:
                T[(a, b)] += c
    return T


def expand(T, n):
    P = [0] * (n + 1)
    for (a, b), c in T.items():
        if c == 0:
            continue
        for j in range(b + 1):
            P[a + j] += c * comb(b, j)
    while len(P) > 1 and P[-1] == 0:
        P.pop()
    return P


def brute(n):
    adj = [0] * n
    for a in range(n):
        for b in range(n):
            if a != b and gcd(gcd(a, b), n) == 1:
                adj[a] |= 1 << b
    full = (1 << n) - 1
    P = [0] * (n + 1)
    for s in range(1, 1 << n):
        cov = s
        t = s
        while t:
            v = (t & -t).bit_length() - 1
            cov |= adj[v]
            t &= t - 1
        if cov == full:
            P[bin(s).count('1')] += 1
    while len(P) > 1 and P[-1] == 0:
        P.pop()
    return P


def lc_fail(P):
    # positions k (1..deg-1) with d_k^2 < d_{k-1} d_{k+1}, skipping the zero constant term
    lo = 1
    while P[lo] == 0:
        lo += 1
    return [k for k in range(lo + 1, len(P) - 1) if P[k] * P[k] < P[k - 1] * P[k + 1]]


def unimodal(P):
    i = 0
    while i + 1 < len(P) and P[i + 1] >= P[i]:
        i += 1
    while i + 1 < len(P) and P[i + 1] <= P[i]:
        i += 1
    return i == len(P) - 1


if __name__ == '__main__':
    if sys.argv[1] == 'test':
        for n in range(2, 19):
            P = expand(terms(n), n)
            B = brute(n)
            print(n, 'ok' if P == B else ('MISMATCH', P, B), flush=True)
        sys.exit()
    N1, N2 = int(sys.argv[1]), int(sys.argv[2])
    maxr = int(sys.argv[3]) if len(sys.argv) > 3 else 9
    cnt = 0
    nlc = []
    nun = []
    skipped = 0
    for n in range(N1, N2 + 1):
        if len(factorint(n)) > maxr:
            skipped += 1
            continue
        P = expand(terms(n), n)
        cnt += 1
        f = lc_fail(P)
        if f:
            nlc.append(n)
            print('NONLC', n, 'positions', f[:20], flush=True)
        if not unimodal(P):
            nun.append(n)
            print('NONUNIMODAL', n, flush=True)
    print('SUMMARY n in', N1, N2, 'checked', cnt, 'skipped(r>maxr)', skipped, 'non-LC', len(nlc), nlc[:50], 'non-unimodal', len(nun), nun[:20])
