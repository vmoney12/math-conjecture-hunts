import sys, itertools, networkx as nx, numpy as np
sys.path.insert(0, "..")
from verify import phi_dp
TARGET=[None,None]
from math import floor, ceil
def rho(G): return max(np.linalg.eigvalsh(nx.to_numpy_array(G)))
def build(cyc_len, orig_pos, paths, singles):
    G=nx.cycle_graph(cyc_len); nxt=cyc_len
    for pos,p in zip(orig_pos,paths):
        for _ in range(p): G.add_edge(pos,nxt); G.add_edge(nxt,nxt+1); nxt+=2
    for pos in singles: G.add_edge(pos,nxt); nxt+=1
    return G
def fam_min(cyc_len, orig_pos, counts, pend_counts=None):
    """min rho over all ways to put the multiset `counts` of P3-paths on orig_pos;
    if pend_counts is a set of allowed count values, add one pendant vertex at a
    vertex whose count is in that set (any such vertex)."""
    best=None
    for perm in set(itertools.permutations(counts)):
        opts=[()] if pend_counts is None else [(orig_pos[i],) for i,c in enumerate(perm) if c in pend_counts]
        for s in opts:
            if min(perm)<0: continue
            G=build(cyc_len,orig_pos,perm,s)
            if G.number_of_nodes()!=TARGET[0] or phi_dp(G)!=TARGET[1]: continue
            r=rho(G)
            if best is None or r<best[0]: best=(r,G)
    return best
def predicted(n,phi):
    k=n-phi
    if phi==n-1:  # Thm 2(i): C3, (n-3)/2 P3-paths over the triangle (any split)
        tot=(n-3)//2; res=None
        for a in range(tot+1):
            for b in range(tot-a+1):
                c=tot-a-b
                for pend in ([None] if phi%2==0 else [{a,b,c}]):
                    f=fam_min(3,[0,1,2],[a,b,c],pend)
                    if f is not None and (res is None or f[0]<res[0]): res=f
        return "Thm2(i) any split",res
    if phi==n-2:  # Thm 2(ii): C6, two vertices at distance 3
        lo,hi=(n-6)//4, -(-(n-6)//4)
        if phi%2==0: return "Thm2(ii)",fam_min(6,[0,3],[lo,hi])
        lo,hi=(n-7)//4, -(-(n-7)//4)
        return "Thm2(ii)",fam_min(6,[0,3],[lo,hi],{lo})
    if phi<=n-3 and k>=3:
        r=((n-3*k)//2)%k
        pos=[3*i for i in range(k)]
        if phi%2==0:
            a=(n-2*r-k)//(2*k)
            assert (n-2*r-k)%(2*k)==0
            return f"Thm3 G1* k={k} r={r}",fam_min(3*k,pos,[a-1]*(k-r)+[a]*r)
        else:
            a=(n-2*r-k-1)//(2*k)
            assert (n-2*r-k-1)%(2*k)==0
            return f"Thm3 G2* k={k} r={r}",fam_min(3*k,pos,[a-1]*(k-r)+[a]*r,{a-1})
    return None,None
SQ5=5**0.5
for fn in sys.argv[1:]:
    import re; n=int(re.search(r'n(\d+)', fn.split('/')[-1]).group(1))
    capped = 'maxdeg4' in fn
    for line in open(fn):
        f=line.split(); phi=int(f[0][4:]); k=int(f[1][2:]); r=float(f[2][4:]); cnt=int(f[3][6:])
        if phi < (2*n)//3: continue
        TARGET[0]=n; TARGET[1]=phi
        name,res=predicted(n,phi)
        if res is None:
            if name: print(f'n={n} phi={phi} {name}: formula gives no valid graph of this order and phi (malformed here); search min {r:.10f}')
            continue
        pr=res[0]
        exact_ok = (not capped) or r < SQ5
        tag = "MATCH" if abs(pr-r)<1e-9 else ("THEOREM GRAPH BEATEN" if r<pr-1e-9 else "pred < search?!")
        print(f"n={n} phi={phi} {name}: predicted min {pr:.10f}, search min {r:.10f} (ties {cnt}) {'' if exact_ok else '[degree-capped search]'} -> {tag}")
