# Second code path: build the explicit trees C(n,k) by hand (networkx), evaluate exactly (sympy), compare with Su-Deng Theorem 4(iii).
import networkx as nx, sympy as sp
x,y=sp.symbols('x y')
IDX={'reciprocal Randic sqrt(xy)':sp.sqrt(x*y),'first hyper-Zagreb (x+y)^2':(x+y)**2,'first Gourava x+y+xy':x+y+x*y}
def C(n,k):
    G=nx.Graph(); c=0
    def new(): 
        nonlocal c; c+=1; return c-1
    if k==3:   # spider S(1,1,n-3)
        v=new(); G.add_edge(v,new()); G.add_edge(v,new()); prev=v
        for _ in range(n-3): u=new(); G.add_edge(prev,u); prev=u
        return G
    B=[new() for _ in range(k-2)]
    spare=n-2*k+2-(k-3)          # extra degree-2 vertices, all put on the first connecting path
    for i in range(k-3):
        L=1+(spare if i==0 else 0); prev=B[i]
        for _ in range(L): u=new(); G.add_edge(prev,u); prev=u
        G.add_edge(prev,B[i+1])
    for i,b in enumerate(B):
        for _ in range(2 if i in (0,k-3) else 1): G.add_edge(b,new())
    return G
def value(G,f): return sp.nsimplify(sum(f.subs({x:G.degree(u),y:G.degree(v)}) for u,v in G.edges()))
def bound(f,n,k):
    F=lambda a,b:f.subs({x:a,y:b})
    return k*F(1,2)+(3*k-6)*F(2,3)+(n-4*k+5)*F(2,2)
for n,k in [(7,3),(10,3),(10,4),(13,5),(16,6),(20,5),(28,10),(58,20),(100,20),(118,40),(300,60)]:
    G=C(n,k); assert nx.is_tree(G) and G.number_of_nodes()==n and sum(1 for v in G if G.degree(v)==1)==k and max(d for _,d in G.degree())==3
    for name,f in IDX.items():
        v=sp.simplify(value(G,f)); b=sp.simplify(bound(f,n,k)); d=sp.simplify(b-v)
        assert sp.N(d,50)>0
        print(f"n={n:3d} k={k:2d} {name:30s} tree={v}  claimed bound={b}  bound - tree = {d} = {sp.N(d,15)}")
nx.write_graph6(C(7,3),'S114_n7_k3.g6',header=False)
nx.write_graph6(C(58,20),'C_n58_k20.g6',header=False)
