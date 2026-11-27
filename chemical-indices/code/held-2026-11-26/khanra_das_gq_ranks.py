import sys, math, networkx as nx
from collections import defaultdict, Counter
cls=sys.argv[1]
def w(x,y): return math.sqrt(2*x*y/(x*x+y*y))
r=lambda v: round(v,9)
s313=math.sqrt(3/13); s5=math.sqrt(5)
def claims(n):
    if cls=='tree': return [(4/s5+n-3,3),(6*s313+6/s5+n-7,7),(4*s313+math.sqrt(3/5)+4/s5+n-6,7),(8*s313+8/s5+n-9,10),(2*math.sqrt(3/5)+2*s313+2/s5+n-5,10),(12*s313+8/s5+n-11,11)]
    if cls=='uni': return [(n,3),(6*s313+2/s5+n-4,5),(4*s313+math.sqrt(3/5)+n-3,5),(8*s313+4/s5+n-6,7),(6*s313+6/s5+n-6,9),(12*s313+4/s5+n-8,9)]
    if cls=='bi': return [(8*s313+n-3,4),(6*s313+2/s5+n-3,6),(12*s313+n-5,5),(4*s313+4/s5+n-3,8),(10*s313+2/s5+n-5,8),(4*s313+math.sqrt(3/5)+n-2,8)]
vals=defaultdict(list); n=None
for line in sys.stdin:
    G=nx.from_graph6_bytes(line.strip().encode()); n=G.number_of_nodes(); D=dict(G.degree())
    pairs=Counter(tuple(sorted((D[u],D[v]))) for u,v in G.edges())
    v=r(sum(w(x,y)*c for (x,y),c in pairs.items()))
    if len(vals[v])<3: vals[v].append((line.strip(),dict(pairs)))
top=sorted(vals,reverse=True)[:7]
cl=claims(n)
print(f"{cls} n={n} distinct values={len(vals)}")
for k in range(6):
    c,nmin=cl[k]
    if n<nmin: print(f"  rank {k+1}: n below the stated range"); continue
    t=top[k] if k<len(top) else None
    st='ok' if t is not None and abs(t-c)<1e-7 else 'MISMATCH'
    print(f"  rank {k+1}: true {t} claimed {r(c)} {st}  e.g. {vals[t][0] if t is not None else ''}")
