import sys, numpy as np
MMAX=60
ms=np.arange(1,MMAX+1,dtype=np.int64)
from collections import defaultdict
minall={}; minstab={}
for line in open(sys.argv[1]):
    t=line.split(); ia=t.index('A'); ii=t.index('I')
    A=[int(v) for v in t[ia+1:ii]]; I=[int(v) for v in t[ii+1:]]
    h=A[1]
    d=max(len(A),len(I)+1,3)
    P=np.zeros((MMAX,d),dtype=np.int64)
    P[:,:len(A)]+=np.array(A); P[:,1:len(I)+1]+=np.outer(ms,np.array(I)); P[:,2]+=ms*(ms-1)//2
    df=np.diff(P,axis=1); neg=np.maximum.accumulate(df<0,axis=1)
    bad=((df>0)[:,1:] & neg[:,:-1]).any(axis=1)
    for k in np.nonzero(bad)[0]:
        n=h+int(ms[k]); c=P[k]; nz=len(c)
        while c[nz-1]==0: nz-=1
        mr=np.roots(c[:nz][::-1].astype(float)).real.max()
        key=n
        if n not in minall or mr<minall[n][0]: minall[n]=(mr,int(ms[k]),A,I)
        if mr<0: minstab.setdefault(n,[]).append((mr,int(ms[k]),A,I))
for n in sorted(minall)[:12]: print("order",n,"best maxRe %.5f m=%d A(H)=%s I(H)=%s"%minall[n], "stable count",len(minstab.get(n,[])))
