# Within the Fan-Yu-Wang family G(a,a0) (which their Lemma 2.1 shows contains every minimiser, 3<=chi<=n-1),
# find the minimiser of lambda_min and compare with the conjectured G(ceil(chi/2), floor((n-chi)/2)).
import numpy as np, sys
def lmin(a,a0,b,b0):
    # equitable quotient: classes K_a, O_a0, K_b, O_b0; extra eigenvalues -1 (cliques, mult a-1,b-1) and 0 (indep, mult a0-1,b0-1)
    sizes=[a,a0,b,b0]; cls=[i for i in range(4) if sizes[i]>0]
    adj=[[0,0,1,1],[0,0,1,1],[1,1,0,0],[1,1,0,0]]; selfloop=[1,0,1,0]
    m=len(cls); M=np.zeros((m,m))
    for i,ci in enumerate(cls):
        for j,cj in enumerate(cls):
            if i==j: M[i,j]=(sizes[ci]-1) if selfloop[ci] else 0
            else: M[i,j]=adj[ci][cj]*np.sqrt(sizes[ci]*sizes[cj])
    ev=list(np.linalg.eigvalsh(M))
    if a>1 or b>1: ev.append(-1)
    if a0>1 or b0>1: ev.append(0)
    return min(ev)
bad=[]
N=int(sys.argv[1])
for n in range(4,N+1):
    for chi in range(3,n):
        best=None
        for a in range(1,chi):
            b=chi-a
            for a0 in range(0,n-chi+1):
                b0=n-chi-a0
                if (a,a0)>(b,b0): continue  # symmetric
                l=lmin(a,a0,b,b0)
                if best is None or l<best[0]-1e-11: best=(l,[(a,a0,b,b0)])
                elif abs(l-best[0])<=1e-11: best[1].append((a,a0,b,b0))
        a=(chi+1)//2; a0=(n-chi)//2; b=chi-a; b0=n-chi-a0
        key=min((a,a0,b,b0),(b,b0,a,a0))
        lc=lmin(*key)
        ok = len(best[1])==1 and best[1][0]==key
        if not ok: bad.append((n,chi,lc,best))
for n,chi,lc,best in bad: print(f"n={n} chi={chi} conj={lc:.10f} min={best[0]:.10f} at {best[1]} diff={lc-best[0]:.3e} {'chi>n/2' if 2*chi>n else ''}")
print("failures",len(bad))
