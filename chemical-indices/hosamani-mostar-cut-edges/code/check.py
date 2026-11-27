# Second code path (networkx): bridges, Mostar index from the definition; compares with Hosamani arXiv 2604.06839 Thm 3.1, 4.1, 5.1.
import networkx as nx, sys, subprocess
def mo(G):
    d=dict(nx.all_pairs_shortest_path_length(G)); s=0
    for u,v in G.edges():
        nu=sum(1 for w in G if d[u][w]<d[v][w]); nv=sum(1 for w in G if d[v][w]<d[u][w]); s+=abs(nu-nv)
    return s
def t31(n,k): return k*(n-2)+(n-k-1)*k
def t41(n,k): return sum(abs(n-2*((n-k-1)//2+i)) for i in range(1,k+1))
for n in range(4,8):
    out=subprocess.run(["nauty-geng","-cq",str(n)],capture_output=True,text=True).stdout.split()
    mx={};mn={}
    for g in out:
        G=nx.from_graph6_bytes(g.encode()); k=sum(1 for _ in nx.bridges(G)); m=mo(G)
        if k not in mx or m>mx[k][0]: mx[k]=(m,g)
        if k not in mn or m<mn[k][0]: mn[k]=(m,g)
    for k in sorted(mx):
        if k==0: continue
        print(f"n={n} k={k}: max Mo {mx[k][0]} ({mx[k][1]}) vs Thm3.1 {t31(n,k)}; min Mo {mn[k][0]} ({mn[k][1]}) vs Thm4.1 {t41(n,k)}")
# family: complete split graph K_a + independent b, with k pendant leaves on one clique vertex x
print("family K_a v bK_1 with k leaves at a clique vertex")
for (a,b,k) in [(2,2,1),(2,3,1),(3,6,1),(4,8,2),(5,10,3),(7,14,1),(10,20,5)]:
    G=nx.complete_graph(a); 
    for j in range(b):
        G.add_node(("i",j)); G.add_edges_from((x,("i",j)) for x in range(a))
    for j in range(k): G.add_edge(0,("p",j))
    n=G.number_of_nodes(); kk=sum(1 for _ in nx.bridges(G)); mu=G.number_of_edges()-n+1
    print(f"a={a} b={b} k={k}: n={n} bridges={kk} Mo={mo(G)}  Thm3.1 bound {t31(n,kk)}  Thm5.1 bound {t31(n,kk)+mu*(n-3)} (mu={mu})")
