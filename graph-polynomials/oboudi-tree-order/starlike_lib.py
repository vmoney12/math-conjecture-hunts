# Oboudi (arXiv 1303.3222) Conj 3 on starlike trees T(n_1..n_k) (T - v = P_{n_1-1}+...+P_{n_k-1}):
# for same order and max degree k:  (n) >_lex (m)  iff  T(m) > T(n),
# where G >= H iff I(H,x) >= I(G,x) on [xi(G),0], and G > H iff G >= H and I(G) != I(H).
import sys
from itertools import combinations
from functools import lru_cache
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
@lru_cache(None)
def IP(L):  # independence polynomial of path with L vertices
    if L<=0: return (1,)
    if L==1: return (1,1)
    return tuple(padd(list(IP(L-1)),[0]+list(IP(L-2))))
def Istar(t):
    a=[1]; b=[0,1]
    for ni in t: a=pmul(a,list(IP(ni-1))); b=pmul(b,list(IP(ni-2)))
    return tuple(padd(a,b))
def parts(total,k,maxv):
    if k==0:
        if total==0: yield ()
        return
    for v in range(min(maxv,total-2*(k-1)),1,-1):
        for rest in parts(total-v,k-1,v): yield (v,)+rest
