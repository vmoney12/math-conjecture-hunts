import sys, networkx as nx
def s6(G): return nx.to_sparse6_bytes(nx.convert_node_labels_to_integers(G),header=False).decode().strip()
def path(n): return nx.path_graph(n)
def spider(legs):
    G=nx.Graph(); G.add_node(0); c=1
    for L in legs:
        prev=0
        for _ in range(L): G.add_edge(prev,c); prev=c; c+=1
    return G
def caterpillar(m, pend):  # spine 0..m-1, pend[i] pendants at spine i
    G=nx.path_graph(m); c=m
    for i,k in enumerate(pend):
        for _ in range(k): G.add_edge(i,c); c+=1
    return G
n=int(sys.argv[1]); fam=sys.argv[2]
out=[]
if fam=='path': out.append(path(n))
elif fam=='spider3':
    for a in range(1,n):
        for b in range(a,n):
            c=n-1-a-b
            if c>=b: out.append(spider([a,b,c]))
elif fam=='starlike':   # legs of length 1 and 2 (and 3)
    for b in range(0,(n-1)//2+1):
        for t in range(0,(n-1-2*b)//3+1):
            a=n-1-2*b-3*t
            if a+b+t>=1: out.append(spider([1]*a+[2]*b+[3]*t))
elif fam=='star':
    out.append(spider([1]*(n-1)))
elif fam=='sl2':   # star with up to 4 legs of length 2 or 3
    for b in range(0,5):
        for t in range(0,3):
            a=n-1-2*b-3*t
            if a>=1: out.append(spider([1]*a+[2]*b+[3]*t))
elif fam=='dstar':
    for a in range(1,n-2):
        b=n-2-a
        if b>=a: out.append(caterpillar(2,[a,b]))
elif fam=='broom':  # path of m spine vertices, star of leaves at the end
    for m in range(2,n):
        out.append(caterpillar(m,[0]*(m-1)+[n-m]))
elif fam=='cat1':   # path with one or two extra pendants anywhere
    m=n-1
    for i in range(m): p=[0]*m; p[i]=1; out.append(caterpillar(m,p))
    m=n-2
    for i in range(m):
        for j in range(i,m): p=[0]*m; p[i]+=1; p[j]+=1; out.append(caterpillar(m,p))
elif fam=='equal':  # spiders with k equal legs (+ remainder leg)
    for k in range(2,n):
        L=(n-1)//k; r=n-1-k*L
        if L>=1: out.append(spider([L]*k+([r] if r else [])))
for G in out:
    assert G.number_of_nodes()==n and nx.is_tree(G)
    print(":"+s6(G).lstrip(':'))
