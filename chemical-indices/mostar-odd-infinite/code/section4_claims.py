# Test the paper's Section 4 empirical claims on the Mo = 3 and Mo = 5 graphs found here.
import sys; sys.path.insert(0,'.')
import networkx as nx
from collections import Counter
from build import build, mostar_def
from fam3 import seq3
gs=[]
for line in open('mo35_examples.txt'):
    p=dict(x.split('=',1) for x in line.split() if '=' in x and x.split('=')[0] in('Mo','n','L','g6'))
    gs.append(("MILP L=%s"%p['L'], nx.from_graph6_bytes(p['g6'].encode())))
for t in (3,4,5,6):
    gs.append(("index-3 family t=%d"%t, build(seq3(t))))
def fam5(L):
    base=["K2","1","1"]; s=[base[h%3] for h in range(L)]; m=(L-1)//2
    s[0]="K3"; s[m-1]="2K1"; s[m]="K2"; return s
for L in (9,15,21):
    gs.append(("index-5 family L=%d"%L, build(fam5(L))))
for name,G in gs:
    mo=mostar_def(G); deg=Counter(d for _,d in G.degree()); planar=nx.check_planarity(G)[0]; tri=sum(nx.triangles(G).values())//3
    print(f"{name:22s} n={G.number_of_nodes():3d} Mo={mo} degrees={dict(sorted(deg.items()))} planar={planar} triangles={tri}")
