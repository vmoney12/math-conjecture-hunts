import numpy as np
from scipy.optimize import linprog
from math import sqrt
def f(i,j):
    a,b=min(i,j),max(i,j); return sqrt(1+(b/a)**2)
s2,s5,s10,s13=sqrt(2),sqrt(5),sqrt(10),sqrt(13)
def formula(n,k):
    if n>=3*k-2: return s2*(n-1)+k*(s5+s13/2-2*s2)
    s=n-2*k+2; return (k-3)*s2+s*(s13/2+s5)+(k-s)*s10
def lp(n,k,D=40,P=True,R=True):
    T=[(i,j) for i in range(1,D+1) for j in range(i,D+1) if not (i==1 and j==1)]
    c=[f(i,j) for i,j in T]
    Aeq=[[1]*len(T),[1/i+1/j for i,j in T],[(i==1)+(j==1) for i,j in T]]; beq=[n-1,n,k]
    Aub=[];bub=[]
    if P: # m12 - sum_{j>=3} m_2j <= 0
        Aub.append([(1 if (i,j)==(1,2) else 0)-(1 if (i==2 and j>=3) else 0) for i,j in T]); bub.append(0)
    if R: # sum_{3<=i<=j} m_ij - n_{>=3} <= -1
        Aub.append([(1 if i>=3 else 0) - ((i>=3)/i+(j>=3)/j) for i,j in T]); bub.append(-1)
    r=linprog(c,A_ub=Aub or None,b_ub=bub or None,A_eq=Aeq,b_eq=beq,bounds=[(0,None)]*len(T),method='highs')
    sol={T[q]:round(r.x[q],4) for q in range(len(T)) if r.x[q]>1e-7}
    return r.fun,sol,r
if __name__=="__main__":
    for n,k in [(16,4),(16,6),(16,7),(16,8),(16,9),(20,8),(20,10),(30,12),(30,16),(40,21),(60,31),(100,40)]:
        v,sol,r=lp(n,k)
        print(n,k,"LP",round(v,8),"formula",round(formula(n,k),8),"diff",round(formula(n,k)-v,8),sol, "duals",np.round(r.eqlin.marginals,6),np.round(r.ineqlin.marginals,6))
