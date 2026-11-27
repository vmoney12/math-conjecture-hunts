# Principal ratio of (head H + pendant path attached at v), n vertices total, computed stably:
# lambda from eigvalsh of the full matrix, then the Perron vector by the path recursion from the free end
# (x_end = 1, growing towards v) and x_H = c (lambda I - A_H)^{-1} e_v scaled to match x_v.
import networkx as nx, numpy as np, subprocess, sys
from mpmath import mp, mpf, matrix, lu_solve, findroot
HMAX=int(sys.argv[1]); NMAX=int(sys.argv[2])
def full(HA,v,n):
    h=HA.shape[0]; A=np.zeros((n,n)); A[:h,:h]=HA; prev=v
    for u in range(h,n): A[prev,u]=A[u,prev]=1; prev=u
    return A
def ratio(HA,v,n):
    h=HA.shape[0]; L=n-h
    lam=np.linalg.eigvalsh(full(HA,v,n))[-1]
    # path p1..pL (p1 adjacent to v), x_{pL}=1
    xs=[0.0]*(L+2); xs[L]=1.0; xs[L+1]=0.0
    for j in range(L-1,0,-1): xs[j]=lam*xs[j+1]-xs[j+2]
    xv=lam*xs[1]-xs[2]
    y=np.linalg.solve(lam*np.eye(h)-HA, np.eye(h)[v]); y=y*(xv/y[v])
    allx=list(y)+xs[1:L+1]
    return max(allx)/min(allx), lam
def is_kite(A):
    n=A.shape[0]; d=A.sum(1).astype(int); ones=[i for i in range(n) if d[i]==1]
    if len(ones)!=1: return False
    path=[ones[0]]; prev=-1; cur=ones[0]
    while True:
        nb=[j for j in range(n) if A[cur,j] and j!=prev]
        if d[cur]<=2 and len(nb)==1 and (d[nb[0]]==2):
            prev,cur=cur,nb[0]; path.append(cur); continue
        break
    rest=[i for i in range(n) if i not in path]
    if not rest: return True
    q=len(rest); sub=A[np.ix_(rest,rest)]
    return sub.sum()==q*(q-1)
def kite_best(n):
    best=(0,0)
    for q in range(2,n):
        r,_=ratio(np.ones((q,q))-np.eye(q),0,n); best=max(best,(r,q))
    return best
heads=[]
for h in range(2,HMAX+1):
    for g in subprocess.run(['nauty-geng','-cq',str(h)],capture_output=True,text=True).stdout.split():
        G=nx.from_graph6_bytes(g.encode());
        if G.number_of_edges()==h*(h-1)//2: continue  # cliques handled by the kite itself
        heads.append((g,nx.to_numpy_array(G)))
for s in range(3,25):
    K=np.ones((s,s))-np.eye(s)
    B=K.copy(); B[1,2]=B[2,1]=0; heads.append((f"K{s}-e",B))
    B=K.copy(); B[1,2]=B[2,1]=0; B[3%s,4%s]=B[4%s,3%s]=0; heads.append((f"K{s}-2e",B))
    B=K.copy(); B[0,1]=B[1,0]=0; heads.append((f"K{s}-e@v",B))
    B=np.zeros((s+1,s+1)); B[:s,:s]=K; B[0,s]=B[s,0]=1; heads.append((f"K{s}+pendant@v",B))
    B=np.zeros((s+1,s+1)); B[:s,:s]=K; B[1,s]=B[s,1]=1; heads.append((f"K{s}+pendant@other",B))
    B=np.zeros((s+1,s+1)); B[:s,:s]=K; B[1,s]=B[s,1]=B[2,s]=B[s,2]=1; heads.append((f"K{s}+deg2vertex",B))
heads=[(g,B) for g,B in heads if nx.is_connected(nx.from_numpy_array(B))]
print("heads:",len(heads),flush=True)
for n in range(5,NMAX+1):
    kb=kite_best(n); best=(0,None,None)
    for g,HA in heads:
        h=HA.shape[0]
        if h>=n: continue
        for v in range(h):
            r,_=ratio(HA,v,n)
            if r>best[0] and not is_kite(full(HA,v,n)): best=(r,g,v)
    rel=best[0]/kb[0]-1
    print(n,"kite q=%d %.10g | best non-kite head-path %.10g (%s, v=%s) rel %.3e %s"%(kb[1],kb[0],best[0],best[1],best[2],rel,"BEATS KITE" if rel>1e-9 else "kite ok"),flush=True)
