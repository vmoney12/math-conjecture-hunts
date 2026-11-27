# Theorem 4.8 / 4.1 of arXiv 2602.24151: is C_B(G;x,y) real stable? Certificate of failure:
# C_B(G;t,t) has a non-real root t0 (take Im t0>0), then (x,y)=(t0,t0) is a zero in the open upper half-plane squared.
import sys, itertools, networkx as nx, sympy as sp
T=sp.symbols('t')
mode=sys.argv[1]  # chordal r  or  trianglefree
r=int(sys.argv[2]) if mode=='chordal' else 0
ng=npairs=nfail=0; pass_list=[]
for line in sys.stdin:
    G=nx.from_graph6_bytes(line.strip().encode())
    if mode=='chordal':
        if not nx.is_chordal(G) or nx.node_connectivity(G)<r: continue
        if max(len(c) for c in nx.find_cliques(G))>r+2: continue
    ng+=1; cl=list(nx.enumerate_all_cliques(G)); V=list(G.nodes())
    for k in range(1,len(V)+1):
        for B in itertools.combinations(V,k):
            Bs=set(B); npairs+=1
            c={}
            for K in cl:
                d=len(K)+len(Bs.intersection(K)); c[d]=c.get(d,0)+1
            P=sp.Poly(1+sum(v*T**d for d,v in c.items()),T)
            if len(sp.real_roots(P))<P.degree(): nfail+=1
            else: pass_list.append((line.strip(),B))
print(mode,r,"graphs",ng,"nonempty B",npairs,"certified not real stable",nfail,"undecided",len(pass_list),pass_list[:5])
