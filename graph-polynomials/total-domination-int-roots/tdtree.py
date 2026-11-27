# Total domination polynomial of a tree by DP (independent of the subset-enumeration C code).
import itertools, sys
def padd(a,b):
    n=max(len(a),len(b)); return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(n)]
def psub(a,b): return padd(a,[-t for t in b])
def pmul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b): r[i+j]+=u*v
    return r
def prod(ps):
    r=[1]
    for p in ps: r=pmul(r,p)
    return r
def dp(adj,v,par):
    ch=[dp(adj,c,v) for c in adj[v] if c!=par]
    # each child result: (in_nodom, in_dom, out_nodom, out_dom)
    A=[padd(c[0],c[1]) for c in ch]; B=[padd(c[2],c[3]) for c in ch]
    in_nodom=pmul([0,1],prod(B)); in_dom=pmul([0,1],psub(prod([padd(a,b) for a,b in zip(A,B)]),prod(B)))
    Ad=[c[1] for c in ch]; Bd=[c[3] for c in ch]
    out_nodom=prod(Bd); out_dom=psub(prod([padd(a,b) for a,b in zip(Ad,Bd)]),prod(Bd))
    return (in_nodom,in_dom,out_nodom,out_dom)
def tree_Dt(adj,root=0):
    r=dp(adj,root,-1); p=padd(r[1],r[3])
    while len(p)>1 and p[-1]==0: p.pop()
    return p
def spider(legs):
    adj={0:[]}; c=1
    for L in legs:
        prev=0
        for i in range(L):
            adj.setdefault(prev,[]).append(c); adj.setdefault(c,[]).append(prev); prev=c; c+=1
    return adj
def int_roots(p, lo_bound=-10**6):
    lo=next(i for i,c in enumerate(p) if c); q=p[lo:]
    if len(q)<2: return []
    c0=abs(q[0]); bound=1+max(abs(t) for t in q[:-1])//abs(q[-1])
    res=[]
    for r in range(1,min(bound,c0)+1):
        if c0%r: continue
        v=0
        for c in reversed(q): v=v*(-r)+c
        if v==0: res.append(-r)
    return res
if __name__=='__main__':
    import networkx as nx
    # cross-check vs brute force on random trees
    import random
    for t in range(60):
        T=nx.random_labeled_tree(random.Random(t).randint(2,11),seed=t); n=T.number_of_nodes()
        adj={v:list(T[v]) for v in T}
        d=[0]*(n+1)
        for k in range(n+1):
            for S in itertools.combinations(range(n),k):
                s=set(S)
                if all(any(u in s for u in T[v]) for v in range(n)): d[k]+=1
        while len(d)>1 and d[-1]==0: d.pop()
        assert tree_Dt(adj)==d, (t,tree_Dt(adj),d)
    print('tree DP == brute force on 60 random trees')
    found={}
    for k in range(1,8):
        for legs in itertools.combinations_with_replacement(range(1,9),k):
            p=tree_Dt(spider(legs)); rs=[r for r in int_roots(p) if r<-3]
            if rs: found[legs]=rs
    print('spiders (<=7 legs, lengths<=8) with integer total-domination root < -3:',len(found))
    for legs,rs in list(found.items())[:40]: print('  ',legs,rs)
    print('distinct bad roots:',sorted(set(r for rs in found.values() for r in rs)))
