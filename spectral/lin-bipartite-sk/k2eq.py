# For connected bipartite graphs from stdin: report every non-complete-bipartite graph with S_2(D) = 2n-4,
# checking both the direct eigenvalue sum and the characterization (biregular, same-side common neighbour, mu2 >= 2 theta2 - 2).
import sys, numpy as np
from scipy.sparse.csgraph import shortest_path
def dec(s):
    b=[ord(c)-63 for c in s]; n=b[0]; bits=[]
    for v in b[1:]:
        for i in range(5,-1,-1): bits.append((v>>i)&1)
    A=np.zeros((n,n)); k=0
    for j in range(1,n):
        for i in range(j):
            if bits[k]: A[i,j]=A[j,i]=1
            k+=1
    return n,A
cnt=bireg=eqd=eqc=0; ex=[]
for line in sys.stdin:
    g=line.strip(); n,A=dec(g); cnt+=1
    deg=A.sum(1)
    # 2-colour
    col=-np.ones(n,int); col[0]=0; st=[0]
    while st:
        u=st.pop()
        for v in np.nonzero(A[u])[0]:
            if col[v]<0: col[v]=1-col[u]; st.append(v)
    X=np.nonzero(col==0)[0]; Y=np.nonzero(col==1)[0]; a,b=len(X),len(Y)
    m=A.sum()/2
    if m==a*b: continue
    bir = len(set(deg[X]))==1 and len(set(deg[Y]))==1
    D=None
    # direct check only where it can matter: all graphs for small n, else biregular ones
    if bir or n<=11:
        D=shortest_path(A,unweighted=True,directed=False)
        w=np.sort(np.linalg.eigvalsh(D))[::-1]
        direct = abs(w[0]+w[1]-(2*n-4))<1e-8
        if direct and not bir: print("NON-BIREGULAR EQUALITY", g); 
    else: direct=False
    char=False
    if bir:
        bireg+=1
        same_ok = all(D[u,v]==2 for S in (X,Y) for u in S for v in S if u<v)
        if same_ok:
            dX,dY=deg[X][0],deg[Y][0]
            mu2 = n-2-np.sqrt((a-b)**2+(3*b-2*dX)*(3*a-2*dY))
            th=np.sort(np.linalg.eigvalsh(A))[::-1]; th2=th[1]
            char = mu2 >= 2*th2-2-1e-9
    if direct: eqd+=1; ex.append((g,a,b))
    if char: eqc+=1
    if direct!=char: print("MISMATCH", g, direct, char)
print("n=%d graphs=%d biregular-noncomplete=%d equality(direct)=%d equality(characterization)=%d"%(n,cnt,bireg,eqd,eqc))
for g,a,b in ex[:20]: print("   ",g,"parts",a,b)
