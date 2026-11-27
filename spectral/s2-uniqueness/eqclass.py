# Which connected graphs on n vertices attain Laplacian mu1+mu2 = e+3 (Li-Guo equality)? Compare with K1 v (K_{1,t} u sK1).
import sys, subprocess, numpy as np, networkx as nx
def Gst(s,t):
    n=s+t+2; G=nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from((0,v) for v in range(1,n)); G.add_edges_from((1,v) for v in range(2,t+2)); return G
for n in range(4,10):
    out=subprocess.run(['nauty-geng','-cq',str(n)],capture_output=True,text=True).stdout.split()
    hits=[]
    B=4096
    for i in range(0,len(out),B):
        chunk=out[i:i+B]; Ls=[]; es=[]
        for g in chunk:
            G=nx.from_graph6_bytes(g.encode()); A=nx.to_numpy_array(G,nodelist=range(n)); Ls.append(np.diag(A.sum(1))-A); es.append(G.number_of_edges())
        ev=np.linalg.eigvalsh(np.array(Ls))
        top=ev[:,-1]+ev[:,-2]
        for g,t,e in zip(chunk,top,es):
            if abs(t-(e+3))<1e-7: hits.append((g,e))
            assert t<=e+3+1e-7, (g,t,e)
    cs=sorted(e-n+1 for g,e in hits)
    match=all(any(nx.is_isomorphic(nx.from_graph6_bytes(g.encode()),Gst(n-2-(e-n+1),e-n+1)) for _ in [0]) for g,e in hits)
    print(f"n={n}: connected graphs {len(out)}, equality graphs {len(hits)}, their cyclomatic numbers {cs}, all are K1v(K_(1,c) u (n-2-c)K1): {match}")
