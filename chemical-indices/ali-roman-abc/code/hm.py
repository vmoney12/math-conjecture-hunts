import sys, math, networkx as nx
from rd_lib import roman
from fractions import Fraction as F
worst={}
for line in sys.stdin:
    G=nx.from_graph6_bytes(line.strip().encode()); n=G.number_of_nodes(); g=roman(G)
    hm=sum((G.degree(u)+G.degree(v))**2 for u,v in G.edges())
    gap=hm-(F(50*n,3)-30-g)
    if n not in worst or gap<worst[n][0]: worst[n]=(gap,g,line.strip())
for n,(gap,g,s) in worst.items(): print(f"n={n} min(HM1 - bound)={gap} ({float(gap):.4f}) at GammaR={g} {s} {'FAIL' if gap<0 else 'ok'}")
