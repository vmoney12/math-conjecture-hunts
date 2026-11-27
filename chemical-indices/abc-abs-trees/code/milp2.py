# Exact ABC = ABS (or GA = ABC) by radicands, as an integer program with a free root.
# mode tree: n - m = 1 (trees; (2,2) edges contracted WLOG); mode conn: m >= n-1 and a leaf.
import sys, numpy as np, math
from fractions import Fraction as Fr
from scipy.optimize import milp, LinearConstraint, Bounds
from tstar import setup
from lp import GA, ABC, ABS
def lcm(a,b): return a*b//math.gcd(a,b)
def solve(D, A, B, mode='tree', maxn=10**6, U=10**5, timelimit=600, extra_types=()):
    alive,vecs,_,_,zero=setup(D,A,B)
    T=list(alive)+[t for t in zero if t in extra_types]
    degs=sorted({d for t in T for d in t}); rads=sorted({r for t in alive for r in vecs[t]})
    nT=len(T); nD=len(degs); di={d:i for i,d in enumerate(degs)}
    arcs=[]
    for j,(x,y) in enumerate(T):
        if x!=y and x>=2: arcs.append((j,x,y)); arcs.append((j,y,x))
    nA=len(arcs); core=[i for i,d in enumerate(degs) if d>=2]
    om=0; on=nT; oy=on+nD; oz=oy+nT; orr=oz+nD; of=orr+nD; os_=of+nA; N=os_+nD
    rows=[]; lo=[]; hi=[]
    def row(): return np.zeros(N)
    def add(a,l,h): rows.append(a); lo.append(l); hi.append(h)
    for r in rads:
        coeffs=[vecs[t].get(r,Fr(0)) if t in vecs else Fr(0) for t in T]
        L=1
        for c in coeffs: L=lcm(L,c.denominator)
        a=row()
        for j,c in enumerate(coeffs): a[om+j]=float(c*L)
        g=0
        for v in a[om:om+nT]: g=math.gcd(g,int(round(v)))
        if g>1: a/=g
        add(a,0,0)
    for d in degs:
        a=row()
        for j,(x,y) in enumerate(T):
            if x==d: a[om+j]+=1
            if y==d: a[om+j]+=1
        a[on+di[d]]=-d; add(a,0,0)
    for j in range(nT):
        a=row(); a[om+j]=1; a[oy+j]=-1; add(a,0,np.inf)
        a=row(); a[om+j]=1; a[oy+j]=-U; add(a,-np.inf,0)
    for i in range(nD):
        a=row(); a[on+i]=1; a[oz+i]=-1; add(a,0,np.inf)
        a=row(); a[on+i]=1; a[oz+i]=-U; add(a,-np.inf,0)
    for j,(x,y) in enumerate(T):
        for d in {x,y}:
            a=row(); a[oy+j]=1; a[oz+di[d]]=-1; add(a,-np.inf,0)
    # root choice among core classes
    a=row()
    for i in core: a[orr+i]=1
    add(a,1,1)
    for i in range(nD):
        a=row(); a[orr+i]=1; a[oz+i]=-1; add(a,-np.inf,0)
        if i not in core: a=row(); a[orr+i]=1; add(a,0,0)
    # super-source arcs s->d, capacity nD*r_d
    for i in range(nD):
        a=row(); a[os_+i]=1; a[orr+i]=-nD; add(a,-np.inf,0)
        if i not in core: a=row(); a[os_+i]=1; add(a,0,0)
    for k,(j,x,y) in enumerate(arcs):
        a=row(); a[of+k]=1; a[oy+j]=-nD; add(a,-np.inf,0)
    for i in core:
        d=degs[i]; a=row()
        for k,(j,x,y) in enumerate(arcs):
            if y==d: a[of+k]+=1
            if x==d: a[of+k]-=1
        a[os_+i]+=1; a[oz+i]-=1; add(a,0,0)   # inflow - outflow = 1 if used
    a=row()
    for i in core: a[os_+i]=1; a[oz+i]-=1
    add(a,0,0)  # total supply = number of used core classes
    tot=row(); tot[on:on+nD]=1
    for j in range(nT): tot[om+j]-=1
    if mode=='tree': add(tot,1,1)
    else:
        add(tot,-np.inf,1)
        if 1 in di: a=row(); a[on+di[1]]=1; add(a,1,np.inf)
    a=row(); a[on:on+nD]=1; add(a,2,maxn)
    c=np.zeros(N); c[on:on+nD]=1
    integ=np.zeros(N); integ[:of]=1
    lb=np.zeros(N); ub=np.full(N,np.inf); ub[oy:of]=1
    res=milp(c,constraints=LinearConstraint(np.array(rows),lo,hi),integrality=integ,bounds=Bounds(lb,ub),options={'time_limit':timelimit,'disp':False})
    if res.x is None: return None,res
    x=np.round(res.x).astype(int)
    return ({T[j]:int(x[om+j]) for j in range(nT) if x[om+j]>0},{degs[i]:int(x[on+i]) for i in range(nD) if x[on+i]>0}),res
if __name__=='__main__':
    D=int(sys.argv[1]); which=sys.argv[2]; mode=sys.argv[3]; tl=int(sys.argv[4]) if len(sys.argv)>4 else 600
    A,B={'gaabc':(GA,ABC),'abcabs':(ABC,ABS)}[which]
    ex=((2,2),) if mode=='conn' else ()
    sol,res=solve(D,A,B,mode=mode,timelimit=tl,extra_types=ex)
    print(which,mode,'D',D,res.status,res.message)
    if sol: m,nn=sol; print('m',m); print('n',nn,'total',sum(nn.values()),'edges',sum(m.values()))
