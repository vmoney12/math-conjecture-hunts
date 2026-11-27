# q = t^2+1: get a small integer type solution from restr.run, realise it as a simple bipartite graph, check a component exactly.
import sys, networkx as nx
from restr import run
from check_sparse import check_sparse
t=int(sys.argv[1]); E=tuple(int(x) for x in sys.argv[2].split(",")) if len(sys.argv)>2 else (-2,-1,0,1,2)
q=t*t+1; a=t*t+t+q+2; b=t+2*q
cnt=run(t,E,True,maxtypes_tl=300)
if not isinstance(cnt,dict): print("no integer solution"); sys.exit(1)
semi=lambda ty: (ty[0]==1 and ty[1]==t*t+1) or (ty[0]==-1 and ty[1]==t*t+t+1)
def build(cnt):
    verts=[]
    for ty,k in sorted(cnt.items()): verts+=[ty]*k
    G=nx.Graph(); G.add_nodes_from(range(len(verts)))
    Dp=sorted({ty[1] for ty in cnt if ty[0]==1}); Dm=sorted({ty[1] for ty in cnt if ty[0]==-1})
    for dp in Dp:
        for dm in Dm:
            L=[(v,verts[v][2].count(dm)) for v in range(len(verts)) if verts[v][0]==1 and verts[v][1]==dp and verts[v][2].count(dm)]
            R=[[verts[w][2].count(dp),w] for w in range(len(verts)) if verts[w][0]==-1 and verts[w][1]==dm and verts[w][2].count(dp)]
            if sum(k for _,k in L)!=sum(z[0] for z in R): return None
            for v,k in sorted(L,key=lambda z:-z[1]):
                R.sort(key=lambda z:-z[0])
                if k>len(R) or R[k-1][0]<=0: return None
                for j in range(k): R[j][0]-=1; G.add_edge(v,R[j][1])
    return G,verts
for mult in (1,2,3,4,6,8,12,16,24,32):
    out=build({ty:k*mult for ty,k in cnt.items()})
    if out: break
if not out: print("could not realise"); sys.exit(1)
G,verts=out; print("realised with multiplier",mult,": vertices",G.number_of_nodes(),"edges",G.number_of_edges(),"components",nx.number_connected_components(G),flush=True)
for comp in sorted(nx.connected_components(G),key=len):
    if any(not semi(verts[v]) for v in comp):
        H=G.subgraph(comp).copy(); Vp={v for v in comp if verts[v][0]==1}
        ok,info=check_sparse(H,Vp,a,b,t); print("component check:",ok,info,flush=True)
        if ok:
            order=sorted(H); H2=nx.relabel_nodes(H,{v:i for i,v in enumerate(order)})
            nx.write_graph6(H2,f"example_t{t}_q{q}.g6",header=False)
            open(f"example_t{t}_q{q}_Vplus.txt","w").write(" ".join(str(order.index(v)) for v in sorted(Vp))+"\n")
            print("saved example_t%d_q%d.g6"%(t,q)); break
