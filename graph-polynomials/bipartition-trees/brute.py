import networkx as nx, subprocess, itertools, sys
def B_def(G,x,y,z):
    V=list(G.nodes()); tot=0
    for r in range(len(V)+1):
        for W in itertools.combinations(V,r):
            Ws=set(W); cut=[(u,v) for u,v in G.edges() if (u in Ws)!=(v in Ws)]
            s=0
            for m in range(len(cut)+1):
                for F in itertools.combinations(cut,m):
                    N=set(); 
                    for u,v in F: N.add(v if u in Ws else u)
                    s+=y**len(N)*z**len(F)
            tot+=x**r*s
    return tot
bad=0; tot=0
for n in range(1,9):
    out=subprocess.run(['nauty-gentreeg','-q',str(n)],capture_output=True,text=True).stdout.split()
    vals=subprocess.run(['/home/user/gp/src/bipart','2','3','5'],input="\n".join(out)+"\n",capture_output=True,text=True).stdout.split()
    for s,v in zip(out,vals):
        G=nx.from_sparse6_bytes(s.encode()); b=B_def(G,2,3,5); tot+=1
        if b!=int(v): bad+=1; print("MISMATCH",s,b,v)
print("trees",tot,"mismatches",bad)
