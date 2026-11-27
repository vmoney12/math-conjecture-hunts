# Exact independence polynomial of GP(n,k) by transfer matrix: I = Tr(T^n).
# State at column i: (u_i, v_{i-k+1}, ..., v_i).  Edges: u_i u_{i+1}, u_i v_i, v_i v_{i+k}.
import sys, sympy as sp
x=sp.symbols('x')
def padd(a,b):
    if len(a)<len(b): a,b=b,a
    r=list(a)
    for i,c in enumerate(b): r[i]+=c
    return r
def pmul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,c in enumerate(a):
        if c:
            for j,d in enumerate(b): r[i+j]+=c*d
    return r
def build(k):
    states=[]
    for u in (0,1):
        for vb in range(1<<k):  # bit j = v_{i-k+1+j}; bit k-1 = v_i
            if u and (vb>>(k-1))&1: continue
            states.append((u,vb))
    idx={s:i for i,s in enumerate(states)}
    T={}
    for (u,vb) in states:
        for u2 in (0,1):
            for v2 in (0,1):
                if u2 and v2: continue
                if u and u2: continue
                if v2 and (vb&1): continue   # v_{i+1} vs v_{i+1-k}
                nvb=(vb>>1)|(v2<<(k-1))
                T[(idx[(u,vb)],idx[(u2,nvb)])]=u2+v2
    return len(states),T
def indpoly(n,k):
    S,T=build(k)
    # M = T^n with polynomial entries; compute trace via iterating each start state
    tot=[0]
    rows={}
    for (a,b),w in T.items(): rows.setdefault(a,[]).append((b,w))
    for s0 in range(S):
        vec={s0:[1]}
        for _ in range(n):
            nv={}
            for a,p in vec.items():
                for b,w in rows.get(a,[]):
                    q=[0]*w+p
                    nv[b]=padd(nv.get(b,[0]),q)
            vec=nv
        tot=padd(tot,vec.get(s0,[0]))
    while len(tot)>1 and tot[-1]==0: tot.pop()
    return tot
if __name__=='__main__':
    sys.path.insert(0,'.')
    from gpind import indpoly as brute, gp_adj
    for n in range(5,13):
        for k in range(1,(n-1)//2+1):
            a=indpoly(n,k); b=brute(gp_adj(n,k))
            assert a==b,(n,k,a,b)
    print('transfer matrix matches brute force for 5<=n<=12, all k')
