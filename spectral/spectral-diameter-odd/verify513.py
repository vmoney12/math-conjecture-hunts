import numpy as np, mpmath as mp
mp.mp.dps=40
nv=8; N=2**nv
f=lambda x: sum(((x>>(2*i))&1)&((x>>(2*i+1))&1) for i in range(nv//2))%2
D=[x for x in range(N) if f(x)==1]; assert len(D)==120
B=np.zeros((N,N))
for g in range(N):
    for d in D: B[d^g,g]=1
assert np.allclose(B@B.T,64*np.eye(N)+56*np.ones((N,N)))
n=2*N+1; A=np.zeros((n,n)); A[:N,N:2*N]=B; A[N:2*N,:N]=B.T; A[0,2*N]=A[2*N,0]=1
# H: X1=171 ~ all Y (Y1=171, Y2=86); X2=85 ~ Y1
x1,x2,y1,y2=171,85,171,86; assert x1+x2+y1+y2==n
H=np.zeros((n,n)); X1=range(0,x1); X2=range(x1,x1+x2); Y1=range(x1+x2,x1+x2+y1); Y2=range(x1+x2+y1,n)
for a in X1:
    for b in list(Y1)+list(Y2): H[a,b]=H[b,a]=1
for a in X2:
    for b in Y1: H[a,b]=H[b,a]=1
eg=np.sort(np.linalg.eigvalsh(A))[::-1]; eh=np.sort(np.linalg.eigvalsh(H))[::-1]
sig=np.abs(eg-eh).sum()
k=(n-1)//2; a,b=k+1,k
g=lambda x: -2*x+2*mp.sqrt((k-1)*(x*n/mp.mpf(2)-x*x))
xs=mp.findroot(lambda x: mp.diff(g,x), 120.2); bound=2*mp.sqrt(a*b)+g(xs)
print('n',n,'sigma(G,H)',sig,'bound',mp.nstr(bound,15),'margin',sig-float(bound))
