# Local search for K4-free G with lambda > sqrt(m) minimising (f - m/9)/sqrt(m),
# f = #non-edges uv whose common neighbourhood contains an edge.
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1]))
a,d=int(sys.argv[2]),int(sys.argv[3]); s=4*a+2*d-1
n=a+2*d+s
A=np.zeros((n,n),dtype=np.int64)
Ai=range(a); D1=range(a,a+d); D2=range(a+d,a+2*d); S=range(a+2*d,n)
for u in Ai:
    for v in list(D1)+list(D2)+list(S): A[u,v]=A[v,u]=1
for u in D1:
    for v in D2: A[u,v]=A[v,u]=1
def score(A):
    m=A.sum()//2
    E=np.einsum('uw,uz,vw,vz,wz->uv',A,A,A,A,A,optimize=True)//2
    if (E*A).sum()>0: return None  # K4
    f=((E>0)&(A==0)).sum()
    f=(f-np.trace((E>0).astype(int)))//2
    lam=np.linalg.eigvalsh(A.astype(float))[-1]
    if lam*lam<=m+1e-9: return None
    return (f-m/9)/np.sqrt(m),f,m,lam
cur=score(A); best=cur; print('start',cur,flush=True)
T=0.002
for it in range(int(sys.argv[4])):
    u,v=rng.integers(n,size=2)
    if u==v: continue
    A[u,v]^=1; A[v,u]^=1
    sc=score(A)
    if sc is not None and (sc[0]<cur[0] or rng.random()<np.exp((cur[0]-sc[0])/T)):
        cur=sc
        if sc[0]<best[0]-1e-12:
            best=sc; print(it,best,flush=True); np.save('best_%s.npy'%sys.argv[1],A)
    else:
        A[u,v]^=1; A[v,u]^=1
    T*=0.9997
print('final best',best)
