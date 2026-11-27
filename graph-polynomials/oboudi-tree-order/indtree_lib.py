# Oboudi (arXiv 1303.3222) Conj 1: trees of order n are totally (pre)ordered by
# G >= H  iff  I(H,x) >= I(G,x) for all x in [xi(G),0], xi = largest real root of I.
# Counterexample <=> D = I(T2)-I(T1) takes both signs on [max(xi1,xi2), 0].
import sys, subprocess, numpy as np
def parse_g6(s):
    s=s.strip(); n=ord(s[0])-63; bits=[]
    for ch in s[1:]:
        v=ord(ch)-63; bits+= [(v>>(5-i))&1 for i in range(6)]
    adj=[[] for _ in range(n)]; k=0
    for j in range(1,n):
        for i in range(j):
            if bits[k]: adj[i].append(j); adj[j].append(i)
            k+=1
    return n,adj
def pmul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): r[i+j]+=x*y
    return r
def padd(a,b):
    if len(a)<len(b): a,b=b,a
    r=list(a)
    for i,y in enumerate(b): r[i]+=y
    return r
def indpoly(n,adj):
    # DP: (out, in) where in includes x factor
    order=[0]; par=[-1]*n; seen=[False]*n; seen[0]=True
    for v in order:
        for w in adj[v]:
            if not seen[w]: seen[w]=True; par[w]=v; order.append(w)
    out=[[1] for _ in range(n)]; inn=[[0,1] for _ in range(n)]
    for v in reversed(order):
        p=par[v]
        if p>=0:
            out[p]=pmul(out[p],padd(out[v],inn[v])); inn[p]=pmul(inn[p],out[v])
    return padd(out[0],inn[0])
