# Chen–Ma (arXiv 2610.27553, Sec. 5): for connected G with min degree k>=3, A(G) >= A(H_{n,k}), H_{n,k} = K_k v (K_1 u K_m), m=n-k-1,
# with equality only for H. A(G) = average order of the (nonempty) connected vertex subsets.
# Family tested: a clique C on c vertices plus t extra vertices W, each joined to a subset of C (sizes given by Venn regions),
# with any edges inside W. Exact counts by inclusion-exclusion over the components of G[U], U subset of W.
import itertools, sys
from fractions import Fraction
def A_of(c, nbr, Wedges, t):
    # nbr[w] = frozenset of C-indices; Wedges = set of pairs among range(t)
    cnt=0; tot=0
    adj={w:set() for w in range(t)}
    for a,b in Wedges: adj[a].add(b); adj[b].add(a)
    for r in range(t+1):
        for U in itertools.combinations(range(t),r):
            Us=set(U); comps=[]; seen=set()
            for u in U:
                if u in seen: continue
                stack=[u]; comp=set([u]); seen.add(u)
                while stack:
                    z=stack.pop()
                    for y in adj[z]:
                        if y in Us and y not in seen: seen.add(y); comp.add(y); stack.append(y)
                comps.append(comp)
            M=[frozenset().union(*[nbr[w] for w in comp]) for comp in comps]
            # X nonempty subset of C hitting every M_j
            cX=0; sX=0
            for jr in range(len(M)+1):
                for J in itertools.combinations(range(len(M)),jr):
                    un=len(frozenset().union(*[M[j] for j in J])) if J else 0
                    free=c-un; sign=-1 if jr%2 else 1
                    cX+=sign*(2**free); sX+=sign*(free*2**(free-1) if free>0 else 0)
            if not M: cX-=1   # remove X empty when U empty
            # (X empty is never counted when M nonempty: the empty X hits nothing; inclusion-exclusion counts it only if all M empty,
            #  which cannot happen since each w has a neighbour in C or W... handled below)
            if M and all(len(m)==0 for m in M): cX=0; sX=0
            cnt+=cX; tot+=sX+r*cX
            if U and len(comps)==1: cnt+=1; tot+=r   # X empty, U connected
    return Fraction(tot,cnt)
def AH(n,k):
    c=n-1; return A_of(c,[frozenset(range(k))],set(),1)
best={}
fails=[]
for n in range(int(sys.argv[1]),int(sys.argv[2])+1):
  for k in range(3,min(8,n-2)):
    target=AH(n,k)
    for t in (1,2,3):
        c=n-t
        if c<k: continue
        pairs=list(itertools.combinations(range(t),2))
        for es in range(2**len(pairs)):
            Wedges={pairs[i] for i in range(len(pairs)) if es>>i&1}
            regions=[R for r in range(1,t+1) for R in itertools.combinations(range(t),r)]
            # enumerate region sizes with total <= c, each w needing |N_C(w)| + deg_W(w) >= k
            degW=[sum(1 for e in Wedges if w in e) for w in range(t)]
            def rec(i, left, sizes):
                if i==len(regions):
                    yield list(sizes); return
                for s in range(0,left+1):
                    sizes.append(s); yield from rec(i+1,left-s,sizes); sizes.pop()
            for sizes in rec(0,c,[]):
                Nc=[sum(sizes[j] for j,R in enumerate(regions) if w in R) for w in range(t)]
                degs=[Nc[w]+degW[w] for w in range(t)]
                # degrees of C vertices: c-1 plus the number of W vertices whose region contains them
                Cdeg=[c-1+len(R) for j,R in enumerate(regions) if sizes[j]>0]
                if sum(sizes)<c: Cdeg.append(c-1)
                if min(degs+Cdeg)!=k: continue
                if any(Nc[w]==0 for w in range(t)) and not Wedges: continue
                # build neighbourhoods
                idx=0; nbr=[set() for _ in range(t)]
                for j,R in enumerate(regions):
                    for _ in range(sizes[j]):
                        for w in R: nbr[w].add(idx)
                        idx+=1
                nbr=[frozenset(s) for s in nbr]
                # connectivity: every W-component must touch C
                a=A_of(c,nbr,Wedges,t)
                if a<target: fails.append((n,k,t,sorted(Wedges),sizes,float(a),float(target)))
                elif a==target:
                    import networkx as nx
                    G=nx.complete_graph(c)
                    for w in range(t):
                        G.add_node(('w',w))
                        for i in nbr[w]: G.add_edge(('w',w),i)
                    for x,y in Wedges: G.add_edge(('w',x),('w',y))
                    H=nx.complete_graph(n-1); H.add_edges_from((n-1,i) for i in range(k))
                    if not nx.is_isomorphic(G,H): fails.append(('TIE_NONISO',n,k,t,sorted(Wedges),sizes))
  print('n',n,'done, fails so far',len(fails),flush=True)
print('strict',sum(1 for f in fails if f[0]!='TIE_NONISO'),'noniso ties',sum(1 for f in fails if f[0]=='TIE_NONISO'))
for f in fails[:20]: print(f)
