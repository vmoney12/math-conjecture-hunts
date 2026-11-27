# Minimise tree-realisation size n = 2 + sum of neighbour degrees, subject to AG(G)=AG(G-e) exactly.
import sys, math, numpy as np
from fractions import Fraction as Fr
from scipy.optimize import milp, LinearConstraint, Bounds
sys.path.insert(0,'/home/user/ci/eq')
from edge import GA, AG, add
def run(F,a,b,Dm,tl=60,obj='n'):
    const=F(a,b); cols=[]
    if a>=2:
        for d in range(1,Dm+1): cols.append(('u',d,{k:v for k,v in add(add({},F(a,d)),F(a-1,d),-1).items() if v!=0}))
    for d in range(1,Dm+1): cols.append(('v',d,{k:v for k,v in add(add({},F(b,d)),F(b-1,d),-1).items() if v!=0}))
    alive=set(range(len(cols)))
    while True:
        pos={};neg={}
        for r,c in const.items(): (pos if c>0 else neg).setdefault(r,set()).add(-1)
        for j in alive:
            for r,c in cols[j][2].items(): (pos if c>0 else neg).setdefault(r,set()).add(j)
        for r,c in const.items():
            if not (neg if c>0 else pos).get(r): return None
        kill={j for j in alive for r,c in cols[j][2].items() if not (neg if c>0 else pos).get(r)}
        if not kill: break
        alive-=kill
    al=sorted(alive)
    if not al: return None
    rads=sorted({r for j in al for r in cols[j][2]}|set(const))
    A=[];lo=[];hi=[]
    for r in rads:
        co=[Fr(cols[j][2].get(r,0)) for j in al]; k=Fr(const.get(r,0)); L=1
        for c in co+[k]: L=L*c.denominator//math.gcd(L,c.denominator)
        A.append([float(c*L) for c in co]); lo.append(-float(k*L)); hi.append(-float(k*L))
    A.append([1.0 if cols[j][0]=='u' else 0.0 for j in al]); lo.append(a-1); hi.append(a-1)
    A.append([1.0 if cols[j][0]=='v' else 0.0 for j in al]); lo.append(b-1); hi.append(b-1)
    c=np.array([float(cols[j][1]) for j in al])
    res=milp(c,constraints=LinearConstraint(np.array(A),lo,hi),integrality=np.ones(len(al)),bounds=Bounds(0,np.inf),options={'time_limit':tl})
    if res.x is None: return None
    x=np.round(res.x).astype(int); tot=add({},const); sol={}
    for i,j in enumerate(al):
        if x[i]: add(tot,cols[j][2],int(x[i])); sol[(cols[j][0],cols[j][1])]=int(x[i])
    ok=all(v==0 for v in tot.values())
    n=2+sum(d*k for (s,d),k in sol.items())
    return n,sol,ok,res.status
if __name__=='__main__':
    which=sys.argv[1]; A=int(sys.argv[2]); Dm=int(sys.argv[3]); F={'GA':GA,'AG':AG}[which]
    best=None
    for a in range(1,A+1):
        for b in range(max(a,2),A+1):
            r=run(F,a,b,Dm)
            if r:
                n,sol,ok,st=r; print(which,a,b,'n',n,'ok',ok,'status',st,sorted(sol.items()),flush=True)
                if ok and (best is None or n<best[0]): best=(n,a,b,sol)
    print('BEST',best)
