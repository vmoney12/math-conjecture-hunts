# Second code path: networkx + exact rational arithmetic, brute-force over all matchings.
import sys, networkx as nx
from fractions import Fraction
def matchings(edges, used, start, cur, out):
    out.append(list(cur))
    for i in range(start, len(edges)):
        u,v = edges[i]
        if u in used or v in used: continue
        used.add(u); used.add(v); cur.append((u,v))
        matchings(edges, used, i+1, cur, out)
        cur.pop(); used.discard(u); used.discard(v)
def mustar(G):
    E = list(G.edges()); out=[]; matchings(E,set(),0,[],out)
    best=None
    for M in out:
        cov = {x for e in M for x in e}
        if all(u in cov or v in cov for u,v in E):
            if best is None or len(M)<best: best=len(M)
    return best
n = int(sys.argv[1]); worst=Fraction(0); cex=0; eq=0; cnt=0
for line in sys.stdin:
    G = nx.from_graph6_bytes(line.strip().encode()); cnt+=1
    H = sum(Fraction(2, G.degree(u)+G.degree(v)) for u,v in G.edges())
    mu = mustar(G); r = Fraction(mu)/H
    if r>worst: worst=r; wg=line.strip()
    if r>1: cex+=1
    if r==1: eq+=1
print(f"n={n} graphs {cnt} cex {cex} eq {eq} max_ratio {float(worst):.6f} = {worst} ({wg})")
