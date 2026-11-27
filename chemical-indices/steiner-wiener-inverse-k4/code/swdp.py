# Exact set of k-Steiner-Wiener values of n-vertex trees inside a window, by DP over rooted subtrees.
# SW_k(T) = SW_k(S_n) + sum_e delta(a_e), delta(a) = C(n-1,k) - C(a,k) - C(n-a,k) >= 0.
# F[s] = set of sums of delta over a forest of rooted subtrees with s vertices in all
#        (each vertex v contributes delta(size of v's subtree)).
# F[s] = U_{m=1..s} ( delta(m) + F[m-1] ) (+) F[s-m];  values of n-vertex trees = SW(S_n) + F[n-1].
import numpy as np, sys
from math import comb
def star(n,k): return (n-1)*comb(n-1,k-1)
def values(n,k,X):
    """Return boolean array A of length X+1 with A[v] True iff some n-vertex tree has SW_k = v (v <= X)."""
    base=star(n,k); W=X-base
    pathv=(n-1)*comb(n,k)-2*comb(n,k+1)   # SW_k(P_n), the maximum over n-vertex trees
    W=min(W,pathv-base)
    out=np.zeros(X+1,dtype=bool)
    if W<0: return out
    delta=[None]+[comb(n-1,k)-comb(a,k)-comb(n-a,k) for a in range(1,n)]
    L=W+1; N=1
    while N<2*L: N*=2
    F=[np.zeros(L,dtype=bool) for _ in range(n)]; F[0][0]=True
    FT=[None]*n
    def ft(t):
        if FT[t] is None: FT[t]=np.fft.rfft(F[t].astype(np.float64),N)
        return FT[t]
    for s in range(1,n):
        acc=np.zeros(L,dtype=bool)
        for m in range(1,s+1):
            d=delta[m]
            if d>W: continue
            a,b=F[m-1],F[s-m]
            na,nb=int(a.sum()),int(b.sum())
            if na==0 or nb==0: continue
            if min(na,nb)<=64:
                small,big=(a,b) if na<=nb else (b,a)
                for x in np.nonzero(small)[0]:
                    sh=d+int(x)
                    if sh>W: break
                    acc[sh:]|=big[:L-sh]
            else:
                c=np.fft.irfft(ft(m-1)*ft(s-m),N)[:L-d]
                acc[d:]|=(c>0.5)
        F[s]=acc
    out[base:base+L]=F[n-1]
    return out
if __name__=="__main__":
    k=int(sys.argv[1]); X=int(sys.argv[2]); n0=int(sys.argv[3]); n1=int(sys.argv[4]); outf=sys.argv[5]
    tot=np.zeros(X+1,dtype=bool)
    for n in range(n0,n1+1):
        if star(n,k)>X: break
        v=values(n,k,X); tot|=v
        print(n,int(v.sum()),flush=True)
    np.save(outf,tot)
