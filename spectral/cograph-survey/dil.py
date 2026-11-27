# Theorem 6.4 (Lou-Lin): for connected cographs, mult of a distance eigenvalue other than -1,-2 is <= Dilworth number.
# List the equality cases (Open Problem 14.2(ii)) for n <= NMAX.
import sys, numpy as np, networkx as nx
sys.setrecursionlimit(10000)
exec(open('cog.py').read().split("for n in range(2,NMAX+1):")[0].replace("NMAX=int(sys.argv[1])","NMAX=int(sys.argv[1])"))
def dilworth(A):
    n=len(A); N=[set(np.nonzero(A[u])[0]) for u in range(n)]
    le=[[N[u]<= (N[v]|{v}) for v in range(n)] for u in range(n)]
    # classes
    cls=[];rep={}
    for u in range(n):
        for c in cls:
            if le[u][c[0]] and le[c[0]][u]: c.append(u); break
        else: cls.append([u])
    k=len(cls); B=nx.Graph(); B.add_nodes_from([('L',i) for i in range(k)]+[('R',i) for i in range(k)])
    for i in range(k):
        for j in range(k):
            if i!=j and le[cls[i][0]][cls[j][0]]: B.add_edge(('L',i),('R',j))
    M=nx.bipartite.maximum_matching(B,top_nodes=[('L',i) for i in range(k)])
    return k-len(M)//2
for n in range(2,NMAX+1):
    conn[n]=gen(n,'J'); disc[n]=gen(n,'U')
    viol=0; eq=[]; stats={}
    for g in conn[n]:
        A=adj(g); D=2*(np.ones((n,n))-np.eye(n))-A
        w=np.sort(np.linalg.eigvalsh(D)); 
        groups=[];
        for v in w:
            if groups and abs(v-groups[-1][0])<1e-6: groups[-1][1]+=1
            else: groups.append([v,1])
        nt=[(v,c) for v,c in groups if abs(v+1)>1e-6 and abs(v+2)>1e-6]
        if not nt: continue
        M=max(c for v,c in nt); d=dilworth(A)
        if M>d: viol+=1; print("VIOLATION",name(g),M,d)
        if M==d and d>=2: eq.append((name(g),d,[round(v,6) for v,c in nt if c==M]))
        stats[d]=stats.get(d,0)+1
    print("n=%d connected=%d Dilworth distribution=%s violations=%d equality cases with nabla>=2: %d"%(n,len(conn[n]),dict(sorted(stats.items())),viol,len(eq)),flush=True)
    for e in eq[:8]: print("    ",e)
