import sys, networkx as nx
from rd_lib import roman
from fractions import Fraction as F
eq=[]
for line in sys.stdin:
    G=nx.from_graph6_bytes(line.strip().encode()); n=G.number_of_nodes(); g=roman(G)
    hm=sum((G.degree(u)+G.degree(v))**2 for u,v in G.edges())
    if hm==F(50*n,3)-30-g: eq.append((line.strip(), max(d for _,d in G.degree())))
print(n, "equality trees:", len(eq), eq[:3])
