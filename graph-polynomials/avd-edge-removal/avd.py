import networkx as nx, itertools, sys
from fractions import Fraction
def avd(G):
    V=list(G.nodes()); N={v:set(G[v])|{v} for v in V}; cnt=0; tot=0
    for r in range(len(V)+1):
        for S in itertools.combinations(V,r):
            D=set().union(*[N[v] for v in S]) if S else set()
            if len(D)==len(V): cnt+=1; tot+=r
    return Fraction(tot,cnt)
def star_forest(G):  # disjoint union of stars and isolated vertices (empty graphs)
    return all(nx.is_tree(G.subgraph(C)) and nx.diameter(G.subgraph(C))<=2 for C in nx.connected_components(G))
if __name__=="__main__":
  P4=nx.path_graph(4); print('avd P4',avd(P4)); H=P4.copy(); H.remove_edge(1,2); print('avd P4 minus middle edge',avd(H))
  nmax=int(sys.argv[1]) if len(sys.argv)>1 else 6
  for n in range(2,nmax+1):
      fails=[]; total=0
      for G in nx.graph_atlas_g():
          if G.number_of_nodes()!=n or G.number_of_edges()==0: continue
          if star_forest(G): continue
          total+=1; a=avd(G); ok=False
          for u,v in G.edges():
              if G.degree(u)==1 or G.degree(v)==1: continue
              H=G.copy(); H.remove_edge(u,v)
              if avd(H)>a: ok=True; break
          if not ok: fails.append(nx.to_graph6_bytes(G,header=False).decode().strip())
      print('n',n,'graphs',total,'no strictly increasing non-pendant edge:',len(fails),fails[:6])
