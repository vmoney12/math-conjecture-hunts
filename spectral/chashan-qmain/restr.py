# q = t^2+1. Degrees restricted to p+E (V+) and e+E (V-) with p=t^2+1, e=t^2+t+1, E a small offset set, plus optional leaves.
# Enumerate types, prune, test LP feasibility, then find an integer solution with the fewest types (MILP with indicators).
import sys, itertools, numpy as np
from scipy.optimize import linprog, milp, LinearConstraint, Bounds
def run(t,E,leaves=True,maxtypes_tl=120,verbose=True):
    q=t*t+1; a=t*t+t+q+2; b=t+2*q; p=t*t+1; e=t*t+t+1
    sval=lambda sig,d: -d*d+a*d-((b-t)//2 if sig==1 else (b+t)//2)
    Dset={1:sorted({p+x for x in E if p+x>=1}|({1} if leaves else set())), -1:sorted({e+x for x in E if e+x>=1}|({1} if leaves else set()))}
    def ms(total,k,allowed):
        allowed=sorted(allowed)
        def rec(k,total,lo):
            if k==0:
                if total==0: yield ()
                return
            for x in allowed:
                if x<lo: continue
                if x*k>total: break
                yield from ((x,)+r for r in rec(k-1,total-x,x))
        yield from rec(k,total,allowed[0])
    T={(sig,d,m) for sig in (1,-1) for d in Dset[sig] for m in ms(sval(sig,d),d,Dset[-sig])}
    changed=True
    while changed:
        changed=False; have={}
        for (s,d,m) in T:
            for x in set(m): have.setdefault((s,d),set()).add(x)
        for ty in list(T):
            s,d,m=ty
            if any(d not in have.get((-s,x),()) for x in set(m)): T.discard(ty); changed=True
    T=sorted(T)
    if not T: return None
    Dp=sorted({d for s,d,_ in T if s==1}); Dm=sorted({d for s,d,_ in T if s==-1})
    rows=[]
    for dp in Dp:
        for dm in Dm:
            r=[0]*len(T)
            for i,(s,d,m) in enumerate(T):
                if s==1 and d==dp: r[i]+=m.count(dm)
                if s==-1 and d==dm: r[i]-=m.count(dp)
            if any(r): rows.append(r)
    c=[1 if ((s==1 and d!=p) or (s==-1 and d!=e)) else 0 for s,d,_ in T]
    if not sum(c): return None
    A=np.array(rows,float) if rows else np.zeros((0,len(T)))
    res=linprog(np.zeros(len(T)),A_ub=-np.array([c],float),b_ub=[-1],A_eq=A if rows else None,b_eq=np.zeros(len(rows)) if rows else None,bounds=[(0,None)]*len(T),method="highs")
    if verbose: print(f"t={t} E={E} leaves={leaves}: types {len(T)}, LP {'feasible' if res.status==0 else 'infeasible'}",flush=True)
    if res.status: return None
    n=len(T); U=10**4
    Aall=np.zeros((len(rows)+1+n,2*n)); lo=[];hi=[]
    for k,r in enumerate(rows): Aall[k,:n]=r; lo.append(0);hi.append(0)
    Aall[len(rows),:n]=c; lo.append(1);hi.append(np.inf)
    for i in range(n): Aall[len(rows)+1+i,i]=1; Aall[len(rows)+1+i,n+i]=-U; lo.append(-np.inf);hi.append(0)
    cost=np.concatenate([np.full(n,1e-4),np.ones(n)])
    m=milp(c=cost,constraints=LinearConstraint(Aall,lo,hi),integrality=np.ones(2*n),bounds=Bounds(np.zeros(2*n),np.concatenate([np.full(n,U),np.ones(n)])),options={"time_limit":maxtypes_tl})
    if m.x is None: print("  no integer solution found in time"); return T
    sol={T[i]:int(round(m.x[i])) for i in range(n) if round(m.x[i])}
    print(f"  fewest-types solution: {len(sol)} types, {sum(sol.values())} vertices (status {m.status})")
    for ty,k in sorted(sol.items()): print("    ",ty,k)
    return sol
if __name__=="__main__":
    t=int(sys.argv[1]); E=tuple(int(x) for x in sys.argv[2].split(",")); leaves=sys.argv[3]=="1" if len(sys.argv)>3 else True
    run(t,E,leaves)
