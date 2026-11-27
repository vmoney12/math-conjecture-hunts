# Conj 3.5 families: most negative dK over non-edges
import numpy as np
def dKall(W):
    n=len(W); d=W.sum(1); s=d**-0.5; L=np.eye(n)-np.outer(s,s)*W
    ev,V=np.linalg.eigh(L); keep=ev>1e-9; Vk=V[:,keep]; M=(Vk/ev[keep]**2)@Vk.T
    S=np.outer(s,s); best=(1e18,None)
    for x in range(n):
        for y in range(x+1,n):
            dA=np.zeros((n,n)); dA[x,y]=dA[y,x]=1; dd=np.zeros(n); dd[x]=dd[y]=1
            dL=-S*dA + 0.5*S*W*(np.add.outer(dd/d,dd/d))
            v=-np.sum(M*dL)
            if v<best[0]: best=(v,(x,y,int(W[x,y])))
    return best
def path(n):
    W=np.zeros((n,n))
    for i in range(n-1): W[i,i+1]=W[i+1,i]=1
    return W
def barbell(r1,r2,s):  # K_r1, path of s internal vertices, K_r2
    n=r1+r2+s; W=np.zeros((n,n))
    for i in range(r1):
        for j in range(i+1,r1): W[i,j]=W[j,i]=1
    for i in range(r1+s,n):
        for j in range(i+1,n): W[i,j]=W[j,i]=1
    chain=[r1-1]+list(range(r1,r1+s))+[r1+s]
    for a,b in zip(chain,chain[1:]): W[a,b]=W[b,a]=1
    return W
for n in range(8,41):
    pv=dKall(path(n))
    best=(0,None)
    for r1 in range(2,n):
        for r2 in range(2,n-r1+1):
            s=n-r1-r2
            if s<0 or r2>r1: continue
            v=dKall(barbell(r1,r2,s))
            if v[0]<best[0]: best=(v[0],(r1,r2,s,v[1]))
    print(n,'path',f'{pv[0]:.4f}',pv[1],' best barbell',f'{best[0]:.4f}',best[1], 'BEATS' if best[0]<pv[0]-1e-9 else '')
