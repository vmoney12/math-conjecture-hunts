# Q3.4 search: G = K_m join H, A(G) = A(H) + m x I(H) + C(m,2) x^2. Report non-unimodal cases and their max real root part.
import sys, numpy as np
MMAX=int(sys.argv[2]) if len(sys.argv)>2 else 200
ms=np.arange(1,MMAX+1,dtype=np.int64)
best=[]; cnt=0; nonuni=0
for line in open(sys.argv[1]):
    t=line.split(); ia=t.index('A'); ii=t.index('I')
    A=[int(v) for v in t[ia+1:ii]]; I=[int(v) for v in t[ii+1:]]
    d=max(len(A),len(I)+1,3)
    P=np.zeros((MMAX,d),dtype=np.int64)
    P[:,:len(A)]+=np.array(A)
    P[:,1:len(I)+1]+=np.outer(ms,np.array(I))
    P[:,2]+=ms*(ms-1)//2
    df=np.diff(P,axis=1)
    neg=np.maximum.accumulate(df<0,axis=1)
    bad=((df>0)[:,1:] & neg[:,:-1]).any(axis=1)
    cnt+=1
    for k in np.nonzero(bad)[0]:
        nonuni+=1
        c=P[k]; nz=len(c)
        while c[nz-1]==0: nz-=1
        r=np.roots(c[:nz][::-1].astype(float)); mr=r.real.max()
        best.append((mr,int(ms[k]),A,I))
best.sort()
print("H pairs",cnt,"nonunimodal (H,m) cases",nonuni)
for b in best[:15]: print("maxRe=%.5f m=%d A(H)=%s I(H)=%s"%b)
