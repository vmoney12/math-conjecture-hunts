# independent check: explicit H, direct spectra, mpmath bound
import numpy as np, networkx as nx, mpmath as mp
mp.mp.dps=40
# G: incidence graph of the (64,28,12) design from bent f=x1x2+x3x4+x5x6 on F_2^6, plus a pendant vertex
G=nx.Graph()
D=[x for x in range(64) if (((x&1)&((x>>1)&1))+(((x>>2)&1)&((x>>3)&1))+(((x>>4)&1)&((x>>5)&1)))%2==1]
assert len(D)==28
for g in range(64):
    for d in D: G.add_edge(('p',d^g),('b',g))
G.add_edge(('p',0),'pend')
assert nx.is_connected(G) and nx.is_bipartite(G) and G.number_of_nodes()==129
# H: X1 (43) ~ all Y; X2 (21) ~ Y1 (43); Y2 (22)
H=nx.Graph()
X1=[('x1',i) for i in range(43)]; X2=[('x2',i) for i in range(21)]; Y1=[('y1',i) for i in range(43)]; Y2=[('y2',i) for i in range(22)]
H.add_edges_from((a,b) for a in X1 for b in Y1+Y2); H.add_edges_from((a,b) for a in X2 for b in Y1)
assert nx.is_connected(H) and nx.is_bipartite(H) and H.number_of_nodes()==129
eg=np.sort(np.linalg.eigvalsh(nx.to_numpy_array(G)))[::-1]
eh=np.sort(np.linalg.eigvalsh(nx.to_numpy_array(H)))[::-1]
sig=np.abs(eg-eh).sum()
print('sigma(G,H) =',sig, ' lambda1(G)',eg[0],' lambda1(H)',eh[0],eh[1])
# design check: B B^T = 16 I + 12 J
B=np.zeros((64,64))
for g in range(64):
    for d in D: B[d^g,g]=1
print('design check', np.allclose(B@B.T, 16*np.eye(64)+12*np.ones((64,64))))
n=129;k=64;a,b=65,64
x=mp.mpf(1); 
g=lambda x: -2*x+2*mp.sqrt((k-1)*(x*n/mp.mpf(2)-x*x))
xs=mp.findroot(lambda x: mp.diff(g,x), 28.2)
bound=2*mp.sqrt(a*b)+g(xs)
print('upper bound on secc(K_{65,64}) =',mp.nstr(bound,15),'at x =',mp.nstr(xs,10))
print('margin =', sig-float(bound))
# sanity: sigma(K_{65,64}, G) itself
K=nx.complete_bipartite_graph(65,64); ek=np.sort(np.linalg.eigvalsh(nx.to_numpy_array(K)))[::-1]
print('sigma(K,G) =',np.abs(ek-eg).sum(),' sigma(K,H) =',np.abs(ek-eh).sum())
