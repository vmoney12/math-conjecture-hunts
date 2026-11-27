# Beam search near the top of the Wiener order among 2-connected graphs: start from C_n, H_{n,1,2}, H_{n,2,2}, H+_{n,2,2}, H_{n,1,3};
# moves = add an edge, delete an edge, move an edge end; keep 2-connected graphs; keep the best distinct graphs each round.
import networkx as nx, sys, itertools
def W(G): return int(nx.wiener_index(G))
def h13(n): return (n**3-2*n**2+11*n-18)//8 if n%2 else (n**3-2*n**2+12*n-16)//8
def h22(n): return (n**3-n**2-n+17)//8 if n%2 else (n**3-n**2-2*n+16)//8
def theta(n,p,q):
    G=nx.Graph(); u,v=0,1; nxt=2
    for L in (p,q,n-p-q+1):
        prev=u
        for _ in range(L-1): G.add_edge(prev,nxt); prev=nxt; nxt+=1
        G.add_edge(prev,v)
    return G
def key(G): return (W(G),G.number_of_edges(),nx.weisfeiler_lehman_graph_hash(G,iterations=4))
n=int(sys.argv[1]); beam=int(sys.argv[2]); rounds=int(sys.argv[3])
seeds=[nx.cycle_graph(n),theta(n,1,2),theta(n,2,2),theta(n,1,3)]
Hp=theta(n,2,2); Hp.add_edge(2,3); seeds.append(Hp)
assert W(seeds[2])==h22(n) and W(seeds[3])==h13(n) and W(Hp)==h22(n)-1, (W(seeds[2]),h22(n),W(seeds[3]),h13(n),W(Hp))
pool={key(G):G for G in seeds}
lo=h13(n)-n  # keep graphs down to a little below H13
for r in range(rounds):
    new={}
    for k,G in sorted(pool.items(),reverse=True)[:beam]:
        E=list(G.edges()); V=list(G.nodes())
        cands=[]
        for a,b in itertools.combinations(V,2):
            if not G.has_edge(a,b): H=G.copy(); H.add_edge(a,b); cands.append(H)
        for a,b in E:
            H=G.copy(); H.remove_edge(a,b); cands.append(H)
            for c in V:
                if c!=a and c!=b and not G.has_edge(a,c): H2=H.copy(); H2.add_edge(a,c); cands.append(H2)
        for H in cands:
            if not nx.is_biconnected(H): continue
            w=W(H)
            if w<lo: continue
            kk=key(H)
            if kk not in pool and kk not in new: new[kk]=H
    pool.update(new)
vals={}
for k,G in pool.items(): vals.setdefault(k[0],[]).append(G)
top=sorted(vals,reverse=True)[:8]
print('n',n,'C',n**3//8 if n%2==0 else (n**3-n)//8,'H22',h22(n),'H22-1',h22(n)-1,'H13',h13(n))
for w in top:
    gs=vals[w]; print('  W',w,'graphs',len(gs),'edges',sorted(set(g.number_of_edges() for g in gs)), 'degseq', [sorted((d for _,d in g.degree()),reverse=True)[:5] for g in gs[:3]])
