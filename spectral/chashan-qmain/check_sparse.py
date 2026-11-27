# Exact sparse check of the Cha-Shan conditions for a graph given as an adjacency list, plus a numeric eigenvalue cross-check.
import numpy as np, networkx as nx
from fractions import Fraction
def det3(M):
    return (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))
def check_sparse(G,Vp,a,b,t,numeric=True):
    nodes=sorted(G); idx={v:i for i,v in enumerate(nodes)}; n=len(nodes)
    adj=[[idx[u] for u in G[v]] for v in nodes]; d=[len(x) for x in adj]
    sig=[1 if v in Vp else -1 for v in nodes]
    Qv=lambda x:[d[i]*x[i]+sum(x[j] for j in adj[i]) for i in range(n)]
    one=[1]*n; Q1=Qv(one); Q2=Qv(Q1); Q3=Qv(Q2)
    ok_bip=all(sig[i]!=sig[j] for i in range(n) for j in adj[i])
    ok_eq=all(Q2[i]-a*Q1[i]+b==t*sig[i] for i in range(n))
    ok_q3=all(Q3[i]==a*Q2[i]-b*Q1[i] for i in range(n))
    # independence of 1, Q1, Q2: find a nonzero 3x3 minor (pick one V+ row, one V- row, and a row whose degree differs within its class)
    rows=None
    dp={}; dm={}
    for i in range(n): (dp if sig[i]==1 else dm).setdefault(d[i],i)
    if len(dp)>1: rows=[list(dp.values())[0],list(dp.values())[1],next(iter(dm.values()))]
    elif len(dm)>1: rows=[list(dm.values())[0],list(dm.values())[1],next(iter(dp.values()))]
    indep=False
    if rows: indep=det3([[1,Q1[r],Q2[r]] for r in rows])!=0
    semireg=len(dp)==1 and len(dm)==1
    conn=nx.is_connected(G); unequal=sum(1 for s in sig if s==1)!=sum(1 for s in sig if s==-1)
    ok=ok_bip and ok_eq and ok_q3 and indep and conn and not semireg and unequal and a*a>4*b
    info=dict(n=n,e=G.number_of_edges(),Vplus=len(Vp),Vminus=n-len(Vp),degs_plus=sorted(dp),degs_minus=sorted(dm),cyclomatic=G.number_of_edges()-n+1,
              bip=ok_bip,eq=ok_eq,Q3=ok_q3,rank3=indep,connected=conn)
    if numeric and n<=6000:
        A=nx.to_numpy_array(G,nodelist=nodes); Q=A+np.diag(A.sum(1))
        ev,U=np.linalg.eigh(Q); proj=(U.T@np.ones(n))**2; groups={}
        for e,p in zip(ev,proj): groups[round(e,6)]=groups.get(round(e,6),0)+p
        mains=sorted(k for k,p in groups.items() if p>1e-8); r=sorted(np.roots([1,-a,b]).real)
        okn=len(mains)==3 and abs(mains[0])<1e-6 and abs(mains[1]-r[0])<1e-6 and abs(mains[2]-r[1])<1e-6
        info["numeric_mains"]=[round(x,6) for x in mains]; ok=ok and okn
    return ok,info
