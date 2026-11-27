# For x1 with bipartite bad graph on C: colour only x1's largest component; F = coloured words (+colour) and x1 (+'1').
# Pool over F (relaxation: free words ignored), then exact check of each candidate ending in 1 against all of C.
import sys, subprocess, itertools
Cf=sys.argv[1]; Xf=sys.argv[2]; tag=sys.argv[3]; start=int(sys.argv[4]) if len(sys.argv)>4 else 0
C=[l.strip() for l in open(Cf) if l.strip()]; N=len(C); n=len(C[0])
def sep(x,y,z): return any(len({a,b,c})==3 for a,b,c in zip(x,y,z))
def badgraph(x): return [(i,j) for i,j in itertools.combinations(range(N),2) if not sep(x,C[i],C[j])]
def bip_ok(edges, fixed):
    # edges: list of (i,j) meaning different colours; fixed: dict v->colour. Return colouring or None
    adj={}
    for i,j in edges: adj.setdefault(i,[]).append(j); adj.setdefault(j,[]).append(i)
    col=dict(fixed)
    # first propagate from fixed vertices, then the rest
    order=list(fixed.keys())+[v for v in adj if v not in fixed]
    for s in order:
        if s not in adj: continue
        if s not in col: col[s]=0
        st=[s]
        while st:
            u=st.pop()
            for w in adj[u]:
                if w not in col: col[w]=1-col[u]; st.append(w)
                elif col[w]==col[u]: return None
    return col
xs=[l.split()[1] for l in open(Xf) if l.startswith('X ')]
total=0; best=0
for xi in range(start,len(xs)):
    x=xs[xi]; E1=badgraph(x)
    col=bip_ok(E1,{})
    # largest component only
    adj={}
    for i,j in E1: adj.setdefault(i,[]).append(j); adj.setdefault(j,[]).append(i)
    seen=set(); comps=[]
    for v in adj:
        if v in seen: continue
        st=[v]; seen.add(v); comp=[v]
        while st:
            u=st.pop()
            for w in adj[u]:
                if w not in seen: seen.add(w); st.append(w); comp.append(w)
        comps.append(comp)
    comps.sort(key=len,reverse=True); big=comps[0]
    F=[C[i]+('2' if col[i] else '0') for i in big]+[x+'1']
    open(f'f2F_{tag}.txt','w').write("\n".join(F)+"\n")
    pool=subprocess.run(['../nbhdd',str(n+1),f'f2F_{tag}.txt','200000'],capture_output=True,text=True).stdout.split()
    cand=[w for w in pool if w[-1]=='1']
    good=[]
    for w in cand:
        y=w[:-1]
        if y in C: continue
        if not all(sep(x,y,z) for z in C): continue
        E2=badgraph(y)
        c2=bip_ok(E1+E2,{v:col[v] for v in big})
        if c2 is not None: good.append(y)
    total+=len(good)
    print(f"x {xi} comp {len(big)}/{len(adj)} pool {len(pool)} cand1 {len(cand)} good {len(good)}",flush=True)
    if good:
        open(f'goods_{tag}.txt','a').write(x+' '+' '.join(good)+'\n')
        # exact search over subsets of good (DFS), keeping everything consistent
        BG={y:badgraph(y) for y in good}
        bestX=[x]
        def dfs(X,Es,rest):
            global bestX
            if len(X)>len(bestX): bestX=list(X)
            if len(X)+len(rest)<=len(bestX): return
            for k,y in enumerate(rest):
                if all(sep(a,b,y) for a,b in itertools.combinations(X,2)) and all(all(sep(a,y,z) for z in C) for a in X[1:]):
                    c2=bip_ok(Es+BG[y],{v:col[v] for v in big})
                    if c2 is not None: dfs(X+[y],Es+BG[y],rest[k+1:])
        dfs([x],list(E1),good)
        X=bestX; Es=list(E1)+[e for y in X[1:] for e in BG[y]]
        if len(X)>best:
            best=len(X); c2=bip_ok(Es,{v:col[v] for v in big})
            code=[C[i]+('2' if c2.get(i,0) else '0') for i in range(N)]+[a+'1' for a in X]
            open(f'fill2_best_{tag}.txt','w').write("\n".join(code)+"\n")
            print("  greedy |X| =",len(X),"code size",len(code),flush=True)
print("total good",total,"best |X|",best)
