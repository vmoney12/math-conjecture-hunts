# Random and near-extremal graphs, n = 10..60: DRSO <= star, proof identity, and min = path.
import random, networkx as nx, sys
from math import sqrt
sys.path.insert(0,'.')
from proofcheck_lib import drso, check
random.seed(1); worst=-1e9; bad=0; cnt=0; belowpath=0
for trial in range(6000):
  n=random.randint(10,60); kind=trial%4
  if kind==0: G=nx.gnp_random_graph(n,random.choice([0.05,0.1,0.3,0.6,0.9]),seed=trial)
  elif kind==1: G=nx.random_labeled_tree(n,seed=trial) if hasattr(nx,'random_labeled_tree') else nx.random_tree(n,seed=trial)
  elif kind==2:  # star plus a few random edges
    G=nx.star_graph(n-1); 
    for _ in range(random.randint(1,5)):
      a,b=random.sample(range(1,n),2); G.add_edge(a,b)
  else:  # split graphs K_k join independent set, plus random extras
    k=random.randint(1,max(1,n//3)); G=nx.complete_graph(k)
    for v in range(k,n):
      for h in range(k): G.add_edge(v,h)
    for _ in range(random.randint(0,3)):
      a,b=random.sample(range(n),2); G.add_edge(a,b)
  if not nx.is_connected(G): continue
  G=nx.convert_node_labels_to_integers(G); cnt+=1; n=G.number_of_nodes()
  v=drso(G); star=sqrt((n-1)**4+1); path=sqrt(17)+(n-3)*sqrt(2)
  ok,w=check(G); bad+=not ok
  if v>star+1e-9 or (v>star-1e-9 and not nx.is_isomorphic(G,nx.star_graph(n-1))): print('MAX VIOLATION',n,nx.to_graph6_bytes(G))
  if v<path-1e-9: belowpath+=1
  worst=max(worst,v/star if not nx.is_isomorphic(G,nx.star_graph(n-1)) else 0)
print('graphs',cnt,'identity failures',bad,'largest DRSO/DRSO(star) among non-stars %.6f'%worst,'below path',belowpath)
