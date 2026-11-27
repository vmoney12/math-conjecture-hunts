# generate all cacti (connected, every block an edge or a cycle) up to N vertices, canonical via nauty-labelg
import subprocess, sys, networkx as nx
N=int(sys.argv[1])
def canon(lst):
    if not lst: return []
    inp='\n'.join(nx.to_graph6_bytes(G,header=False).decode().strip() for G in lst)+'\n'
    out=subprocess.run(['nauty-labelg','-q'],input=inp,capture_output=True,text=True).stdout.split()
    return out
level={1:{'@'}}
allg={1:['@']}
for n in range(2,N+1):
    cand=[]
    for m in range(1,n):  # build from graphs with m vertices by adding a pendant edge (m+1) or pendant cycle C_L sharing one vertex (adds L-1 vertices)
        add=n-m
        for g6 in allg.get(m,[]):
            G=nx.from_graph6_bytes(g6.encode())
            for v in G.nodes():
                if add==1:
                    H=G.copy(); H.add_edge(v,m); cand.append(H)
                if add>=2:
                    H=G.copy(); prev=v
                    for i in range(add): H.add_edge(prev,m+i); prev=m+i
                    H.add_edge(prev,v); cand.append(H)
    s=sorted(set(canon(cand)))
    allg[n]=s
    print(n,len(s),file=sys.stderr)
    with open(f'cac{n}.g6','w') as f: f.write('\n'.join(s)+'\n')
