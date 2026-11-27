# Exhaustive search over graph6 input: for each graph compute clique polynomial C(G,x)=1+sum c_i x^i,
# flatness (every edge in <=2 triangles), omega, isolated triangles (three vertices with no common neighbour),
# and whether C is real-rooted (numpy screen with a loose threshold, then exact sympy count with multiplicity).
import sys, networkx as nx, numpy as np, sympy as sp
x=sp.symbols('x')
mode=sys.argv[1]   # k4free | conj1 | thm31 (connected K4-free flat, no isolated edge)
counts={'graphs':0,'cand':0,'bad':0}; bad=[]
for line in sys.stdin:
    s=line.strip()
    if not s: continue
    G=nx.from_graph6_bytes(s.encode()); counts['graphs']+=1
    adj={v:set(G[v]) for v in G}
    if mode in ('conj1','thm31'):
        if any(len(adj[u]&adj[v])>2 for u,v in G.edges()): continue
    if mode=='thm31' and any(not (adj[u]&adj[v]) for u,v in G.edges()): continue
    c={}
    om=0
    for K in nx.enumerate_all_cliques(G):
        k=len(K); c[k]=c.get(k,0)+1; om=max(om,k)
        if mode in ('k4free','thm31') and k>=4: break
        if mode=='conj1' and k>=5: break
    if mode in ('k4free','thm31') and om>=4: continue
    if mode=='conj1' and om>=5: continue
    isotri = any(not (adj[a]&adj[b]&adj[cc]) for a,b,cc in (K for K in nx.enumerate_all_cliques(G) if len(K)==3)) if mode=='conj1' else False
    counts['cand']+=1
    coef=[c.get(k,0) for k in range(om,0,-1)]+[1]
    r=np.roots(coef)
    if np.max(np.abs(r.imag))>1e-9:
        P=sp.Poly(coef,x); nreal=len(sp.real_roots(P))
        if nreal<P.degree():
            counts['bad']+=1; bad.append((s,coef[::-1],nreal,isotri))
print(mode,counts)
for b in bad[:12]: print('NOT REAL-ROOTED',b[0],'C coeffs (c0..)',b[1],'real roots',b[2],'has isolated triangle',b[3])
