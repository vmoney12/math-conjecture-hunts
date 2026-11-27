"""Independent second code path: networkx invariants + mpmath interval arithmetic for indices."""
import networkx as nx, itertools
from mpmath import iv, mp
iv.dps=60
def G_of(g6): return nx.from_graph6_bytes(g6.encode() if isinstance(g6,str) else g6)
def idx(G):
    d=dict(G.degree()); E=list(G.edges()); S=lambda f: sum((f(iv.mpf(d[u]),iv.mpf(d[v])) for u,v in E), iv.mpf(0))
    out=dict(
      M1=sum(iv.mpf(d[v])**2 for v in G), M2=S(lambda a,b:a*b), F=sum(iv.mpf(d[v])**3 for v in G),
      R=S(lambda a,b:1/iv.sqrt(a*b)), RM1=S(lambda a,b:1/(a*b)), H=S(lambda a,b:2/(a+b)), SC=S(lambda a,b:1/iv.sqrt(a+b)),
      GA=S(lambda a,b:2*iv.sqrt(a*b)/(a+b)), ABC=S(lambda a,b:iv.sqrt((a+b-2)/(a*b))),
      SO=S(lambda a,b:iv.sqrt(a*a+b*b)), SORED=S(lambda a,b:iv.sqrt((a-1)**2+(b-1)**2)), ESO=S(lambda a,b:(a+b)*iv.sqrt(a*a+b*b)),
      EU=S(lambda a,b:iv.sqrt(a*a+b*b+a*b)), SDD=S(lambda a,b:(a*a+b*b)/(a*b)), ISI=S(lambda a,b:a*b/(a+b)),
      IRR=S(lambda a,b:abs(a-b)), SIGMA=S(lambda a,b:(a-b)**2), ID=sum(1/iv.mpf(d[v]) for v in G), R12=S(lambda a,b:iv.sqrt(a*b)))
    if all(d[u]+d[v]>2 for u,v in E): out['AZI']=S(lambda a,b:(a*b/(a+b-2))**3)
    return out
def inv(G):
    n=G.number_of_nodes(); V=list(G)
    o=dict(N=n,M=G.number_of_edges(),MIND=min(dict(G.degree()).values()),MAXD=max(dict(G.degree()).values()),
           PEND=sum(1 for v in G if G.degree(v)==1))
    if nx.is_connected(G):
        o.update(DIAM=nx.diameter(G),RAD=nx.radius(G),W=nx.wiener_index(G))
    o['ALPHA']=max(len(c) for c in nx.find_cliques(nx.complement(G))) if n>0 else 0
    o['OMEGA']=max(len(c) for c in nx.find_cliques(G))
    o['NU']=len(nx.max_weight_matching(G,maxcardinality=True))
    try: o['GIRTH']=nx.girth(G)
    except Exception: o['GIRTH']=float('inf')
    return o
def certify(g6, slack_fn):
    """slack_fn(I, V) -> interval; returns (interval, certified_negative)"""
    G=G_of(g6); I=idx(G); V=inv(G); s=slack_fn(I,V)
    return s, (s.b < 0)
