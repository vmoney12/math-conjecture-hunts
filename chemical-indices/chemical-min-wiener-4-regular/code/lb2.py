# Improved lower bounds for the non-regular classes: the best of
#  (A) sum over S of ex(x)  (S pairwise within distance 2, so each far pair has at most one end in S),
#  (B) half the sum over all vertices of ex(x)  (each far pair counted from both ends),
#  (C) sum over S of ex(x) + half the sum over x outside S of ex restricted to targets outside S,
#      bounded by the Moore count on n - |S| vertices.
from lb import ex_bound
def M4(n): return ex_bound(n, 4, 12)
def bounds(n):
    res = {}
    base1 = n*(n-1) - (2*n - 1); base2 = n*(n-1) - (2*n - 2)
    res['4reg'] = n*(n-1) - 2*n + -(-n*M4(n)//2)
    def best(base, S, others_count, others_ex):
        A = sum(S); B = -(-(sum(S) + others_count*others_ex)//2); C = A + (others_count*M4(n - len(S)))//2
        return base + max(A, B, C)
    # [2]: S = v (deg 2), a, a' (deg 4, one neighbour of degree 2). Others: deg 4, all neighbours deg 4 or a/a'.
    res['[2]'] = best(base1, [ex_bound(n,2,6), ex_bound(n,4,10), ex_bound(n,4,10)], n-3, M4(n))
    # [33]: S = a, b (deg 3, adjacent), x1, x2 (a's other neighbours). Others >= M4 (b's other neighbours too, conservatively).
    res['[33]'] = best(base1, [ex_bound(n,3,8)]*2 + [ex_bound(n,4,11)]*2, n-4, M4(n))
    res['[31]'] = best(base2, [ex_bound(n,1,2), ex_bound(n,3,6)], n-2, M4(n))
    res['[22]'] = best(base2, [ex_bound(n,2,4)]*2, n-2, M4(n))
    res['[332]'] = best(base2, [ex_bound(n,2,2)] + [ex_bound(n,3,4)]*2, n-3, M4(n))
    return res
if __name__ == '__main__':
    import sys
    for n in range(int(sys.argv[1]), int(sys.argv[2])+1):
        r = bounds(n); nr = min(v for k, v in r.items() if k[0] == '[')
        print(n, 'Moore4', r['4reg'], 'nonregLB', nr, ' '.join('%s=%d' % (k, v) for k, v in r.items() if k[0]=='['))
