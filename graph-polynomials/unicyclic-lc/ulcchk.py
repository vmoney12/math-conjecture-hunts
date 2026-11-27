import networkx as nx, subprocess, random, itertools
random.seed(5)
gs=[]
while len(gs)<60:
    n=random.randint(4,12); T=nx.random_labeled_tree(n,seed=random.randint(0,10**6))
    non=[(a,b) for a in range(n) for b in range(a+1,n) if not T.has_edge(a,b)]
    a,b=random.choice(non); G=T.copy(); G.add_edge(a,b); gs.append(G)
def ip(G):
    n=G.number_of_nodes(); c=[0]*(n+1)
    for S in range(1<<n):
        if all(not((S>>u)&1 and (S>>v)&1) for u,v in G.edges()): c[bin(S).count('1')]+=1
    while c and c[-1]==0: c.pop()
    return c
bad=0
for G in gs:
    g6=nx.to_graph6_bytes(G,header=False).decode()
    # hack: run ulc in a debug mode by printing polynomial: reuse NONLC print by forcing? instead compare via a tiny wrapper
    out=subprocess.run(["./ulcdbg"],input=g6,capture_output=True,text=True).stdout.split("\n")[0].split()
    if list(map(int,out))!=ip(G): bad+=1; print("MISMATCH",g6.strip(),out,ip(G))
print("mismatches",bad)
