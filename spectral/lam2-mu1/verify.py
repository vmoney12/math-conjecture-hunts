"""Exact check that the graph G below violates  lambda_2(A) <= mu_1(L) - 2
(Cazenave, arXiv 2611.03879, Conjecture 2, #20829).

G has 11 vertices and 14 edges: two copies of K4 minus an edge, each attached at one of
its degree-2 vertices, joined by a path with 3 inner vertices.  graph6 is printed below.

Check 1 (Courant-Fischer certificate, exact rationals, plain Python):
   (a) c*I - L is positive definite (Sylvester: every pivot of exact elimination > 0),
       so mu_1(L) < c.
   (b) for two integer vectors x, y the 2x2 matrix [x y]^T (A - (c-2) I) [x y] is
       positive definite, so lambda_2(A) > c - 2 (Courant-Fischer).
   Hence lambda_2 > c - 2 > mu_1 - 2.
Check 2 (sympy, independent): exact integer characteristic polynomials of A and L,
   real roots isolated in disjoint rational intervals, compared exactly.
"""
from fractions import Fraction as F

E = [(0,2),(0,3),(1,2),(1,3),(2,3),            # K4 - e on {0,1,2,3}; missing edge 0-1
     (7,9),(7,10),(8,9),(8,10),(9,10),         # K4 - e on {7,8,9,10}; missing edge 7-8
     (0,4),(4,5),(5,6),(6,7)]                   # path 0-4-5-6-7
n = 11
A = [[0]*n for _ in range(n)]
for i, j in E: A[i][j] = A[j][i] = 1
deg = [sum(r) for r in A]
L = [[(deg[i] if i == j else 0) - A[i][j] for j in range(n)] for i in range(n)]

def graph6(A):
    n = len(A); bits = [A[i][j] for j in range(1, n) for i in range(j)]
    bits += [0] * (-len(bits) % 6)
    return chr(n + 63) + ''.join(chr(63 + int(''.join(map(str, bits[k:k+6])), 2)) for k in range(0, len(bits), 6))

def posdef(M):
    M = [[F(v) for v in row] for row in M]; m = len(M)
    for k in range(m):
        if M[k][k] <= 0: return False
        for i in range(k + 1, m):
            f = M[i][k] / M[k][k]
            for j in range(k, m): M[i][j] -= f * M[k][j]
    return True

print("graph6:", graph6(A), " n =", n, " m =", len(E), " degrees:", deg)
# connectivity
seen = {0}; st = [0]
while st:
    v = st.pop()
    for w in range(n):
        if A[v][w] and w not in seen: seen.add(w); st.append(w)
print("connected:", len(seen) == n)

c = F(463, 100)   # mu_1 = 4.6180..., lambda_2 + 2 = 4.6412...
ok_a = posdef([[(c if i == j else 0) - L[i][j] for j in range(n)] for i in range(n)])
x = [340, 274, 367, 367, 177, 132, 177, 340, 274, 367, 367]      # ~ top eigenvector
y = [-336, -288, -380, -380, -127, 0, 127, 336, 288, 380, 380]   # ~ second eigenvector
b = c - 2
def q(u, v):
    return sum(F(u[i]) * (A[i][j] - (b if i == j else 0)) * v[j] for i in range(n) for j in range(n))
G2 = [[q(x, x), q(x, y)], [q(y, x), q(y, y)]]
ok_b = G2[0][0] > 0 and G2[0][0] * G2[1][1] - G2[0][1] * G2[1][0] > 0
print("check 1a  mu_1(L) < 463/100 :", ok_a)
print("check 1b  lambda_2(A) > 263/100 : ", ok_b, " Gram =", [[str(v) for v in r] for r in G2])
print("CHECK 1 RESULT: counterexample" if ok_a and ok_b else "CHECK 1 RESULT: not certified")

import sympy as sp
Am, Lm = sp.Matrix(A), sp.Matrix(L)
t = sp.symbols('t')
pa, pl = Am.charpoly(t).as_expr(), Lm.charpoly(t).as_expr()
print("char poly A factors:", sp.factor(pa))
print("char poly L factors:", sp.factor(pl))
ra = sorted(sp.Poly(pa, t).intervals(eps=sp.Rational(1, 10**12)), key=lambda iv: iv[0][0])
rl = sorted(sp.Poly(pl, t).intervals(eps=sp.Rational(1, 10**12)), key=lambda iv: iv[0][0])
evA = []
for (lo, hi), mult in ra: evA += [(lo, hi)] * mult
evL = []
for (lo, hi), mult in rl: evL += [(lo, hi)] * mult
assert len(evA) == n and len(evL) == n
lam2 = evA[-2]; mu1 = evL[-1]
print("lambda_2 in [%s, %s] ~ %.12f" % (lam2[0], lam2[1], float(lam2[0])))
print("mu_1     in [%s, %s] ~ %.12f" % (mu1[0], mu1[1], float(mu1[0])))
print("lambda_1 interval low end ~ %.12f (distinct from lambda_2: %s)" % (float(evA[-1][0]), evA[-1][0] > lam2[1]))
ok2 = lam2[0] > mu1[1] - 2
print("CHECK 2 RESULT: lambda_2 - (mu_1 - 2) >= %s > 0 :" % (lam2[0] - (mu1[1] - 2)), ok2)
