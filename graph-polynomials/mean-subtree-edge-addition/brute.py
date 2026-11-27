import sys, itertools, random, subprocess, networkx as nx
from fractions import Fraction
import sympy as sp
def expand(k,m,edges):
    G=nx.Graph(); cls=[]; idx=0
    for c in range(k):
        cls.append(list(range(idx,idx+m[c]))); idx+=m[c]
    G.add_nodes_from(range(idx))
    for c in range(k):
        for a,b in itertools.combinations(cls[c],2): G.add_edge(a,b)
    for a,b in edges:
        for x in cls[a]:
            for y in cls[b]: G.add_edge(x,y)
    return G,cls
def tau(H):
    if H.number_of_nodes()==1: return 1
    V=list(H.nodes()); ix={v:i for i,v in enumerate(V)}; n=len(V)
    L=sp.zeros(n,n)
    for a,b in H.edges(): i,j=ix[a],ix[b]; L[i,j]-=1; L[j,i]-=1; L[i,i]+=1; L[j,j]+=1
    return int(L[1:,1:].det())
def mu(G):
    V=list(G.nodes()); a=b=0
    for r in range(1,len(V)+1):
        for S in itertools.combinations(V,r):
            H=G.subgraph(S)
            if nx.is_connected(H):
                t=tau(H); a+=r*t; b+=t
    return Fraction(a,b)
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
lines=[]
for trial in range(8):
    k=random.randint(2,5); m=[random.randint(1,3) for _ in range(k)]
    while True:
        E=[(a,b) for a in range(k) for b in range(a+1,k) if random.random()<0.5]
        H=nx.Graph(); H.add_nodes_from(range(k)); H.add_edges_from(E)
        if nx.is_connected(H) and len(E)<k*(k-1)//2: break
    if sum(m)>9: continue
    lines.append((k,m,E))
inp="".join(f"{k} {' '.join(map(str,m))} {len(E)} {' '.join(f'{a} {b}' for a,b in E)}\n" for k,m,E in lines)
out=subprocess.run(["./msub","v"],input=inp,capture_output=True,text=True).stdout
print(out)
for k,m,E in lines:
    G,cls=expand(k,m,E); m0=mu(G)
    print(k,m,E,"brute mu",float(m0))
    for a in range(k):
        for b in range(a+1,k):
            if (a,b) in E: continue
            H=G.copy(); H.add_edge(cls[a][0],cls[b][0]); print("  pair",a,b,"delta %.15e"%float(mu(H)-m0))
