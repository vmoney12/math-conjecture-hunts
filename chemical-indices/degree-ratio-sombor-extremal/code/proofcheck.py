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
n0,n1=int(sys.argv[1]),int(sys.argv[2])
for n in range(n0,n1+1):
  star=sqrt((n-1)**4+1); path=sqrt(17)+(n-3)*sqrt(2) if n>=3 else None
  cnt=0; bad=0; wo=1e9; mx=-1; mn=1e9; nmx=nmn=0
  for G in nx.graph_atlas_g() if False else []: pass
  import subprocess
  p=subprocess.run(['nauty-geng','-cq',str(n)],capture_output=True,text=True).stdout.split()
  for s in p:
    G=nx.from_graph6_bytes(s.encode()); cnt+=1
    ok,w=check(G); bad+= (not ok); wo=min(wo,w)
    v=drso(G)
    if v>mx+1e-9: mx,nmx=v,1
    elif abs(v-mx)<=1e-9: nmx+=1
    if v<mn-1e-9: mn,nmn=v,1
    elif abs(v-mn)<=1e-9: nmn+=1
  print(f'n={n} graphs={cnt} identity_failures={bad} min_surplus_edges_off_last={wo:.4f} max={mx:.10f} (star {star:.10f}) count={nmx} min={mn:.10f} (path {path:.10f}) count={nmn}')
