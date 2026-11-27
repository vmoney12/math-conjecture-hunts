import networkx as nx, sys
from functools import lru_cache
def WL(G):
    L=nx.line_graph(G); return int(nx.wiener_index(L))
def dumbbell(a,b,l):
    # K_a and K_b joined by a path with l>=1 edges between vertex 0 of K_a and vertex 0 of K_b
    G=nx.complete_graph(a); H=nx.relabel_nodes(nx.complete_graph(b),{i:('b',i) for i in range(b)})
    G=nx.union(G,H); prev=0
    for i in range(1,l): G.add_edge(prev,('p',i)); prev=('p',i)
    G.add_edge(prev,('b',0)); return G
def kn(n):
    N=n*(n-1)//2; E=N*(n-2); return E+2*(N*(N-1)//2-E)
if __name__=='__main__':
  for n in range(3,int(sys.argv[1])+1):
      best=(-1,None)
      for l in range(1,n):
          for a in range(1,n):
              b=n-a-(l-1)
              if b<a: continue
              G=dumbbell(a,b,l); assert G.number_of_nodes()==n
              w=WL(G) if G.number_of_edges()>1 else 0
              if w>best[0]: best=(w,(a,b,l))
      print(n,'K_n',kn(n),'best dumbbell',best[0],best[1],'K_n wins' if kn(n)>best[0] else 'dumbbell wins', flush=True)
