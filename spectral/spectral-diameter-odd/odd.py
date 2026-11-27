import numpy as np, itertools, sys
from scipy.optimize import minimize_scalar
def menon_bent(nv):  # bent function x1x2+x3x4+... on F_2^nv, design (2^nv, |D|, .)
    N=2**nv; pts=np.arange(N)
    def f(x): return sum(((x>>(2*i))&1)&((x>>(2*i+1))&1) for i in range(nv//2))%2
    D=[x for x in range(N) if f(x)==1]
    B=np.zeros((N,N))
    for g in range(N):
        for d in D: B[d^g,g]=1
    return B,len(D)
def bip_adj(B):
    a,b=B.shape; A=np.zeros((a+b,a+b)); A[:a,a:]=B; A[a:,:a]=B.T; return A
def bound_odd(n):
    k=(n-1)//2; a,b=k+1,k
    g=lambda x: -(-2*x+2*np.sqrt(max((k-1)*(x*n/2-x*x),0)))
    r=minimize_scalar(g,bounds=(1e-9,n/2),method='bounded')
    return 2*np.sqrt(a*b)+(-r.fun), r.x
for nv in [6,8]:
    B,dsz=menon_bent(nv); N=B.shape[0]
    # attach a pendant vertex to x_0 to get odd order: put the new vertex on the Y side
    B2=np.hstack([B,np.zeros((N,1))]); B2[0,N]=1
    A=bip_adj(B2); n=A.shape[0]
    g=np.sort(np.linalg.eigvalsh(A))[::-1]
    A0=bip_adj(B); g0=np.sort(np.linalg.eigvalsh(A0))[::-1]
    print('nv',nv,'|D|',dsz,'n',n,'Gamma top eigs',np.round(g0[:3],6),'G top',np.round(g[:3],6))
    mid=np.abs(g[2:n-2]).sum()
    best=(-1,None)
    # two-level chain graphs: x1 (adj all Y), x2 (adj Y1), y1, y2 ; x1+x2+y1+y2=n, all>=1
    for x1 in range(1,n):
        for x2 in range(1,n-x1):
            y1=np.arange(1,n-x1-x2); y2=n-x1-x2-y1
            ok=y2>=1; y1=y1[ok]; y2=y2[ok]
            if len(y1)==0: continue
            # M = [[sqrt(x1 y1), sqrt(x1 y2)],[sqrt(x2 y1),0]]; singular values
            a11=np.sqrt(x1*y1); a12=np.sqrt(x1*y2); a21=np.sqrt(x2*y1)
            T=a11**2+a12**2+a21**2; Dt=(a12*a21)**2
            disc=np.sqrt(np.maximum(T*T-4*Dt,0)); l1=np.sqrt((T+disc)/2); l2=np.sqrt(np.maximum((T-disc)/2,0))
            s=np.abs(g[0]-l1)+np.abs(g[1]-l2)+mid+np.abs(g[n-2]+l2)+np.abs(g[n-1]+l1)
            i=np.argmax(s)
            if s[i]>best[0]: best=(s[i],(x1,x2,int(y1[i]),int(y2[i]),l1[i],l2[i]))
    bd,xopt=bound_odd(n)
    print('  best sigma(G,H) over 2-level chain H = %.6f at'%best[0],best[1])
    print('  upper bound on secc(K_{%d,%d}) = %.6f (x*=%.3f); margin %.6f'%((n+1)//2,(n-1)//2,bd,xopt,best[0]-bd))
    sys.stdout.flush()
