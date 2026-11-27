# Conj 1.6 (contraction lowers mean subtree order by >= 1/3) on clique-class graphs, plus 1.4(i) (some non-bridge
# edge deletion lowers it). Classes are cliques of true twins.
import subprocess, itertools, networkx as nx
def line(m,E): return f"{len(m)} {' '.join(map(str,m))} {len(E)} {' '.join(f'{x} {y}' for x,y in sorted(E))}"
def mus(graphs):
    inp="\n".join(line(m,E) for m,E in graphs)+"\n"
    out=subprocess.run(["./msub"],input=inp,capture_output=True,text=True,timeout=600).stdout.strip().split("\n")
    return [float(o.split('|')[1].split()[1]) for o in out]
def adjset(E,c): return {y if x==c else x for x,y in E if c in (x,y)}
def normalize(m,E,keep):
    idx={c:i for i,c in enumerate(keep)}
    return [m[c] for c in keep], {(min(idx[x],idx[y]),max(idx[x],idx[y])) for x,y in E if x in idx and y in idx}
def contractions(m,E):
    k=len(m); res=[]
    for c in range(k):
        if m[c]>=2:
            m2=list(m); m2[c]-=1; res.append((('in',c),(m2,set(E))))
    for (c,d) in sorted(E):
        # one vertex u of c and one vertex v of d merged into w
        m2=list(m)+[1]; E2=set(E); w=k
        Nu=adjset(E,c)|({c} if m[c]>1 else set()); Nv=adjset(E,d)|({d} if m[d]>1 else set())
        m2[c]-=1; m2[d]-=1
        for x in (Nu|Nv):
            if m2[x]>0: E2.add((min(x,w),max(x,w)))
        keep=[i for i in range(k+1) if m2[i]>0]
        res.append((('cross',c,d),normalize(m2,E2,keep)))
    return res
def deletions(m,E):
    # delete edge uv: inside class c (u,v in c) or across classes c,d; skip bridges
    k=len(m); res=[]
    def split(m2,E2,c):
        if m2[c]==1: return c
        u=len(m2); m2.append(1); m2[c]-=1
        for x in adjset(E2,c): E2.add((min(x,u),max(x,u)))
        E2.add((min(c,u),max(c,u))); return u
    for c in range(k):
        if m[c]>=2:
            m2=list(m); E2=set(E); u=split(m2,E2,c)
            if m2[c]==1: v=c
            else: v=split(m2,E2,c)
            E2.discard((min(u,v),max(u,v))); res.append((('in',c),(m2,E2)))
    for (c,d) in sorted(E):
        m2=list(m); E2=set(E); u=split(m2,E2,c); v=split(m2,E2,d); E2.discard((min(u,v),max(u,v)))
        res.append((('cross',c,d),(m2,E2)))
    out=[]
    for lab,(m2,E2) in res:
        H=nx.Graph(); H.add_nodes_from(range(len(m2))); H.add_edges_from(E2)
        # connected as a class graph means connected as a graph (classes are cliques)
        if nx.is_connected(H): out.append((lab,(m2,E2)))
    return out
