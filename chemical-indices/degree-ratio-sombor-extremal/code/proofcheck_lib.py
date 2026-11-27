# Second code path (networkx) + check of the proof of DRSO(G) <= DRSO(S_n):
# order vertices by degree (ties by label), charge each edge to its earlier end w, high end u.
# Identity: DRSO = D^2 - sum_e (slack_e - g_e), slack_e = (D-d_u)/d_w + [u != last]*D/d_u, g = psi(r)-r.
# Also checks: min DRSO is P_n uniquely, max is S_n uniquely (n >= 4).
import sys, networkx as nx
from math import sqrt
def psi(r): return sqrt(r*r+1/(r*r))
def drso(G): d=dict(G.degree()); return sum(psi(d[a]/d[b]) for a,b in G.edges())
def check(G):
  n=G.number_of_nodes(); D=n-1; d=dict(G.degree())
  order=sorted(G.nodes(),key=lambda v:(d[v],v)); pos={v:i for i,v in enumerate(order)}; last=order[-1]
  tot=0.0; worst_other=1e9
  for a,b in G.edges():
    w,u=(a,b) if pos[a]<pos[b] else (b,a)
    r=d[u]/d[w]; g=psi(r)-r
    slack=(D-d[u])/d[w]+(D/d[u] if u!=last else 0)
    tot+=slack-g
    if u!=last: worst_other=min(worst_other,slack-g)
  ident=abs(drso(G)-(D*D-tot))<1e-9
  return ident, worst_other
