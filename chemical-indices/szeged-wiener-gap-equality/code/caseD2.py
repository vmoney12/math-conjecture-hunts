# Zhang-Li Case D with complete blocks (the blocks Lemma 4 does not cover): minimum eta - 2n per order, exceptional graphs left out.
import itertools, networkx as nx
from desc import eta
from fam_pq import exceptional
best={}
for k in (2,3):
  for ps in itertools.combinations_with_replacement(range(2,14),k):
    n = 2 + sum(p-1 for p in ps)
    if n<10 or n>22: continue
    for ss in itertools.product(*[range(1,p) for p in ps]):
      G=nx.Graph(); G.add_edge('u','v')
      for i,(p,s) in enumerate(zip(ps,ss)):
        B=['v']+[(i,j) for j in range(p-1)]; G.add_edges_from(itertools.combinations(B,2))
        for j in range(s): G.add_edge('u',(i,j))
      if exceptional(G): continue
      d=eta(G)-2*n
      if n not in best or d<best[n][0]: best[n]=(d,ps,ss)
for n in sorted(best): print(n, best[n])
