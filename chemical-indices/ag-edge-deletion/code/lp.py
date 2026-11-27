# Is there a nonneg combination of edge types with sum(GA-ABC)=0 exactly? radicand-wise LP.
import sys, numpy as np
from fractions import Fraction as Fr
from math import isqrt
from scipy.optimize import linprog
from functools import lru_cache
@lru_cache(None)
def sqf(N):
    # N positive int -> (s, r) with N = s^2 r, r squarefree
    s=1; r=1; x=N; p=2
    while p*p<=x:
        while x%(p*p)==0: x//=p*p; s*=p
        if x%p==0: x//=p; r*=p
        p+=1
    return s, r*x
def term(num, den):
    # sqrt(num/den) = c*sqrt(r); num,den ints
    if num==0: return Fr(0),1
    s,r=sqf(num*den); return Fr(s,den), r
def GA(x,y):
    s,r=sqf(x*y); return Fr(2*s,x+y), r
def ABC(x,y): return term(x+y-2, x*y)
def ABS(x,y): return term(x+y-2, x+y)
def AG(x,y):  # (x+y)/(2 sqrt(xy))
    s,r=sqf(x*y); return Fr(x+y,2*s*r), r
def run(D, A, B, mindeg=1, maxdeg1=None, label=''):
    types=[(x,y) for x in range(mindeg,D+1) for y in range(x,D+1) if not (x==1 and y==1)]
    vecs={}
    for t in types:
        v={}
        c,r=A(*t); v[r]=v.get(r,0)+c
        c,r=B(*t); v[r]=v.get(r,0)-c
        v={k:w for k,w in v.items() if w!=0}
        vecs[t]=v
    # prune: types whose radicands never shared with an opposite sign
    changed=True; alive=set(types)
    while changed:
        changed=False
        pos={}; neg={}
        for t in alive:
            for r,w in vecs[t].items():
                (pos if w>0 else neg).setdefault(r,set()).add(t)
        for t in list(alive):
            for r,w in vecs[t].items():
                other = neg if w>0 else pos
                if not other.get(r): alive.discard(t); changed=True; break
    alive=sorted(alive)
    print(label,'D',D,'types',len(types),'alive after pruning',len(alive))
    if not alive: return None
    rads=sorted({r for t in alive for r in vecs[t]})
    ri={r:i for i,r in enumerate(rads)}
    Aeq=np.zeros((len(rads)+1,len(alive)))
    for j,t in enumerate(alive):
        for r,w in vecs[t].items(): Aeq[ri[r],j]=float(w)
    Aeq[-1,:]=1; beq=np.zeros(len(rads)+1); beq[-1]=1
    res=linprog(np.zeros(len(alive)),A_eq=Aeq,b_eq=beq,bounds=(0,None),method='highs')
    print(' LP status',res.status,res.message)
    if res.status==0:
        sol={alive[j]:res.x[j] for j in range(len(alive)) if res.x[j]>1e-12}
        print(' support',sol)
        return sol, vecs, alive
    return None
if __name__=='__main__':
    D=int(sys.argv[1]); which=sys.argv[2]
    if which=='gaabc': run(D,GA,ABC,label='GA-ABC')
    if which=='abcabs': run(D,ABC,ABS,label='ABC-ABS')
