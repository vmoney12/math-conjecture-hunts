# Second path: build threshold graphs from creation sequences with networkx, read degrees from the graph,
# evaluate the A3 margin in 50-digit mpmath at every integer c in [max(N,m+1)-1, tail cutoff]. m <= M.
import sys, itertools, networkx as nx
from networkx.algorithms.threshold import threshold_graph, is_threshold_graph
from mpmath import mp, mpf, sqrt
mp.dps=50
M=int(sys.argv[1])
def distinct_parts(m, mx=None):
    if mx is None: mx=m
    if m==0: yield []; return
    for p in range(min(m,mx),0,-1):
        for rest in distinct_parts(m-p,p-1): yield [p]+rest
worst=None; total=0
for m in range(6,M+1):
    for S in distinct_parts(m):
        if len(S)==1: continue
        N=S[0]+1; Sset=set(S)
        cs=['d' if i in Sset else 'i' for i in range(N)]; cs[0]='d'
        G=threshold_graph(cs); assert is_threshold_graph(G)  # vertex i added at step i; 'd' joins all earlier
        assert G.number_of_edges()==m and min(d for _,d in G.degree())>=1
        deg=[d for _,d in G.degree()]; s2=sum(d*d for d in deg); D=m*m+m-s2; assert D>=2
        c0=max(N,m+1)-1; ctail=int(((9*m+m*m*(m+2)**2)/(2*D))**0.5)+1
        for c in range(c0,ctail+1):
            c=mpf(c); g0=sqrt(1+c*c)
            h=lambda x: sqrt((x+1)**2+c*c)-g0
            mg=sum(h(d) for d in deg)-m*h(1)-h(m)
            total+=1
            if worst is None or mg>worst[0]: worst=(mg,m,int(c),S)
            assert mg<0, (m,c,S,mg)
print('M',M,'evaluations',total,'all negative; max margin %.4e at m=%d c=%d S=%s'%(float(worst[0]),worst[1],worst[2],worst[3]))
