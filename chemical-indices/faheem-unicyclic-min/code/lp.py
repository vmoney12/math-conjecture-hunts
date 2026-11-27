import numpy as np, sys
from scipy.optimize import linprog
from math import sqrt
F={'SO':lambda x,y:sqrt(x*x+y*y),'ESO':lambda x,y:(x+y)*sqrt(x*x+y*y)}
def load():
    data={}
    for f in ('../results/uni_5_13.txt','../results/uni_14_16.txt','../results/uni_17_19.txt'):
        for line in open(f):
            t=line.split()
            if not t or not t[0].startswith('n='): continue
            n=int(t[0][2:]); l=int(t[1][2:])
            data[(n,l)]={'ESO':float(t[t.index('ESOmin')+1]),'SO':float(t[t.index('SOmin')+1])}
    return data
def lp(n,l,f,D=14,extra=True):
    T=[(i,j) for i in range(1,D+1) for j in range(i,D+1) if not (i==1 and j==1)]
    c=[f(i,j) for i,j in T]
    A=[[1]*len(T),[1/i+1/j for i,j in T],[(i==1)+(j==1) for i,j in T]]
    b=[n,n,l]
    Aub=[];bub=[]
    if extra:
        # n_d >= 0 automatically. m_12 <= n_2 : m12 - sum_e incid2/2 <=0
        row=[]
        for i,j in T:
            v=(1 if (i,j)==(1,2) else 0) - (((i==2)+(j==2))/2)
            row.append(v)
        Aub.append(row);bub.append(0)
    r=linprog(c,A_ub=Aub or None,b_ub=bub or None,A_eq=A,b_eq=b,bounds=[(0,None)]*len(T),method='highs')
    sol={T[k]:round(r.x[k],4) for k in range(len(T)) if r.x[k]>1e-7}
    return r.fun,sol
if __name__=="__main__":
  data=load()
  for name in ('ESO','SO'):
    for ex in (False,True):
      print("==",name,"extra" if ex else "basic")
      for (n,l),v in sorted(data.items()):
          if n not in (12,16,18) or l<1 or l>n-3: continue
          val,sol=lp(n,l,F[name],extra=ex)
          print(n,l,"min %.6f LP %.6f gap %.4f"%(v[name],val,v[name]-val),sol)
