import numpy as np
from scipy.optimize import linprog
from math import sqrt
from lp import F
def build(D, forest):
    T=[(i,j) for i in range(1,D+1) for j in range(i,D+1) if not (i==1 and j==1)]
    rows_ub=[];names=[]
    if forest:
        rows_ub.append([((i,j) in ((1,2),(2,2))) - ((i==2)+(j==2))/2 for i,j in T]); names.append('paths')
        for k in range(3,D+1):
            rows_ub.append([(i>=k and j>=k) - ((i>=k)/i+(j>=k)/j) for i,j in T]); names.append('V>=%d'%k)
    return T,rows_ub,names
def dual(n,l,name,D=40,forest=True):
    f=F[name]; T,Aub,names=build(D,forest)
    c=[f(i,j) for i,j in T]
    A=[[1]*len(T),[1/i+1/j for i,j in T],[(i==1)+(j==1) for i,j in T]]
    r=linprog(c,A_ub=Aub or None,b_ub=[0]*len(Aub) or None,A_eq=A,b_eq=[n,n,l],bounds=[(0,None)]*len(T),method='highs')
    y=r.eqlin.marginals; z=r.ineqlin.marginals if Aub else []
    zs={names[k]:z[k] for k in range(len(z)) if abs(z[k])>1e-9}
    return r.fun,y,zs,{T[k]:round(r.x[k],3) for k in range(len(T)) if r.x[k]>1e-7}
for name,forest in (('ESO',False),('SO',True)):
    for n,l in ((40,7),(41,7),(60,11),(25,10),(27,11),(40,17),(16,8)):
        v,y,z,x=dual(n,l,name,forest=forest)
        print(name,n,l,"LP %.6f"%v,"y=",np.round(y,6),"z=",{k:round(t,6) for k,t in z.items()},x)
