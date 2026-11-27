# Is there z >= 0 (zero on endpoints of unbalanced edges), y with z <= y <= 2z, c, such that D z + y = c*1, sum z = 1?
import sys, numpy as np, networkx as nx
from scipy.optimize import linprog
def test(g6):
    G=nx.from_graph6_bytes(g6.encode()); V=list(G); n=len(V); idx={v:i for i,v in enumerate(V)}
    d=dict(nx.all_pairs_shortest_path_length(G)); D=np.array([[d[u][v] for v in V] for u in V],float)
    Tr={v:sum(d[v].values()) for v in V}
    mo=sum(abs(Tr[u]-Tr[v]) for u,v in G.edges())
    U={x for e in G.edges() if Tr[e[0]]!=Tr[e[1]] for x in e}
    free=[i for i,v in enumerate(V) if v not in U]
    if not free: return mo, None, "all vertices on unbalanced edges"
    k=len(free); # variables: z_free (k), y_free (k), c (1)
    nv=2*k+1
    Aeq=[]; beq=[]
    for h in range(n):
        row=np.zeros(nv)
        for j,i in enumerate(free):
            row[j]=D[h,i]
            if i==h: row[k+j]=1.0
        row[-1]=-1.0; Aeq.append(row); beq.append(0.0)
    row=np.zeros(nv); row[:k]=1; Aeq.append(row); beq.append(1.0)
    Aub=[]; bub=[]
    for j in range(k):
        r=np.zeros(nv); r[j]=1; r[k+j]=-1; Aub.append(r); bub.append(0)   # z <= y
        r=np.zeros(nv); r[k+j]=1; r[j]=-2; Aub.append(r); bub.append(0)   # y <= 2z
    res=linprog(np.zeros(nv),A_ub=np.array(Aub),b_ub=bub,A_eq=np.array(Aeq),b_eq=beq,bounds=[(0,None)]*nv,method="highs")
    if res.status==0:
        z={V[i]:res.x[j] for j,i in enumerate(free)}; return mo, res.x, ("FEASIBLE", {v:round(x,4) for v,x in z.items() if x>1e-9}, "c=",round(res.x[-1],4))
    return mo, None, "infeasible"
for line in sys.stdin:
    g=line.split()[0] if not line.startswith("MO") else line.split()[2]
    mo,x,info=test(g); print(g, "Mo", mo, info)
