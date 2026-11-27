import networkx as nx, itertools, random, subprocess
random.seed(3)
def z(G):
    E=list(G.edges()); z0=z1=0
    for r in range(len(E)+1):
        for S in itertools.combinations(E,r):
            p=sum(1 for a,b in itertools.combinations(S,2) if set(a)&set(b))
            if p==0: z0+=1
            elif p==1: z1+=1
    return z0,z1
gs=[]
for t in range(40):
    n=random.randint(2,11); T=nx.random_labeled_tree(n,seed=random.randint(0,10**6)) if hasattr(nx,'random_labeled_tree') else nx.random_tree(n,seed=random.randint(0,10**6))
    gs.append(T)
inp="".join(nx.to_graph6_bytes(T,header=False).decode() for T in gs)
out=subprocess.run(["./z1"],input=inp,capture_output=True,text=True).stdout.split("\n")
bad=0
for T,o in zip(gs,out):
    a,b=map(int,o.split()); 
    if (a,b)!=z(T): bad+=1; print("MISMATCH",nx.to_graph6_bytes(T,header=False),(a,b),z(T))
print("brute mismatches",bad)
