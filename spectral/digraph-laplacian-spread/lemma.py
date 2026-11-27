# Check the regular-multigraph lemma on every multigraph with multiplicities 0,1,2 on n vertices:
# if M is regular and the e-perp spectrum of L(M) has spread <= 2, then M or 2K_n - M is
# empty, a perfect matching, the cocktail party graph, or K_n.
import numpy as np, itertools, sys
n=int(sys.argv[1]); pairs=list(itertools.combinations(range(n),2)); P=len(pairs)
U,_,_=np.linalg.svd(np.eye(n)-np.ones((n,n))/n); Q=U[:,:n-1]
def kind(Mm):
    vals=set(Mm[i][j] for i,j in pairs)
    for comp in (False,True):
        X=[[ (2-Mm[i][j] if comp else Mm[i][j]) if i!=j else 0 for j in range(n)] for i in range(n)]
        v=set(X[i][j] for i,j in pairs)
        if v<= {0,1}:
            deg=[sum(r) for r in X]
            if len(set(deg))==1 and deg[0] in (0,1,n-2,n-1): return ("simple-deg%d"%deg[0])+("-comp" if comp else "")
    return None
bad=0; cnt=0; tally={}
for code in range(3**P):
    c=code; Mm=[[0]*n for _ in range(n)]
    for (i,j) in pairs: Mm[i][j]=Mm[j][i]=c%3; c//=3
    deg=[sum(r) for r in Mm]
    if len(set(deg))!=1: continue
    A=np.array(Mm,float); L=np.diag(A.sum(1))-A
    w=np.linalg.eigvalsh(Q.T@L@Q); sp=w[-1]-w[0]
    if sp<=2+1e-9:
        cnt+=1; k=kind(Mm)
        if k is None: bad+=1; print("BAD",Mm,sp)
        else: tally[(k,round(sp,9))]=tally.get((k,round(sp,9)),0)+1
print("n",n,"regular with spread<=2:",cnt,"not in list:",bad); print(sorted(tally.items()))
