import sys, numpy as np
from scipy.optimize import linprog
from tstar import setup
from lp import ABC, ABS
D=int(sys.argv[1])
alive,vecs,_,_,zero=setup(D,ABC,ABS)
T=list(alive)+zero; degs=sorted({d for t in T for d in t})
rads=sorted({r for t in alive for r in vecs[t]})
nT=len(T); nD=len(degs); N=nT+nD
A=[];b=[]
for r in rads:
    a=np.zeros(N)
    for j,t in enumerate(T): a[j]=float(vecs[t].get(r,0))
    A.append(a); b.append(0)
for i,d in enumerate(degs):
    a=np.zeros(N)
    for j,(x,y) in enumerate(T):
        if x==d: a[j]+=1
        if y==d: a[j]+=1
    a[nT+i]=-d; A.append(a); b.append(0)
a=np.zeros(N)
for j,t in enumerate(T):
    if t!=(2,2): a[j]=1
A.append(a); b.append(1)   # normalise the non-(2,2) edges
obj=np.zeros(N); obj[nT:]=1; obj[:nT]-=1  # n - m
res=linprog(obj,A_eq=np.array(A),b_eq=b,bounds=(0,None),method='highs')
print('D',D,'min (n-m)/m_non22 =',res.fun, '=> tree has at most %.1f non-(2,2) edges'%(1/res.fun) if res.fun>0 else '')
x=res.x; print({T[j]:round(x[j],4) for j in range(nT) if x[j]>1e-7})
