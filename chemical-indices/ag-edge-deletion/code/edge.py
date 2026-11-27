# Exact search: GA(G)=GA(G-e) or AG(G)=AG(G-e). For e=uv with deg u=a, deg v=b, the change depends only on
# a, b and the degrees of the other neighbours of u and v (common neighbours count on both sides).
import sys, math, numpy as np
from fractions import Fraction as Fr
from scipy.optimize import milp, LinearConstraint, Bounds
sys.path.insert(0,'/home/user/ci/eq')
from lp import sqf
def GA(x,y):
    s,r=sqf(x*y); return {r:Fr(2*s,x+y)}
def AG(x,y):
    s,r=sqf(x*y); return {r:Fr(x+y,2*s*r)}   # (x+y)/(2 s sqrt r) = (x+y)/(2 s r) sqrt r
def add(v,w,k=1):
    for r,c in w.items(): v[r]=v.get(r,0)+k*c
    return v
def search(F, A, Dm, which):
    found=[]
    for a in range(1,A+1):
        for b in range(max(a,2),A+1):
            const=F(a,b)
            cols=[]; 
            if a>=2:
                for d in range(1,Dm+1): cols.append(('u',d,add(add({},F(a,d)),F(a-1,d),-1)))
            for d in range(1,Dm+1): cols.append(('v',d,add(add({},F(b,d)),F(b-1,d),-1)))
            rads=sorted({r for _,_,v in cols for r in v}|set(const))
            if any(all(v.get(r,0)==0 for _,_,v in cols) and const.get(r,0)!=0 for r in rads): continue
            Arows=[];lo=[];hi=[]
            for r in rads:
                co=[Fr(v.get(r,0)) for _,_,v in cols]; k=Fr(const.get(r,0))
                L=1
                for c in co+[k]: L=L*c.denominator//math.gcd(L,c.denominator)
                row=[float(c*L) for c in co]
                Arows.append(row); lo.append(-float(k*L)); hi.append(-float(k*L))
            Arows.append([1.0 if s=='u' else 0.0 for s,_,_ in cols]); lo.append(a-1); hi.append(a-1)
            Arows.append([1.0 if s=='v' else 0.0 for s,_,_ in cols]); lo.append(b-1); hi.append(b-1)
            res=milp(np.zeros(len(cols)),constraints=LinearConstraint(np.array(Arows),lo,hi),integrality=np.ones(len(cols)),bounds=Bounds(0,np.inf),options={'time_limit':60})
            if res.x is not None:
                x=np.round(res.x).astype(int)
                sol={(s,d):int(x[j]) for j,(s,d,_) in enumerate(cols) if x[j]>0}
                # exact check
                tot=add({},const)
                for j,(s,d,v) in enumerate(cols):
                    if x[j]: add(tot,v,int(x[j]))
                ok=all(c==0 for c in tot.values())
                found.append((a,b,sol,ok)); print(which,'a',a,'b',b,'sol',sol,'exact',ok,flush=True)
    return found
if __name__=='__main__':
    which=sys.argv[1]; A=int(sys.argv[2]); Dm=int(sys.argv[3])
    F={'GA':GA,'AG':AG}[which]
    f=search(F,A,Dm,which); print(which,'done',len(f))
