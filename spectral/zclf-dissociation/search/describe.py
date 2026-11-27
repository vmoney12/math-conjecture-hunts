import networkx as nx, sys, re
def describe(g6):
    G=nx.from_graph6_bytes(g6.encode())
    cyc=nx.cycle_basis(G)[0]
    # order cycle
    C=nx.Graph(); C.add_edges_from((cyc[i],cyc[(i+1)%len(cyc)]) for i in range(len(cyc)))
    order=[cyc[0]]; prev=None
    while len(order)<len(cyc):
        cur=order[-1]; nxt=[v for v in C[cur] if v!=prev and v not in order][0]; prev=cur; order.append(nxt)
    H=G.copy(); H.remove_edges_from(C.edges())
    desc=[]
    for i,v in enumerate(order):
        comp=nx.node_connected_component(H,v); T=H.subgraph(comp)
        if len(comp)==1: desc.append('.'); continue
        # describe hanging tree: list of branch sizes from v, and whether each branch is a path
        br=[]
        for u in T[v]:
            T2=T.copy(); T2.remove_node(v); bc=nx.node_connected_component(T2,u); B=T.subgraph(bc|{v})
            ispath=all(d<=2 for _,d in B.degree()) 
            br.append(('P' if ispath else 'T')+str(len(bc)))
        desc.append('+'.join(sorted(br)))
    return len(order),desc
for line in open(sys.argv[1]):
    m=re.match(r'phi=(\d+) k=(\d+) rho=([\d.]+) count=(\d+) (.*)',line.strip())
    phi,k,rho,cnt=int(m[1]),int(m[2]),m[3],int(m[4]); gs=m[5].split()
    n=phi+k
    if phi< (2*n)//3: continue
    for g in gs:
        L,d=describe(g)
        print(f"n={n} phi={phi} k={k} rho={rho} cycle={L} "+' '.join(d))
