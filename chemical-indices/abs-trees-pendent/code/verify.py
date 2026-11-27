# Independent check: build the counterexample tree by hand (networkx), verify order, leaves, tree,
# compute ABS with interval arithmetic, compare with the published minimum for n >= 3p-2.
import networkx as nx, collections
from mpmath import iv, mp
iv.dps=60; mp.dps=60
def h(s): return iv.sqrt(iv.mpf(s-2)/s)
def build(core='path',extra=4):
    G=nx.Graph(); c=0
    def new():
        nonlocal c; c+=1; return c
    fours=[new() for _ in range(4)]
    if core=='path':
        for i in range(3): G.add_edge(fours[i],fours[i+1])
        nthree={fours[0]:3,fours[1]:2,fours[2]:2,fours[3]:3}
    else:  # K_{1,3}
        for i in range(1,4): G.add_edge(fours[0],fours[i])
        nthree={fours[0]:1,fours[1]:3,fours[2]:3,fours[3]:3}
    paths=[]
    for f in fours:
        for _ in range(nthree[f]):
            t=new(); G.add_edge(f,t)
            for _ in range(2):
                a=new(); b=new(); G.add_edge(t,a); G.add_edge(a,b); paths.append((t,a,b))
    nb=[a for (t,a,b) in paths]
    for i in range(extra):          # insert one more degree-2 vertex next to a leaf
        j=i%len(paths); b=paths[j][2]; a=nb[j]; G.remove_edge(a,b); x=new(); G.add_edge(a,x); G.add_edge(x,b); nb[j]=x
    return G
def ABS(G):
    return sum((h(G.degree(u)+G.degree(v)) for u,v in G.edges()), iv.mpf(0))
def published(n,p):  # Alraqad et al. Thm 3 (corrected constant) = Maitreyi et al. Thm 3.1
    t=n-3*p+2
    return p*iv.sqrt(iv.mpf(1)/3)+t*iv.sqrt(iv.mpf(1)/2)+p*iv.sqrt(iv.mpf(3)/5)+(p-3)*iv.sqrt(iv.mpf(2)/3)
for core in ('path','star'):
  for extra in (4,10,46):
    G=build(core,extra); n=G.number_of_nodes(); p=sum(1 for v in G if G.degree(v)==1)
    assert nx.is_tree(G)
    a=ABS(G); b=published(n,p); d=a-b
    print(f"core={core} n={n} p={p} 3p-2={3*p-2} maxdeg={max(dict(G.degree()).values())} degs={sorted(collections.Counter(dict(G.degree()).values()).items())}")
    print(f"   ABS={mp.nstr(a.mid,25)}  published min={mp.nstr(b.mid,25)}  diff in [{mp.nstr(d.a.a,12)}, {mp.nstr(d.b.b,12)}]  below: {d.b<0}")
G=build('path',4); nx.write_graph6(G,'/mnt/project-files/open-problems/chemical-indices/abs-trees-pendent/results/counterexample_n58_p20.g6',header=False)
with open('/mnt/project-files/open-problems/chemical-indices/abs-trees-pendent/results/counterexample_n58_p20.edges','w') as f:
    for u,v in G.edges(): f.write(f"{u} {v}\n")

# ---- every p >= 21: join T*(.,q) with the p=20 tree (remove one pendant path at a degree-3 vertex of each, add an edge)
def tstar(q):   # caterpillar branch tree on q-2 cubic vertices, every pendant edge subdivided once
    G=nx.Graph(); c=[0]
    def new(): c[0]+=1; return ('A',c[0])
    br=[new() for _ in range(q-2)]
    for i in range(len(br)-1): G.add_edge(br[i],br[i+1])
    for b in br:
        for _ in range(3-G.degree(b) if len(br)>1 else 3):
            a=new(); l=new(); G.add_edge(b,a); G.add_edge(a,l)
    return G
def remove_pendant_path(G,deg3vertex):
    for a in list(G.neighbors(deg3vertex)):
        if G.degree(a)==2:
            l=[x for x in G.neighbors(a) if x!=deg3vertex][0]
            if G.degree(l)==1: G.remove_nodes_from([a,l]); return
    raise Exception
for q in (3,4,10,25,42):
    A=tstar(q); B=nx.relabel_nodes(build('path',4),lambda x:('B',x))
    s=[v for v in A if A.degree(v)==3][0]; t=[v for v in B if B.degree(v)==3][-1]
    remove_pendant_path(A,s); remove_pendant_path(B,t)
    C=nx.union(A,B); C.add_edge(s,t)
    assert nx.is_tree(C)
    n=C.number_of_nodes(); p=sum(1 for v in C if C.degree(v)==1); d=ABS(C)-published(n,p)
    print(f"join q={q}: n={n} p={p} 3p-2={3*p-2} maxdeg={max(dict(C.degree()).values())} diff upper end {mp.nstr(d.b.b,15)} below: {d.b<0}")
