# Mandal-Manna Conjecture 10.10: for connected C-graphs, every D^Q eigenvalue that is not a local block eigenvalue has multiplicity <= Dilworth number.
# C(a1)=edgeless; C(a1..ai)=complement(C(a1..a_{i-1}) + K_{ai}). Local block eigenvalues: Tr_i - 1 (clique block) / Tr_i - 2 (independent block), mult a_i - 1.
import sys, numpy as np, itertools
from dilw import dilworth
from scipy.sparse.csgraph import shortest_path
NMAX=int(sys.argv[1])
def cgraph(alpha):
    A=np.zeros((alpha[0],alpha[0])); blocks=[list(range(alpha[0]))]; o=alpha[0]
    for a in alpha[1:]:
        n0=A.shape[0]; B=np.zeros((n0+a,n0+a)); B[:n0,:n0]=A; B[n0:,n0:]=1-np.eye(a)
        A=1-B-np.eye(n0+a); blocks.append(list(range(n0,n0+a)))
    return A,blocks
def comps(n):
    for cuts in itertools.product([0,1],repeat=n-1):
        a=[];c=1
        for b in cuts:
            if b: a.append(c); c=1
            else: c+=1
        a.append(c); yield tuple(a)
ex109=None
for n in range(2,NMAX+1):
    tot=vA=vB=0; eqA=0; worst=None
    for alpha in comps(n):
        if len(alpha)<2: continue
        A,blocks=cgraph(alpha); D=shortest_path(A,unweighted=True,directed=False)
        Tr=D.sum(1); DQ=np.diag(Tr)+D
        w=np.sort(np.linalg.eigvalsh(DQ)); tot+=1
        # local values with multiplicities
        loc={}
        for bl in blocks:
            if len(bl)>=2:
                u,v=bl[0],bl[1]; val=Tr[u]-(1 if A[u,v] else 2)
                key=round(val,6); loc[key]=loc.get(key,0)+len(bl)-1
        groups={}
        for x in w: key=round(x,6); groups[key]=groups.get(key,0)+1
        d=dilworth(A)
        # interpretation A: values not equal to any local value
        mA=max([c for k,c in groups.items() if k not in loc] or [0])
        # interpretation B: multiplicity left after removing the local copies (quotient multiplicity)
        mB=max([c-loc.get(k,0) for k,c in groups.items()] or [0])
        if mA>d: vA+=1; worst=worst or (alpha,'A',mA,d)
        if mB>d: vB+=1; worst=worst or (alpha,'B',mB,d)
        if mA==d and d>=2: eqA+=1
        if alpha==(1,3,1,2): ex109=(sorted(groups.items()),loc,d)
    print("n=%d C-graphs=%d violations(A: non-local values)=%d violations(B: quotient multiplicity)=%d equalityA(nabla>=2)=%d first=%s"%(n,tot,vA,vB,eqA,worst),flush=True)
print("Example 10.9 C(1,3,1,2): spectrum",ex109)
