import sys
from ortools.sat.python import cp_model
cf, k, tl = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
workers = int(sys.argv[4]) if len(sys.argv)>4 else 4
cons=[list(map(int,l.split())) for l in open(cf)]
nv=max(max(c[1:]) for c in cons)//3+1
m=cp_model.CpModel()
x=[[m.NewBoolVar(f"x{o}_{i}") for i in range(3)] for o in range(nv)]
for o in range(nv): m.AddExactlyOne(x[o])
from collections import Counter
need=Counter()
for c in cons:
    L=c[0]; r=2**(k-1)-2*L+1
    if r<=0: continue
    need[L]+=1
    lits=Counter(c[1:])
    m.Add(sum(cnt*x[v//3][v%3] for v,cnt in lits.items())>=r)
print("vars",nv,"constraints",dict(need),flush=True)
s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=workers
st=s.Solve(m); print(s.StatusName(st), s.WallTime(), flush=True)
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    sol=[next(i for i in range(3) if s.Value(x[o][i])) for o in range(nv)]
    open(cf+".sol","w").write(" ".join(map(str,sol))+"\n")
    # recheck
    bad=0
    for c in cons:
        L=c[0]; r=2**(k-1)-2*L+1
        off=sum(1 for v in c[1:] if sol[v//3]==v%3)
        if off<r: bad+=1
    print("recheck violations", bad)
