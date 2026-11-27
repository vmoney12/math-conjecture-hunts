import numpy as np, itertools, networkx as nx
def nus(G):
    G = nx.convert_node_labels_to_integers(G)
    n = G.number_of_nodes()
    L = nx.laplacian_matrix(G).toarray().astype(float)
    mu = np.linalg.eigvalsh(L)[-1]
    E = sorted(tuple(sorted(e)) for e in G.edges()); eid = {e:i for i,e in enumerate(E)}
    T = [c for c in nx.enumerate_all_cliques(G) if len(c)==3]
    T = [tuple(sorted(c)) for c in T]
    if not T: return mu, 0, 0
    B = np.zeros((len(E), len(T)))
    for k,(a,b,c) in enumerate(T):
        B[eid[(b,c)],k]+=1; B[eid[(a,c)],k]-=1; B[eid[(a,b)],k]+=1
    M = B@B.T if len(E)<=len(T) else B.T@B
    nu1 = np.linalg.eigvalsh(M)[-1]
    return mu, nu1, len(T)
fams = {}
for q in [5,9,13,17,25,29]:
    try: fams[f"Paley({q})"] = nx.paley_graph(q).to_undirected()
    except Exception as ex: pass
for n in range(5,10): fams[f"T({n})"] = nx.line_graph(nx.complete_graph(n))
for a,b in [(3,3),(3,4),(4,4),(4,5)]: fams[f"K{a}xK{b}"] = nx.cartesian_product(nx.complete_graph(a), nx.complete_graph(b))
for n in [6,8,10,12]: fams[f"cocktail{n}"] = nx.complement(nx.Graph([(2*i,2*i+1) for i in range(n//2)]))
fams["Petersen compl"] = nx.complement(nx.petersen_graph())
fams["Schlaefli-like compl Clebsch"] = nx.complement(nx.from_graph6_bytes(b'O~?GW`P@cGs`?W_oYKM?') ) if False else nx.complement(nx.petersen_graph())
fams["icosahedron"] = nx.icosahedral_graph()
for n in [7,9,11]: 
    G = nx.circulant_graph(n, list(range(1,(n-1)//2)))  # complement of C_n
    fams[f"compl C{n}"] = G
for k in [2,3]:
    fams[f"J(6,{k})"] = nx.Graph([(a,b) for a in itertools.combinations(range(6),k) for b in itertools.combinations(range(6),k) if len(set(a)&set(b))==k-1])
fams["H(3,3)"] = nx.cartesian_product(nx.cartesian_product(nx.complete_graph(3),nx.complete_graph(3)),nx.complete_graph(3))
for name,G in fams.items():
    mu,nu1,t = nus(G)
    print(f"{name:24s} n={G.number_of_nodes():3d} mu1={mu:.6f} nu1={nu1:.6f} diff={nu1-mu:+.6f} triangles={t}")
