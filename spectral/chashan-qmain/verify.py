"""Cha-Shan (arXiv 2607.17805) open problem (1): realisability of (a,b,t) = (t^2+t+q+2, t+2q, t).
Part A: (6,5,1) is not realisable (only semiregular graphs satisfy the signed degree-sum equation).
Part B: for every t>=1, q>=1 with q != t^2+1 an explicit connected graph realises the triple.
Exact integer arithmetic throughout; numpy eigenvalues only as an extra cross-check."""
import itertools, math, sys
import numpy as np, networkx as nx, sympy as sp

def sval(a,b,t,sig,d):           # required neighbour-degree sum s(v) for a vertex of degree d
    return -d*d + a*d + ((t-b)//2 if sig==1 else -(t+b)//2)

# ---------- Part A ----------
def partA():
    a,b,t=6,5,1
    D={sig:[d for d in range(1,50) if sval(a,b,t,sig,d)>=d] for sig in (1,-1)}
    assert D[1]==[1,2,3,4] and D[-1]==[1,2,3,4]
    def ms(total,k,allowed):
        return [c for c in itertools.combinations_with_replacement(sorted(allowed),k) if sum(c)==total]
    types={(sig,d,m) for sig in (1,-1) for d in D[sig] for m in ms(sval(a,b,t,sig,d),d,D[-sig])}
    # fixpoint pruning: a type survives only if, for each neighbour degree e in its multiset,
    # some surviving type in the other class has degree e and lists d among its neighbour degrees
    changed=True
    while changed:
        changed=False
        for ty in list(types):
            sig,d,m=ty
            for e in set(m):
                if not any(s2==-sig and d2==e and d in m2 for (s2,d2,m2) in types):
                    types.discard(ty); changed=True; break
    print("Part A: surviving vertex types for (6,5,1):",sorted(types))
    assert types=={(1,2,(3,3)),(-1,3,(2,2,2))}
    print("  => every vertex of V+ has degree 2 and every vertex of V- has degree 3: semiregular, so excluded by Thm 3.2(i). CONFIRMED")

# ---------- Part B ----------
def construct(t,q):
    """V+ = X u Y, V- = W u Z.
       X: deg q, all nbrs in W.      W: deg t^2+t+1, t^2+t nbrs in X, 1 in Y.
       Y: deg t^2+1, t^2 in Z, 1 in W.  Z: deg q+t, all nbrs in Y.
       X-W: copies of K_{t^2+t, q};  Y-Z: copies of K_{q+t, t^2};  W-Y: perfect matching in a common linear order."""
    L=q*(q+t)//math.gcd(q,q+t); c1=L//q; c2=L//(q+t)
    G=nx.Graph(); Vp=set()
    W=[]; Y=[]
    for i in range(c1):                       # copy i of K_{t^2+t, q}: X part (t^2+t vertices), W part (q vertices)
        Xs=[('x',i,j) for j in range(t*t+t)]; Ws=[('w',i,j) for j in range(q)]
        G.add_edges_from((u,v) for u in Xs for v in Ws); Vp.update(Xs); W+=Ws
    for i in range(c2):                       # copy i of K_{q+t, t^2}: Y part (q+t vertices), Z part (t^2 vertices)
        Ys=[('y',i,j) for j in range(q+t)]; Zs=[('z',i,j) for j in range(t*t)]
        G.add_edges_from((u,v) for u in Ys for v in Zs); Vp.update(Ys); Y+=Ys
    assert len(W)==len(Y)==L
    G.add_edges_from(zip(W,Y))
    return G,Vp

def check(G,Vp,a,b,t):
    nodes=sorted(G,key=str); idx={v:i for i,v in enumerate(nodes)}; n=len(nodes)
    A=np.zeros((n,n),dtype=object)
    for u,v in G.edges(): A[idx[u],idx[v]]=A[idx[v],idx[u]]=1
    d=A.sum(axis=1); Q=A+np.diag(d)
    one=np.array([1]*n,dtype=object); sig=np.array([1 if v in Vp else -1 for v in nodes],dtype=object)
    Q1=Q.dot(one); Q2=Q.dot(Q1); Q3=Q.dot(Q2)
    ok_eq=all(x==y for x,y in zip(Q2-a*Q1+b*one,t*sig))
    ok_bip=all((u in Vp)!=(v in Vp) for u,v in G.edges())
    degp={d[idx[v]] for v in nodes if v in Vp}; degm={d[idx[v]] for v in nodes if v not in Vp}
    semireg=(len(degp)==1 and len(degm)==1)
    rank=sp.Matrix([[one[i],Q1[i],Q2[i],Q3[i]] for i in range(n)]).rank()
    unequal=len(Vp)!=n-len(Vp)
    ok=ok_eq and ok_bip and nx.is_connected(G) and not semireg and rank==3 and unequal and a*a>4*b
    # numeric cross-check of the Q-main eigenvalues
    ev,U=np.linalg.eigh(Q.astype(float)); proj=(U.T@np.ones(n))**2; groups={}
    for e,p in zip(ev,proj): groups[round(e,6)]=groups.get(round(e,6),0)+p
    mains=sorted(k for k,p in groups.items() if p>1e-9)
    r=sorted(np.roots([1,-a,b]).real)
    ok_num=len(mains)==3 and abs(mains[0])<1e-6 and abs(mains[1]-r[0])<1e-6 and abs(mains[2]-r[1])<1e-6
    return ok and ok_num, dict(n=n,e=G.number_of_edges(),Vplus=len(Vp),Vminus=n-len(Vp),degs_plus=sorted(degp),degs_minus=sorted(degm),cyclomatic=G.number_of_edges()-n+1)

def partB(T=6,Qmax=8):
    bad=0
    for t in range(1,T+1):
        for q in range(1,Qmax+1):
            if q==t*t+1: continue
            a=t*t+t+q+2; b=t+2*q
            G,Vp=construct(t,q); ok,info=check(G,Vp,a,b,t)
            print(f"  t={t} q={q} (a,b,t)=({a},{b},{t}) {'OK' if ok else 'FAIL'} {info}",flush=True)
            bad+= not ok
    assert bad==0; print("Part B: ALL CONFIRMED")

if __name__=="__main__":
    partA(); partB(*(int(x) for x in sys.argv[1:3]))
