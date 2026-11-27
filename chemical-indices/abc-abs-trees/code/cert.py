# Exact (rational) dual certificate for: every nonneg solution of the ABC=ABS radicand system with
# max degree <= D satisfies n - m >= c * (number of non-(2,2) edges).
import sys, numpy as np
from fractions import Fraction as Fr
from scipy.optimize import linprog
from tstar import setup
from lp import ABC, ABS
D=int(sys.argv[1])
alive,vecs,_,_,zero=setup(D,ABC,ABS)
# use ALL types with max degree <= D (pruned types can only be zero in any solution, but include them for safety)
types=[(x,y) for x in range(1,D+1) for y in range(x,D+1) if not (x==1 and y==1)]
from lp import ABC as A_, ABS as B_
V={}
for t in types:
    v={}; c,r=A_(*t); v[r]=v.get(r,0)+c; c,r=B_(*t); v[r]=v.get(r,0)-c
    V[t]={k:w for k,w in v.items() if w!=0}
degs=list(range(1,D+1)); rads=sorted({r for t in types for r in V[t]})
nT=len(types); nD=len(degs); N=nT+nD
rows=[]
for r in rads: rows.append(('rad',r))
for d in degs: rows.append(('deg',d))
rows.append(('norm',None))
def coef(row,j):
    kind,k=row
    if j<nT:
        t=types[j]
        if kind=='rad': return V[t].get(k,Fr(0))
        if kind=='deg': return Fr((t[0]==k)+(t[1]==k))
        return Fr(1) if t!=(2,2) else Fr(0)
    d=degs[j-nT]
    if kind=='deg' and k==d: return Fr(-d)
    return Fr(0)
A=np.array([[float(coef(rw,j)) for j in range(N)] for rw in rows])
b=np.zeros(len(rows)); b[-1]=1
c=np.array([-1.0]*nT+[1.0]*nD)
res=linprog(c,A_eq=A,b_eq=b,bounds=(0,None),method='highs')
print('LP value',res.fun)
y=res.eqlin.marginals
# exact repair
yq=[Fr(v).limit_denominator(10**9) for v in y]
ri={rw:i for i,rw in enumerate(rows)}
for d in degs:
    i=ri[('deg',d)]
    if yq[i] < Fr(-1,d): yq[i]=Fr(-1,d)
i2=ri[('deg',2)]
if 2*yq[i2] > -1: yq[i2]=Fr(-1,2)
best=None
for j,t in enumerate(types):
    s=sum((coef(rw,j)*yq[i] for i,rw in enumerate(rows[:-1])),Fr(0))
    if t==(2,2):
        assert s <= -1, ('22 fails',s)
        continue
    cap=-1-s   # need y_norm <= cap
    best=cap if best is None or cap<best else best
yq[-1]=best
# full exact verification of dual feasibility  A^T y <= c
for j in range(N):
    s=sum((coef(rw,j)*yq[i] for i,rw in enumerate(rows)),Fr(0))
    cj=Fr(-1) if j<nT else Fr(1)
    assert s<=cj, (j,s,cj)
print('certified: n - m >=',best,'=',float(best),'* (non-(2,2) edges); so a tree has at most',float(1/best) if best>0 else None,'non-(2,2) edges')
open(f'/home/user/data/abs/cert_D{D}.txt','w').write(f'D={D} bound={best}\n'+'\n'.join(f'{rw} {yq[i]}' for i,rw in enumerate(rows)))
