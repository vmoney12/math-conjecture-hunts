import numpy as np, sys
from scipy.optimize import linprog
from math import sqrt
from lp import F, load
def lp2(n,l,f,D=14):
    T=[(i,j) for i in range(1,D+1) for j in range(i,D+1) if not (i==1 and j==1)]
    c=[f(i,j) for i,j in T]
    A=[[1]*len(T),[1/i+1/j for i,j in T],[(i==1)+(j==1) for i,j in T]]
    b=[n,n,l]
    Aub=[];bub=[]
    # V<=2 is a disjoint union of paths, each with at most one leaf: m12+m22 <= n_2
    Aub.append([((i,j) in ((1,2),(2,2))) - ((i==2)+(j==2))/2 for i,j in T]); bub.append(0)
    # for k>=3: edges inside V>=k <= |V>=k|
    for k in range(3,D+1):
        Aub.append([(i>=k and j>=k) - ((i>=k)/i+(j>=k)/j) for i,j in T]); bub.append(0)
    r=linprog(c,A_ub=Aub,b_ub=bub,A_eq=A,b_eq=b,bounds=[(0,None)]*len(T),method='highs')
    sol={T[k]:round(r.x[k],4) for k in range(len(T)) if r.x[k]>1e-7}
    return r.fun,sol
if __name__=='__main__':
    data=load()
    for name in sys.argv[1:]:
        print("==",name)
        for (n,l),v in sorted(data.items()):
            if n not in (12,15,18) or l<1 or l>n-3: continue
            val,sol=lp2(n,l,F[name])
            print(n,l,"min %.6f LP %.6f gap %.4f"%(v[name],val,v[name]-val),{k:float(x) for k,x in sol.items()})
