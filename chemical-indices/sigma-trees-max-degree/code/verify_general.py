# Second path: build the claw tree with networkx for D = 7..30, q = 3..40, compute sigma exactly;
# compare with the counting upper bound for {1,2,D}-trees (max over a of F(a)); and with the DP where available.
import networkx as nx
def FR(n,D):
    best=None
    for a in range(1,n):
        l=(D-2)*a+2; b=n-a-l
        if b<0: break
        v=(D-1)**2*l+2*(D-2)**2*min(a-1,b)
        best=v if best is None or v>best else best
    return best
def claw_tree(q,D):
    G=nx.Graph(); h=[('h',i) for i in range(q)]
    G.add_edge('c',h[0]); G.add_edge('c','s1'); G.add_edge('s1',h[1]); G.add_edge('c','s2'); G.add_edge('s2',h[2])
    for i in range(3,q): G.add_edge(h[i-1],('t',i)); G.add_edge(('t',i),h[i])
    k=0
    for x in h:
        while G.degree(x)<D: G.add_edge(x,('leaf',k)); k+=1
    return G
worst=None
for D in range(7,31):
    for q in range(3,41):
        G=claw_tree(q,D); n=G.number_of_nodes()
        assert nx.is_tree(G) and n==D*q+3 and max(dict(G.degree()).values())==D
        s=sum((G.degree(u)-G.degree(v))**2 for u,v in G.edges())
        gap=s-FR(n,D)
        assert gap>0,(D,q,gap)
        worst=gap if worst is None else min(worst,gap)
print("claw beats every {1,2,D}-tree bound for D=7..30, q=3..40; smallest margin",worst)
for D in range(7,13):
    dp={int(l.split()[3]):int(l.split()[7]) for l in open(f'big_{D}.txt')}
    hits=[q for q in range(3,60) if D*q+3<=400 and dp[D*q+3]>=sum((g.degree(u)-g.degree(v))**2 for g in [claw_tree(q,D)] for u,v in g.edges())]
    print(D,"DP max >= claw value at all n=Dq+3<=400:",len(hits)==len([q for q in range(3,60) if D*q+3<=400]))
for D in (3,4,5,6):
    print(D,"claw minus best {1,2,D} bound at q=10:", (lambda G: sum((G.degree(u)-G.degree(v))**2 for u,v in G.edges()))(claw_tree(10,D)) - FR(10*D+3,D))
