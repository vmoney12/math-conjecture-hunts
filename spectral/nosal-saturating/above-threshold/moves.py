import numpy as np, itertools, mpmath as mp
mp.mp.dps=40
def lam(B,n):
    K=len(n); M=mp.matrix(K,K)
    for i in range(K):
        for j in range(K): M[i,j]=B[i][j]*n[j]
    ev=mp.eig(M)[0]; return max(mp.re(e) for e in ev)
def mm(B,n):
    K=len(n); return mp.mpf(sum(B[i][j]*n[i]*n[j] for i in range(K) for j in range(K)))/2
def ff(B,n):
    K=len(n); tot=mp.mpf(0)
    for i in range(K):
        for j in range(i,K):
            if B[i][j]: continue
            com=[p for p in range(K) if B[i][p] and B[j][p]]
            sat=any(B[p][q] for p in com for q in com)
            if sat: tot+= (n[i]*(n[i]-1)/2 if i==j else n[i]*n[j])
    return tot
def k4free(B):
    K=len(B)
    for c in itertools.combinations(range(K),4):
        if all(B[x][y] for x,y in itertools.combinations(c,2)): return False
    return True
a=mp.mpf(4000); d=a/4; s=4*a+2*d
names=['T','D1','D2','S']
B0=[[0,1,1,1],[1,0,1,0],[1,1,0,0],[1,0,0,0]]
n0=[a,d,d,s]
L0=lam(B0,n0); m0=mm(B0,n0); f0=ff(B0,n0)
print('base slack',L0**2-m0,'h',f0-m0/9)
res=[]
for src in [None,0,1,2,3]:
  for Nmask in range(1,32):
    N=[k for k in range(5) if Nmask>>k&1]  # index 4 = W itself not allowed (independent)
    if 4 in N: continue
    for w in [mp.mpf(1)]:
        K=5
        B=[row[:]+[0] for row in B0]+[[0]*5]
        for k in N: B[4][k]=B[k][4]=1
        if not k4free(B): continue
        n=n0[:]+[w]
        if src is not None:
            if N==[x for x in range(4) if B0[src][x]]: continue
            n[src]-=w
        L=lam(B,n); m=mm(B,n); f=ff(B,n)
        dg=(L**2-m)-(L0**2-m0); dh=(f-m/9)-(f0-m0/9)
        res.append((src,tuple(names[k] for k in N),float(dg),float(dh),float(dh/dg) if dg!=0 else None))
for r in sorted(res,key=lambda r:(r[2]<=0, r[4] if r[4] is not None else 1e9)):
    print(r)
