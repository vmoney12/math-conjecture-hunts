import subprocess, networkx as nx
from fractions import Fraction as F
from base import c, distinct_parts, degs
cases=[(6, 5, 10), (7, 6, 12), (8, 6, 13), (9, 6, 14), (10, 6, 15), (11, 7, 17), (12, 7, 18), (13, 7, 19), (14, 7, 20), (15, 7, 21)]
for k,n,m in cases:
    ck=c(k); B=1-F(1,n-1)+ck
    out=subprocess.run(['nauty-geng','-cq','-d2',str(n),f'{m}:{m}'],capture_output=True,text=True).stdout.split()
    eq=[];bad=0
    for g6 in out:
        G=nx.from_graph6_bytes(g6.encode()); C=sum(1-F(1,d) for _,d in G.degree())
        if C<B: bad+=1
        if C==B: eq.append(g6)
    # expected extremal: K1 v H*, H* the cost minimiser on n-1 vertices
    print(k,n,m,"graphs",len(out),"below bound",bad,"attaining",len(eq),eq[:3])
