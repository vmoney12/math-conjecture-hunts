# exact (sympy rational) and float values of dK at the far edge of lollipop L_{r,n-r}, all r
import numpy as np, sys
def lolW(n,r):
    W=np.zeros((n,n))
    for i in range(r):
        for j in range(i+1,r): W[i,j]=W[j,i]=1
    prev=r-1
    for v in range(r,n): W[prev,v]=W[v,prev]=1; prev=v
    return W
def dK(W,x,y):
    n=len(W); d=W.sum(1); s=d**-0.5; L=np.eye(n)-np.outer(s,s)*W
    ev,V=np.linalg.eigh(L); keep=ev>1e-9; Vk=V[:,keep]; M=(Vk/ev[keep]**2)@Vk.T
    dA=np.zeros((n,n)); dA[x,y]=dA[y,x]=1; dd=np.zeros(n); dd[x]=dd[y]=1
    dL=-np.outer(s,s)*dA + 0.5*np.outer(s,s)*W*(np.add.outer(dd/d,dd/d))
    return -np.trace(M@dL)
for n in list(range(5,31))+[40,50,60,80,100,150,200]:
    vals={r:dK(lolW(n,r),n-2,n-1) for r in range(2,n-1)}
    rb=max(vals,key=vals.get)
    print(n, 'best r',rb, f'{vals[rb]:.6f}', ' r=3:',f'{vals[3]:.6f}', ' r=4:',f'{vals.get(4,float("nan")):.6f}', ' best/n', f'{vals[rb]/n:.4f}')
