# family: X = 4 vertices with internal edge set EX; k pairs {u_i,u_i'} (edge), both ends joined to subset T_i of X.
import itertools, numpy as np, sys
from functools import lru_cache
def comps_merge(parent,a,b):
    pass
def A_poly(EX, Ts):
    # brute force over S_X (16) and per-pair choices via DP over pairs with state = partition of S_X into components (tracked as frozenset of frozensets)
    k=len(Ts); total=[0]*(4+2*k+1)
    X=range(4)
    for mask in range(16):
        SX=[v for v in X if mask>>v&1]
        # forest check of G[S_X] and initial components
        parent={v:v for v in SX}
        def find(p,v):
            while p[v]!=v: v=p[v]
            return v
        ok=True
        for (a,b) in EX:
            if a in parent and b in parent:
                ra,rb=find(parent,a),find(parent,b)
                if ra==rb: ok=False;break
                parent[ra]=rb
        if not ok: continue
        part=frozenset(frozenset(v for v in SX if find(parent,v)==r) for r in set(find(parent,v) for v in SX))
        # DP over pairs: dict partition -> poly (list)
        dp={part:[1]}
        for T in Ts:
            TT=[v for v in T if mask>>v&1]
            nd={}
            def add(p,poly,sh,mult):
                cur=nd.setdefault(p,[0]*1)
                if len(cur)<len(poly)+sh: cur+= [0]*(len(poly)+sh-len(cur))
                for i,c in enumerate(poly): cur[i+sh]+=c*mult
            for p,poly in dp.items():
                add(p,poly,0,1)                       # choose none
                if not TT: add(p,poly,2,1)            # both ends: isolated K2
                # one end (2 ways): merge components of TT if distinct
                blocks=[b for b in p if b & set(TT)]
                if sum(len(b & set(TT)) for b in blocks)==len(TT) and all(len(b & set(TT))==1 for b in blocks):
                    merged=frozenset().union(*blocks) if blocks else frozenset()
                    newp=frozenset([b for b in p if b not in blocks]+([merged] if blocks else []))
                    add(newp,poly,1,2)
            dp=nd
        for p,poly in dp.items():
            for i,c in enumerate(poly): total[i+len(SX)]+=c
    while total[-1]==0: total.pop()
    return total
def minreal(a):
    r=np.roots(a[::-1]); re=[z.real for z in r if abs(z.imag)<1e-6*max(1,abs(z))]; return min(re) if re else 0
if __name__=='__main__':
    # check against G10: X={6,7,8,9} -> 0..3 with edge (0,3); pairs T: {0,1,3},{0,2,3},{1,2}
    print(A_poly([(0,3)],[(0,1,3),(0,2,3),(1,2)]))
