import re, sys, networkx as nx
from collections import Counter
E=[(int(a),int(b)) for a,b in re.findall(r'(\d+)-(\d+)',open(sys.argv[1]).read())]
G=nx.Graph(E); n=G.number_of_nodes()
print("n",n,"m",G.number_of_edges(),"degrees",set(dict(G.degree()).values()),"connected",nx.is_connected(G),"girth",nx.girth(G))
# independent count: all simple cycles of length <= 8 via DFS from smallest vertex
L=int(sys.argv[2]) if len(sys.argv)>2 else 8
cnt=Counter(); per=[Counter() for _ in range(n)]
adj={v:sorted(G[v]) for v in G}
def dfs(s,v,path,ons):
    for w in adj[v]:
        if w==s and len(path)>=3:
            if path[1]<path[-1]:
                cnt[len(path)]+=1
                for u in path: per[u][len(path)]+=1
        elif w>s and w not in ons and len(path)<L:
            ons.add(w); path.append(w); dfs(s,w,path,ons); path.pop(); ons.discard(w)
for s in G: dfs(s,s,[s],{s})
print("cycle counts by length",dict(sorted(cnt.items())))
print("per-vertex 7-cycle counts",Counter(p[7] for p in per))
# networkx cross-check
c7=[c for c in nx.simple_cycles(G,length_bound=7) if len(c)==7]
pv=Counter(v for c in c7 for v in c)
print("networkx 7-cycles",len(c7),"per-vertex",Counter(pv[v] for v in G))
