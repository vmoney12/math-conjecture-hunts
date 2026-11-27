"""emc_anytime_cpsat.py with a case split that removes both extremal families.

For a shifted G in C([m],k) (the reduced problem):
  case 1: no member contains m.  Then no member of F reaches m, F is inside C([m-1],k), |F| <= C(m-1,k).
  case 2: no member has smallest element >= s+1.  Then every member of F meets [s] (truncation keeps the
          smallest element), so |F| <= C(n,k) - C(n-s,k).
  case 3: both A = {1,...,k-1,m} and B = {s+1,...,s+k} are in G.  By shiftedness these are the least sets
          with the property, so cases 1-3 cover everything.
Cases 1 and 2 are bounded by m_k(n,s) directly.  This program proves the bound in case 3: the same lazy
model with x[A] = x[B] = 1.  The run ends with a proof when a CP-SAT bound <= m_k(n,s) is reached
(the model is a relaxation of case 3, so its upper bound bounds case 3).
Pool: cuts_min_k{k}_s{s}.npy in cwd (valid for all cases; shared with the other loops).
Usage: emc_split_cpsat.py k s n [workers] [wall_seconds] [batch] [round_seconds]"""
import sys, os, time, json, random, itertools as it
from math import comb
import numpy as np
from ortools.sat.python import cp_model
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from emc_lazy import mask
from fastpm2 import find_pms, lower


k, s, n = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
workers = int(sys.argv[4]) if len(sys.argv) > 4 else 3
wall = float(sys.argv[5]) if len(sys.argv) > 5 else 840
batch = int(sys.argv[6]) if len(sys.argv) > 6 else 5000
rsec = float(sys.argv[7]) if len(sys.argv) > 7 else 300
T0 = time.time(); m = (s+1)*k
sets = list(it.combinations(range(1, m+1), k)); N = len(sets)
masks = [mask(B) for B in sets]; midx = {M: i for i, M in enumerate(masks)}

def weight(B):
    for j in range(1, k+1):
        if B[j-1] == m-k+j: return comb(n-(m-k+j)+1, k-j+1)
    return 1
w = [weight(B) for B in sets]
conj = max(comb(m-1, k), comb(n, k)-comb(n-s, k))
md = cp_model.CpModel(); x = [md.NewBoolVar(f"x{i}") for i in range(N)]
for B in sets:
    Bs = set(B)
    for b in B:
        if b > 1 and (b-1) not in Bs:
            md.AddImplication(x[midx[mask(B)]], x[midx[mask(tuple(sorted(Bs - {b} | {b-1})))]])
pf = f"cuts_min_k{k}_s{s}.npy"
pool = [tuple(int(v) for v in r) for r in np.load(pf)] if os.path.exists(pf) else []
seen = set(tuple(sorted(r)) for r in pool)
for P in pool: md.AddBoolOr([x[midx[M]].Not() for M in P])
A_ = tuple(range(1, k)) + (m,); B_ = tuple(range(s+1, s+k+1))
md.Add(x[midx[mask(A_)]] == 1); md.Add(x[midx[mask(B_)]] == 1)
md.Maximize(sum(w[i]*x[i] for i in range(N)))
# objective in C(n,k) - (weight of sets left out) form: total weight of all sets is C(n,k)
assert sum(w) == comb(n, k)
print(f"split k={k} s={s} n={n} conj={conj} forced {A_} {B_} loaded {len(pool)} cuts", flush=True)
rng = random.Random(7)
class CB(cp_model.CpSolverSolutionCallback):
    def __init__(s_):
        super().__init__(); s_.new = []; s_.cex = None; s_.nsol = 0; s_.t = time.time()
    def on_solution_callback(s_):
        val = int(round(s_.ObjectiveValue())); s_.nsol += 1
        if val <= conj: return
        chosen = [masks[i] for i in range(N) if s_.BooleanValue(x[i])]
        found = find_pms(chosen, m, k, s+1, 400, rng)
        if not found:
            s_.cex = (val, chosen); s_.StopSearch(); return
        for P in found:
            key = tuple(sorted(lower(P, m, k)))
            if key not in seen:
                seen.add(key); s_.new.append(key)
        if len(s_.new) >= batch or time.time() - s_.t > rsec: s_.StopSearch()
rounds = 0; status = "OPEN"
while True:
    if time.time() - T0 > wall: status = "WALL"; break
    rounds += 1
    sv = cp_model.CpSolver(); sv.parameters.num_workers = workers
    sv.parameters.max_time_in_seconds = max(30.0, min(rsec + 60, wall - (time.time() - T0)))
    cb = CB(); st = sv.StatusName(sv.Solve(md, cb))
    best, bound = int(round(sv.ObjectiveValue())), int(round(sv.BestObjectiveBound()))
    if cb.cex:
        np.save(f"cex_split_k{k}_s{s}_n{n}.npy", np.array(cb.cex[1], dtype=np.int64))
        status = "CANDIDATE"; print(f"  round {rounds}: solution value {cb.cex[0]} > {conj} with no partition, saved", flush=True); break
    for key in cb.new: pool.append(key); md.AddBoolOr([x[midx[M]].Not() for M in key])
    np.save(pf, np.array(pool, dtype=np.int64))
    print(f"  round {rounds}: status {st}, best {best}, bound {bound} (conj {conj}), solutions {cb.nsol}, new cuts {len(cb.new)}, pool {len(pool)}, t={time.time()-T0:.0f}s", flush=True)
    if st in ("OPTIMAL", "FEASIBLE", "INFEASIBLE") and (st == "INFEASIBLE" or bound <= conj):
        status = "PROVED"; break
rec = dict(k=k, s=s, n=n, status=status, conj=conj, rounds=rounds, cuts=len(pool), time=round(time.time()-T0, 1))
print(json.dumps(rec), flush=True)
open(f"split_k{k}_s{s}.json", "a").write(json.dumps(rec) + "\n")
