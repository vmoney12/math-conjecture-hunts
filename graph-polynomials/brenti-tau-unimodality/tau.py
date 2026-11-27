import sys
from math import comb, factorial
import numpy as np
from fractions import Fraction
def lah(k,j): return comb(k-1,j-1)*factorial(k)//factorial(j) if j>=1 else (1 if k==0 else 0)
def lc_fail(c):
    return [i for i in range(1,len(c)-1) if c[i]*c[i]<c[i-1]*c[i+1]]
def unimodal(c):
    i=0
    while i+1<len(c) and c[i]<=c[i+1]: i+=1
    while i+1<len(c) and c[i]>=c[i+1]: i+=1
    return i==len(c)-1
def nonreal(c):
    # c[0..] coefficients of x^1..x^n (c_0=0 so factor x)
    co=[float(x) for x in c][::-1]
    while len(co)>1 and co[0]==0: co=co[1:]
    if len(co)<=2: return False
    r=np.roots(co)
    return any(abs(z.imag)>1e-6*max(1,abs(z)) for z in r)
def wpoly(n,P):
    # P(x)=sum_i w_i C(x+n-i,n); solve with x=0..n
    w=[0]*(n+1)
    for x in range(n+1):
        s=sum(w[i]*comb(x+n-i,n) for i in range(x))
        w[x]=P(x)-s   # C(x+n-x,n)=1
    return w
def main():
  cnt=dict(graphs=0,tauNonLC=0,tauNonUni=0,tauNonReal=0,taubarNonLC=0,wNonLC=0,cNonPos=0)
  ex={}
  for line in sys.stdin:
      t=line.split()
      if not t: continue
      n=int(t[0]); a=[0]+list(map(int,t[1:]))   # a[k] partitions into k independent sets
      g=None
      cnt['graphs']+=1
      # c_j = sum_k (-1)^{n-k} a_k L(k,j)
      c=[sum((-1)**(n-k)*a[k]*lah(k,j) for k in range(j,n+1)) for j in range(1,n+1)]
      if any(x<=0 for x in c): cnt['cNonPos']+=1; ex.setdefault('cNonPos',(n,a,c))
      if lc_fail(c): cnt['tauNonLC']+=1; ex.setdefault('tauNonLC',(n,a,c,lc_fail(c)))
      if not unimodal(c): cnt['tauNonUni']+=1; ex.setdefault('tauNonUni',(n,a,c))
      cb=[factorial(j+1)*c[j] for j in range(n)]
      if lc_fail(cb): cnt['taubarNonLC']+=1; ex.setdefault('taubarNonLC',(n,a,cb,lc_fail(cb)))
      if nonreal(c): cnt['tauNonReal']+=1; ex.setdefault('tauNonReal',(n,a,c))
      P=lambda x: sum(a[k]*(factorial(x)//factorial(x-k) if x>=k else 0) for k in range(1,n+1))
      w=wpoly(n,P)
      while w and w[-1]==0: w.pop()
      if lc_fail(w): cnt['wNonLC']+=1; ex.setdefault('wNonLC',(n,a,w,lc_fail(w)))
  print(cnt)
  for k,v in ex.items(): print(k,v)

if __name__=='__main__': main()