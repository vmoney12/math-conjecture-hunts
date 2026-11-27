import numpy as np
from scipy.optimize import minimize_scalar
def bound_odd(n):
    k=(n-1)//2; a,b=k+1,k
    g=lambda x: -(-2*x+2*np.sqrt(max((k-1)*(x*n/2-x*x),0)))
    r=minimize_scalar(g,bounds=(1e-9,n/2),method='bounded',options={'xatol':1e-12})
    return 2*np.sqrt(a*b)-r.fun
def bestchain(g):
    n=len(g); best=(-1,None)
    for x1 in range(1,n):
        for x2 in range(0,n-x1):
            y1=np.arange(1,n-x1-x2+1); y2=n-x1-x2-y1
            ok=y2>=0; y1=y1[ok]; y2=y2[ok]
            if len(y1)==0: continue
            a11=np.sqrt(x1*y1); a12=np.sqrt(x1*y2); a21=np.sqrt(x2*y1)
            T=a11**2+a12**2+a21**2; Dt=(a12*a21)**2
            disc=np.sqrt(np.maximum(T*T-4*Dt,0)); l1=np.sqrt((T+disc)/2); l2=np.sqrt(np.maximum((T-disc)/2,0))
            mid=np.abs(g[2:n-2]).sum()
            s=np.abs(g[0]-l1)+np.abs(g[1]-l2)+mid+np.abs(g[n-2]+l2)+np.abs(g[n-1]+l1)
            i=np.argmax(s)
            if s[i]>best[0]: best=(s[i],(x1,x2,int(y1[i]),int(y2[i])))
    return best
def bipA(B):
    a,b=B.shape; A=np.zeros((a+b,a+b)); A[:a,a:]=B; A[a:,:a]=B.T; return A
# L3(6) latin square graph from Z6 Cayley table -> (36,15,6) design incidence
N=36; cells=[(r,c) for r in range(6) for c in range(6)]
B=np.zeros((N,N))
for i,(r,c) in enumerate(cells):
    for j,(r2,c2) in enumerate(cells):
        if i!=j and (r==r2 or c==c2 or (r+c)%6==(r2+c2)%6): B[i,j]=1
print('design check (36,15,6):',np.allclose(B@B.T,9*np.eye(N)+6*np.ones((N,N))))
for name,Bm,extra in [('L3(6)+pendant',B,1),('L3(6)+P3 tail',B,3)]:
    a,b=Bm.shape
    A=bipA(Bm); n0=A.shape[0]; n=n0+extra; A2=np.zeros((n,n)); A2[:n0,:n0]=A
    prev=0
    for t in range(extra): A2[prev,n0+t]=A2[n0+t,prev]=1; prev=n0+t
    g=np.sort(np.linalg.eigvalsh(A2))[::-1]
    s,arg=bestchain(g); bd=bound_odd(n)
    print(name,'n',n,'best sigma %.4f'%s,arg,'bound %.4f'%bd,'margin %.4f'%(s-bd))
