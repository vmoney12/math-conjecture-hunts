# rank of apparition r(p) of odd prime p in the Pell numbers P(0)=0, P(1)=1, P(k+1) = 2P(k)+P(k-1)
from sympy import primerange, divisors
import pickle
def pell_mod(k, p):
    # return P(k) mod p via fast doubling on matrix [[2,1],[1,0]]^k
    def mm(A, B):
        return [[(A[0][0]*B[0][0]+A[0][1]*B[1][0]) % p, (A[0][0]*B[0][1]+A[0][1]*B[1][1]) % p],
                [(A[1][0]*B[0][0]+A[1][1]*B[1][0]) % p, (A[1][0]*B[0][1]+A[1][1]*B[1][1]) % p]]
    R = [[1, 0], [0, 1]]; M = [[2, 1], [1, 0]]
    while k:
        if k & 1: R = mm(R, M)
        M = mm(M, M); k >>= 1
    return R[0][1]
r = {}
for p in primerange(3, 200000):
    leg = 1 if p % 8 in (1, 7) else -1
    m = p - leg
    for d in divisors(m):
        if pell_mod(d, p) == 0: r[p] = d; break
pickle.dump(r, open('rank.pkl', 'wb'))
print(len(r), [(p, r[p]) for p in list(r)[:20]])
