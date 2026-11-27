# Second code path: networkx trees, brute-force domination and independence numbers, n <= 12.
import networkx as nx, itertools, sys
from math import sqrt
def f(a,b): return sqrt(a*a+a*b+b*b)
def F(a,b): return (a+b)*sqrt(a*a+b*b)
def gamma(G):
  V=list(G); N={v:set(G[v])|{v} for v in V}
  for k in range(1,len(V)+1):
    for S in itertools.combinations(V,k):
      cov=set().union(*(N[v] for v in S))
      if len(cov)==len(V): return k
def beta(G):
  V=list(G)
  for k in range(len(V),0,-1):
    for S in itertools.combinations(V,k):
      if all(not G.has_edge(a,b) for a,b in itertools.combinations(S,2)): return k
out=open('brute_n4_12.txt','w')
for n in range(4,13):
  R={}
  for T in nx.nonisomorphic_trees(n):
    d=dict(T.degree()); eu=sum(f(d[a],d[b]) for a,b in T.edges()); eso=sum(F(d[a],d[b]) for a,b in T.edges())
    g=gamma(T); b=beta(T)
    for key,v in ((('EU|gamma',g),eu),(('EU|beta',b),eu),(('ESO|gamma',g),eso)):
      lo,hi=R.get(key,(1e300,-1e300)); R[key]=(min(lo,v),max(hi,v))
  for (t,k),(lo,hi) in sorted(R.items()): out.write(f'n {n} {t} {k} min {lo:.10f} max {hi:.10f}\n')
out.close()
