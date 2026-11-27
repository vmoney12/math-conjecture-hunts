import networkx as nx, sys
from math import sqrt
c1=3-2*sqrt(2); c2=-6+4/sqrt(3)+4*sqrt(2/3)
res={}
for n in range(3,int(sys.argv[1])+1):
    worst={}
    for g6 in open(f'cac{n}.g6').read().split():
        G=nx.from_graph6_bytes(g6.encode()); m=G.number_of_edges(); k=m-n+1
        if k==0: continue
        b=sum(1 for _ in nx.bridges(G)); d=dict(G.degree())
        R=sum(1/sqrt(d[u]*d[v]) for u,v in G.edges()); D=nx.diameter(G)
        if b==0: bound=(n-(k-1)*c1)/(n+k-1); typ='b=0'
        else: bound=(n-(k-1)*c1+c2)/(n+k+b-1); typ='b>0'
        s=R/D-bound
        if typ not in worst or s<worst[typ][0]: worst[typ]=(s,g6,k,b,D)
    print(n,worst)
