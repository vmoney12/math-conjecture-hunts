import numpy as np, sys
from mpmath import mp, mpf, sqrt as msqrt, findroot, diff
mp.dps=40
nv=int(sys.argv[1]); N=2**nv
x=np.arange(N)
f=np.zeros(N,dtype=int)
for i in range(nv//2): f^=((x>>(2*i))&1)&((x>>(2*i+1))&1)
D=np.nonzero(f)[0]
B=np.zeros((N,N+1))
for g in range(N): B[D^g,g]=1
B[0,N]=1  # pendant vertex on the block side, attached to point 0
# check design equation on the N x N part
BB=B[:,:N]@B[:,:N].T; r=len(D); lam=BB[0,1] if BB[0,1]==BB[1,2] else None
print('design v=%d k=%d lambda=%s'%(N,r,lam), 'check', np.allclose(BB, (r-lam)*np.eye(N)+lam*np.ones((N,N))))
# singular values of B give the spectrum of the bipartite graph: +-s_i and |N+1-N| zeros
s=np.linalg.svd(B,compute_uv=False)  # N values
n=2*N+1
g=np.concatenate([s,[0.0],-s[::-1]])  # sorted decreasing
mid=np.abs(g[2:n-2]).sum()
def sig(x1,x2,y1,y2):
    a11=np.sqrt(x1*y1); a12=np.sqrt(x1*y2); a21=np.sqrt(x2*y1)
    T=a11**2+a12**2+a21**2; Dt=(a12*a21)**2
    disc=np.sqrt(max(T*T-4*Dt,0)); l1=np.sqrt((T+disc)/2); l2=np.sqrt(max((T-disc)/2,0))
    return abs(g[0]-l1)+abs(g[1]-l2)+mid+abs(g[n-2]+l2)+abs(g[n-1]+l1), l1, l2
c=[n/3,n/6,n/3]
best=(-1,None)
R=int(sys.argv[2]) if len(sys.argv)>2 else 25
for x1 in range(int(c[0])-R,int(c[0])+R):
  for x2 in range(int(c[1])-R,int(c[1])+R):
    for y1 in range(int(c[2])-R,int(c[2])+R):
      y2=n-x1-x2-y1
      if min(x1,x2,y1,y2)<1: continue
      v,l1,l2=sig(x1,x2,y1,y2)
      if v>best[0]: best=(v,(x1,x2,y1,y2))
k=(n-1)//2; a,b=k+1,k
xs=mpf(n)
h=lambda t: -2*t+2*msqrt((k-1)*(n*t/2-t*t))
t0=findroot(lambda t: diff(h,t), mpf(n)/4)
bd=2*msqrt(a*b)+h(t0)
print('n=%d best sigma=%.6f at %s; bound on secc(K_{%d,%d})=%s; margin=%.4f'%(n,best[0],best[1],a,b,mp.nstr(bd,15),best[0]-float(bd)))
