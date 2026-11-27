import numpy as np, sys
from mpmath import mp, mpf, sqrt as msqrt, findroot, diff
mp.dps=30
def bound(n):
    k=(n-1)//2; a,b=k+1,k
    h=lambda t: -2*t+2*msqrt((k-1)*(n*t/2-t*t))
    t0=findroot(lambda t: diff(h,t), mpf(n)/4)
    return float(2*msqrt(a*b)+h(t0))
def spec_from_B(B):
    p,q=B.shape; n=p+q
    s=np.linalg.svd(B,compute_uv=False)
    g=np.concatenate([s,np.zeros(n-2*len(s)),-s[::-1]]); return np.sort(g)[::-1]
def best_chain(g):
    n=len(g); mid=np.abs(g[2:n-2]).sum(); best=(-1,None)
    for x1 in range(1,n):
        for x2 in range(1,n-x1):
            y1=np.arange(1,n-x1-x2); y2=n-x1-x2-y1
            if len(y1)==0: continue
            a11=np.sqrt(x1*y1); a12=np.sqrt(x1*y2); a21=np.sqrt(x2*y1)
            T=a11**2+a12**2+a21**2; Dt=(a12*a21)**2
            disc=np.sqrt(np.maximum(T*T-4*Dt,0)); l1=np.sqrt((T+disc)/2); l2=np.sqrt(np.maximum((T-disc)/2,0))
            s=np.abs(g[0]-l1)+np.abs(g[1]-l2)+mid+np.abs(g[n-2]+l2)+np.abs(g[n-1]+l1)
            i=np.argmax(s)
            if s[i]>best[0]: best=(s[i],(x1,x2,int(y1[i]),int(y2[i])))
    return best
def paley(q):
    QR=set((x*x)%q for x in range(1,q))
    B=np.zeros((q,q))
    for g in range(q):
        for d in QR: B[(d+g)%q,g]=1
    return B
def isprime(q): return q>1 and all(q%d for d in range(2,int(q**.5)+1))
for q in [p for p in range(19,72) if isprime(p) and p%4==3]:
    for comp in [0,1]:
        B=paley(q)
        if comp: B=1-B   # complement design (q, (q+1)/2, (q+1)/4)
        for mode in ['pendant','delete']:
            if mode=='pendant':
                B2=np.hstack([B,np.zeros((q,1))]); B2[0,q]=1
            else:
                B2=B[:, 1:]
            g=spec_from_B(B2); n=len(g)
            # connectivity: skip check (designs connected); pendant fine
            v,h=best_chain(g); bd=bound(n)
            print('q=%d comp=%d %s n=%d sigma=%.4f H=%s bound=%.4f margin=%.4f'%(q,comp,mode,n,v,h,bd,v-bd)); sys.stdout.flush()
