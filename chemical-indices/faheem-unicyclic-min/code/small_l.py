# SO with l=1,2: add "edges inside V>=3 <= l-1" (V>=3 has at most l vertices; with l<=2 it cannot hold a cycle)
import numpy as np
from scipy.optimize import linprog
from dual import build
from lp import F, load
data=load()
D=30; f=F['SO']
for l in (1,2):
  T,Aub,names=build(D,True)
  Aub=list(Aub); Aub.append([1.0*(i>=3 and j>=3) for i,j in T]); bub=[0]*(len(Aub)-1)+[l-1]
  for n in (8,12,16,18,40):
    c=[f(i,j) for i,j in T]; A=[[1]*len(T),[1/i+1/j for i,j in T],[(i==1)+(j==1) for i,j in T]]
    r=linprog(c,A_ub=Aub,b_ub=bub,A_eq=A,b_eq=[n,n,l],bounds=[(0,None)]*len(T),method='highs')
    z=r.ineqlin.marginals; zz={('paths' if k==0 else ('V>=3 edges<=l-1' if k==len(z)-1 else names[k])):round(z[k],6) for k in range(len(z)) if abs(z[k])>1e-9}
    print(l,n,"LP %.6f"%r.fun,"data",data.get((n,l),{}).get('SO'),"y",np.round(r.eqlin.marginals,6),zz,{T[k]:round(r.x[k],3) for k in range(len(T)) if r.x[k]>1e-7})
