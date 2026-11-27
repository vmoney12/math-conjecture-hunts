import networkx as nx, sys
sys.argv=['x']; exec(open('conj4.py').read().split('for fn in sys.argv')[0])
def kite3(n):
    G=nx.complete_graph(3); prev=2
    for v in range(3,n): G.add_edge(prev,v); prev=v
    return G
for n in range(4,11):
    try: L=open(f'dq_{n}.txt').read().strip().split('\n')
    except: continue
    P=nx.path_graph(n); St=nx.star_graph(n-1); Sp=St.copy(); Sp.add_edge(1,2); K3=kite3(n)
    names={'path':P,'star':St,'S+':Sp,'Kin_n,3':K3}
    def nm(g):
        G=nx.from_graph6_bytes(g.encode())
        for k,H in names.items():
            if nx.is_isomorphic(G,H): return k
        return 'other(m=%d)'%G.number_of_edges()
    out=[]
    for l in L[1:9]:
        p=l.split(); out.append(f"{p[0]}={float(p[1]):.4f}:{','.join(nm(g) for g in p[2:])}")
    bad=[]
    for l in L[9:]:
        p=l.split(); m=int(p[0][2:]); gs=p[3:]
        if m<n-1: continue
        res=[is_kite(nx.from_graph6_bytes(g.encode())) for g in gs]
        if not all(res) or len(gs)>1: bad.append((m,len(gs),sum(res)))
    print(n,'|',' '.join(out)); print('   Conj 4.4 per-m maximisers not unique or not kite:',bad)
