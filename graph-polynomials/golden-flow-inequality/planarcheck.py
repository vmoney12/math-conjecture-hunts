import sys, networkx as nx
# sanity: planar bridgeless graphs must give equality; reads flowgold output, uses judge's sign logic
sys.argv=['x']; exec(open('judge.py').read().split("mphi=(0,-1)")[0])
mphi=(0,-1); bad=0; n=0
for line in open(sys.stdin.fileno()):
    p=line.split(); g6=p[0]; E=int(p[1]); f1=(int(p[2]),int(p[3])); f2=(int(p[4]),int(p[5]))
    G=nx.from_graph6_bytes(g6.encode())
    if nx.has_bridges(G): continue
    L=mul(pw(mphi,E),f1); R=mul(f2,f2); D=(L[0]-R[0],L[1]-R[1]); s=sign(D)
    pl=nx.check_planarity(G)[0]; n+=1
    if pl and s!=0: bad+=1; print("PLANAR_NOT_EQUAL",g6)
print("bridgeless",n,"planar-but-unequal",bad)
