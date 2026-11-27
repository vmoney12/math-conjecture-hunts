# Second code path (networkx) for the girth >= 7 theorem and the identity
# EUS = n(n-1) - 2 N_{>=3} - sum_e delta(e), valid for connected graphs of girth >= 5.
import math, sys, glob, re, random
import networkx as nx
def f(a,b): return math.sqrt(a*a+a*b+b*b)
def eus(G): return sum(f(G.degree(u),G.degree(v)) for u,v in G.edges())
def U(n,g):
    G=nx.cycle_graph(g)
    for i in range(g,n): G.add_edge(0,i)
    return G
def closed(n,g):
    s=n-g
    if s==0: return 2*math.sqrt(3)*g
    D=s+2
    return s*math.sqrt(D*D+D+1)+2*math.sqrt(D*D+2*D+4)+2*math.sqrt(3)*(g-2)
# 1. identity on random connected girth>=5 graphs
random.seed(1); checked=0
while checked<300:
    n=random.randint(6,30); G=nx.random_labeled_tree(n) if hasattr(nx,'random_labeled_tree') else nx.random_tree(n)
    for _ in range(random.randint(1,3*n)):
        u,v=random.sample(range(n),2)
        if G.has_edge(u,v): continue
        try: d=nx.shortest_path_length(G,u,v)
        except: d=99
        if d>=4: G.add_edge(u,v)
    if nx.girth(G)<5: continue
    sp=dict(nx.all_pairs_shortest_path_length(G))
    N3=sum(1 for u in G for v in G if u<v and sp[u][v]>=3)
    dl=sum(G.degree(u)+G.degree(v)-f(G.degree(u),G.degree(v)) for u,v in G.edges())
    assert abs(eus(G)-(n*(n-1)-2*N3-dl))<1e-7, (n,)
    checked+=1
print("identity EUS = n(n-1) - 2N3 - sum delta: holds on",checked,"random connected graphs of girth >= 5")
# 2. compare search maxima with U(n,g)
exc=[]
for fn in sorted(glob.glob('g5_n*.txt'), key=lambda s:int(re.findall(r'\d+',s)[1])):
    for line in open(fn):
        m=re.match(r'n=(\d+) girth=(\d+) graphs=(\d+) maxEUS=([\d.]+) maximisers=(\d+) : (\S+)',line)
        if not m: continue
        n,g,cnt,mx,k,g6=int(m[1]),int(m[2]),int(m[3]),float(m[4]),int(m[5]),m[6]
        H=nx.from_graph6_bytes(g6.encode()); assert nx.is_connected(H) and nx.girth(H)==g
        assert abs(eus(H)-mx)<1e-6
        cu=closed(n,g); assert abs(cu-eus(U(n,g)))<1e-9
        isU=nx.is_isomorphic(H,U(n,g))
        if isU: assert abs(mx-cu)<1e-6 and k==1
        else: exc.append((n,g,mx,cu,H.number_of_edges(),sorted((d for _,d in H.degree()),reverse=True),g6))
print("exceptions (n, g, max EUS, EUS(U), edges, degrees, graph6):")
for e in exc: print(" n=%d g=%d max=%.6f U=%.6f m=%d degrees=%s %s"%(e[0],e[1],e[2],e[3],e[4],e[5],e[6]))
print("all other (n,g) with 5<=g<=n<=17: unique maximiser is U(n,g)")
