# Build a simple graph G with an edge e=uv such that AG(G) = AG(G-e), from a degree recipe, and verify it two ways.
# Usage: python3 build_verify.py a b "d1,d2,..."(u-side, other neighbours of u) "d1,..."(v-side) out_prefix
import sys, networkx as nx, sympy as sp, mpmath as mp
a,b=int(sys.argv[1]),int(sys.argv[2])
du=[int(x) for x in sys.argv[3].split(',') if x]; dv=[int(x) for x in sys.argv[4].split(',') if x]
out=sys.argv[5]
assert len(du)==a-1 and len(dv)==b-1
G=nx.Graph(); u,v=0,1; G.add_edge(u,v)
nb=[]; k=2
for d in du: G.add_edge(u,k); nb.append((k,d)); k+=1
for d in dv: G.add_edge(v,k); nb.append((k,d)); k+=1
P=max([d-1 for _,d in nb]+[0]); pool=list(range(k,k+P))
for x,d in nb:
    for p in pool[:d-1]: G.add_edge(x,p)
# checks on the construction
assert G.degree(u)==a and G.degree(v)==b
for x,d in nb: assert G.degree(x)==d, (x,d,G.degree(x))
H=G.copy(); H.remove_edge(u,v)
print('n',G.number_of_nodes(),'m',G.number_of_edges(),'G connected',nx.is_connected(G),'G-e connected',nx.is_connected(H))
# Path 1: sympy exact, summing over every edge of both graphs
def AGs(Gr): return sp.nsimplify(0)+sum(sp.Rational(Gr.degree(x)+Gr.degree(y),2)/sp.sqrt(Gr.degree(x)*Gr.degree(y)) for x,y in Gr.edges())
dG=sp.simplify(sp.radsimp(AGs(G)-AGs(H)))
print('sympy exact AG(G)-AG(G-e) =',dG)
print('sympy exact AG(G) =',sp.radsimp(AGs(G)))
# Path 2: mpmath 80 digits, independent formula (x+y)/(2 sqrt(xy)) via mp.sqrt
mp.mp.dps=80
def AGm(Gr): return mp.fsum((mp.mpf(Gr.degree(x))+Gr.degree(y))/(2*mp.sqrt(mp.mpf(Gr.degree(x))*Gr.degree(y))) for x,y in Gr.edges())
print('mpmath AG(G)  =',mp.nstr(AGm(G),40)); print('mpmath AG(G-e)=',mp.nstr(AGm(H),40)); print('mpmath diff =',mp.nstr(AGm(G)-AGm(H),5))
nx.write_edgelist(G,out+'.edgelist',data=False)
with open(out+'.g6','w') as f: f.write(nx.to_graph6_bytes(G,header=False).decode())
print('edge e = (0,1); files',out+'.edgelist',out+'.g6')
