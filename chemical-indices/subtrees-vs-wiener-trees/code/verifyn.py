import networkx as nx, itertools, collections
def W(G): return sum(sum(d.values()) for _,d in nx.all_pairs_shortest_path_length(G))//2
def Nsub(G):  # brute force: count nonempty connected vertex subsets
    V=list(G); c=0
    for r in range(1,len(V)+1):
        for S in itertools.combinations(V,r):
            if nx.is_connected(G.subgraph(S)): c+=1
    return c
import sys; n=int(sys.argv[1])
cls=collections.defaultdict(list)
for T in nx.nonisomorphic_trees(n):
    key=tuple(sorted(d for _,d in T.degree()))
    cls[key].append((W(T),Nsub(T),nx.to_graph6_bytes(T,header=False).strip().decode()))
pairs=[]
for key,L in cls.items():
    for a in L:
        for b in L:
            if a[0]<b[0] and a[1]<b[1]: pairs.append((key,a,b))
print(len(pairs),"pairs (brute force)")
for p in pairs: print(p)
