# Real-stability line test for X_G in k variables, G a Dyck-path graph.
# X_G = sum c_lam e_lam (from epos DUMP). For homogeneous f with nonnegative coefficients,
# f is real stable iff f(a + t*1) is real-rooted in t for every real a (hyperbolic in direction 1,
# and the positive orthant lies in the hyperbolicity cone). We sample integer a.
# usage: python3 lines.py k NPTS seed [mode] < dump    mode: rand (default) | circle (k=3 only)
import sys, numpy as np
sys.path.insert(0,'/home/user/gp/src/mms')
from math import comb
exec(open('/home/user/gp/src/mms/rrexact.py').read())
k=int(sys.argv[1]); NP=int(sys.argv[2]); seed=int(sys.argv[3]); mode=sys.argv[4] if len(sys.argv)>4 else 'rand'
rng=np.random.default_rng(seed)
M=10**6
def pts():
    if mode=='circle':
        th=np.linspace(0,2*np.pi,NP,endpoint=False)+rng.uniform(0,2*np.pi/NP)
        u=np.array([1,-1,0])/np.sqrt(2); v=np.array([1,1,-2])/np.sqrt(6)
        P=np.outer(np.cos(th),u)+np.outer(np.sin(th),v)
        return np.rint(P*M).astype(np.int64)
    return rng.integers(-M,M+1,size=(NP,k))
def polys_float(terms,a):
    A=a.shape[0]; af=a.astype(float)/M
    E=np.zeros((A,k+1)); E[:,0]=1
    for m in range(k):
        E[:,1:]=E[:,1:]+af[:,m:m+1]*E[:,:-1]
    # P_j(t) = sum_i C(k-i,j-i) e_i(a) t^{j-i}, ascending in t
    nmax=max(max(l) for l,_ in terms)
    P={}
    for j in range(1,nmax+1):
        if j>k: P[j]=None; continue
        p=np.zeros((A,j+1))
        for i in range(j+1): p[:,j-i]=comb(k-i,j-i)*E[:,i]
        P[j]=p
    n=sum(terms[0][0]); f=np.zeros((A,n+1))
    for lam,c in terms:
        if any(P[j] is None for j in lam): continue
        q=np.ones((A,1))
        for j in lam:
            p=P[j]; r=np.zeros((A,q.shape[1]+p.shape[1]-1))
            for u in range(p.shape[1]): r[:,u:u+q.shape[1]]+=p[:,u:u+1]*q
            q=r
        f+=c*q
    return f
def poly_exact(terms,a):
    E=[1]+[0]*k
    for m in range(k):
        for i in range(k,0,-1): E[i]+=a[m]*E[i-1]
    def P(j):
        return [comb(k-i,j-i)*E[i] for i in range(j,-1,-1)]  # ascending in t: index s=j-i
    n=sum(terms[0][0]); f=[0]*(n+1)
    for lam,c in terms:
        if any(j>k for j in lam): continue
        q=[1]
        for j in lam:
            p=P(j); r=[0]*(len(q)+len(p)-1)
            for u,x in enumerate(p):
                for w,y in enumerate(q): r[u+w]+=x*y
            q=r
        for s in range(len(q)): f[s]+=c*q[s]
    return f
ng=npoly=flag=bad=0; skipped=0
for line in sys.stdin:
    if not line.startswith('DUMP'): continue
    parts=line.split(); g=parts[1]; terms=[]
    for tok in parts[2:]:
        lam,c=tok[1:].split(':'); terms.append((tuple(map(int,lam.split(','))),int(c)))
    # chi_G(k)>0 needed: if every term has a part >k, X_G vanishes in k variables
    if all(any(j>k for j in lam) for lam,_ in terms): skipped+=1; continue
    ng+=1
    a=pts(); f=polys_float(terms,a)
    n=f.shape[1]-1; lead=f[:,n:n+1]
    C=np.zeros((f.shape[0],n,n)); C[:,1:,:-1]=np.eye(n-1); C[:,:,-1]=-f[:,:n]/lead
    ev=np.linalg.eigvals(C)
    sc=np.max(np.abs(ev.imag)/np.maximum(1,np.abs(ev)),axis=1)
    npoly+=len(sc)
    for idx in np.nonzero(sc>1e-6)[0]:
        flag+=1
        fe=poly_exact(terms,[int(x) for x in a[idx]])
        if not exact_rr(fe):
            bad+=1; print('NONRR',g,'k',k,'a',*a[idx].tolist(),'f',*fe,flush=True)
print('k',k,'mode',mode,'graphs',ng,'skipped',skipped,'polys',npoly,'flagged',flag,'nonRR',bad,file=sys.stderr)
