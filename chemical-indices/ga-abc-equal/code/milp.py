# Integer search: edge-type multiplicities m_t with sum(GA-ABC)=0 exactly (radicand-wise),
# integer vertex counts n_x, and a connected degree-class graph (flow formulation).
import sys, numpy as np, math
from fractions import Fraction as Fr
from scipy.optimize import milp, LinearConstraint, Bounds
from tstar import setup
from lp import GA, ABC, ABS, AG
def lcm(a,b): return a*b//math.gcd(a,b)
def solve(D, A, B, root=None, maxn=400, U=2000, timelimit=600, extra=None):
    alive,vecs,_,_,zero=setup(D,A,B)
    T=list(alive); degs=sorted({d for t in T for d in t})
    rads=sorted({r for t in T for r in vecs[t]})
    nT=len(T); nD=len(degs); di={d:i for i,d in enumerate(degs)}
    arcs=[]  # directed arcs for flow, one per type with x!=y in each direction
    for j,(x,y) in enumerate(T):
        if x!=y and x>=2: arcs.append((j,x,y)); arcs.append((j,y,x))
    nA=len(arcs)
    # variable layout: m[nT], n[nD], yb[nT], zb[nD], f[nA]
    om=0; on=nT; oy=on+nD; oz=oy+nT; of=oz+nD; N=of+nA
    rows=[]; lo=[]; hi=[]
    def row(): return np.zeros(N)
    for r in rads:
        coeffs=[vecs[t].get(r,Fr(0)) for t in T]
        L=1
        for c in coeffs: L=lcm(L,c.denominator)
        a=row()
        for j,c in enumerate(coeffs): a[om+j]=float(c*L)
        g=0
        for v in a: g=math.gcd(g,int(round(v)))
        if g>1: a/=g
        rows.append(a); lo.append(0); hi.append(0)
    for d in degs:
        a=row()
        for j,(x,y) in enumerate(T):
            if x==d: a[om+j]+=1
            if y==d: a[om+j]+=1
        a[on+di[d]]=-d
        rows.append(a); lo.append(0); hi.append(0)
    for j in range(nT):
        a=row(); a[om+j]=1; a[oy+j]=-1; rows.append(a); lo.append(0); hi.append(np.inf)
        a=row(); a[om+j]=1; a[oy+j]=-U; rows.append(a); lo.append(-np.inf); hi.append(0)
    for i in range(nD):
        a=row(); a[on+i]=1; a[oz+i]=-1; rows.append(a); lo.append(0); hi.append(np.inf)
        a=row(); a[on+i]=1; a[oz+i]=-U; rows.append(a); lo.append(-np.inf); hi.append(0)
    # a type used implies both its degrees used
    for j,(x,y) in enumerate(T):
        for d in {x,y}:
            a=row(); a[oy+j]=1; a[oz+di[d]]=-1; rows.append(a); lo.append(-np.inf); hi.append(0)
    # flow connectivity from root
    rt=di[root]
    a=row(); a[oz+rt]=1; rows.append(a); lo.append(1); hi.append(1)
    for k,(j,x,y) in enumerate(arcs):
        a=row(); a[of+k]=1; a[oy+j]=-nD; rows.append(a); lo.append(-np.inf); hi.append(0)
    for d in degs:
        a=row()
        for k,(j,x,y) in enumerate(arcs):
            if y==d: a[of+k]+=1
            if x==d: a[of+k]-=1
        if d==1: continue
        if d==root:
            for i in range(nD):
                if i!=rt and degs[i]>=2: a[oz+i]+=1
        else:
            a[oz+di[d]]-=1
        rows.append(a); lo.append(0); hi.append(0)
    a=row(); a[on:on+nD]=1; rows.append(a); lo.append(2); hi.append(maxn)
    if extra: extra(rows,lo,hi,row,T,degs,om,on,oy,oz)
    c=np.zeros(N); c[on:on+nD]=1  # minimize vertices
    integ=np.zeros(N); integ[:of]=1
    lb=np.zeros(N); ub=np.full(N,np.inf); ub[oy:of]=1
    res=milp(c,constraints=LinearConstraint(np.array(rows),lo,hi),integrality=integ,bounds=Bounds(lb,ub),options={'time_limit':timelimit,'disp':False})
    if res.x is None: return None, res
    x=np.round(res.x).astype(int)
    m={T[j]:int(x[om+j]) for j in range(nT) if x[om+j]>0}
    nn={degs[i]:int(x[on+i]) for i in range(nD) if x[on+i]>0}
    return (m,nn), res
if __name__=='__main__':
    D=int(sys.argv[1]); root=int(sys.argv[2]); which=sys.argv[3] if len(sys.argv)>3 else 'gaabc'
    A,B={'gaabc':(GA,ABC),'abcabs':(ABC,ABS)}[which]
    sol,res=solve(D,A,B,root=root,maxn=int(sys.argv[4]) if len(sys.argv)>4 else 400)
    print(res.status,res.message)
    if sol:
        m,nn=sol; print('m',m); print('n',nn,'total',sum(nn.values()),'edges',sum(m.values()))
