# For a node (q, M0) with q^2 | num(H2_M0), examine children M = q*M0 + r (0 <= r < q):
# a child with q^3 | H2_M would give the counterexample n = q(M+1); a child with q^2 | H2_M is a deeper node.
import sys
from gmpy2 import mpz, invert
def v(x, q, K):
    x %= q**K
    if x == 0: return K
    c = 0
    while x % q == 0: x //= q; c += 1
    return c
def H(M, q, K):   # H2_M mod q^K for M < q (q-integral)
    m = mpz(q)**K; s = mpz(0)
    for k in range(1, M+1): s = (s + invert(mpz(k)*k, m)) % m
    return s
def kids(q, M0, K=5):
    m = mpz(q)**K; mm = mpz(q)**(K+2)
    h0 = H(M0, q, K+2); assert h0 % (q*q) == 0
    top = (h0 // (q*q)) % m           # H2_M0 / q^2 mod q^K
    inv = [None]+[invert(mpz(i), m) for i in range(1, q)]
    T = 5   # terms of (1+x)^-2 = sum (-1)^t (t+1) x^t, x = j q / i, enough for q^5
    S = [sum(inv[i]**(2+t) for i in range(1, q)) % m for t in range(T)]   # S[t] = sum i^-(2+t)
    pw = [sum(mpz(j)**t for j in range(M0)) % m for t in range(T)]          # sum_{j<M0} j^t
    full = sum(((-1)**t)*(t+1)*(mpz(q)**t)*S[t]*pw[t] for t in range(T)) % m
    out = []; part = mpz(0)
    for r in range(q):
        if r >= 1:
            i = r; part = (part + sum(((-1)**t)*(t+1)*(mpz(q*M0)**t)*inv[i]**(2+t) for t in range(T))) % m
        h = (full + part + top) % m
        out.append((q*M0 + r, v(h, q, K)))
    return out
if __name__ == "__main__":
    q, M0 = int(sys.argv[1]), int(sys.argv[2])
    ks = kids(q, M0)
    deep = [(M, e) for M, e in ks if e >= 2]
    print("q", q, "M0", M0, "children with v>=2:", deep, " (v>=3 means counterexample n = q(M+1))")
