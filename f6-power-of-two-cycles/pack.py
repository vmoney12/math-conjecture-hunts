# Fixed orientation (all H15 to start), choose which vertices to downgrade to H7 (keeping the special
# attachment on the same base edge), maximizing the number of downgrades, s.t. every base cycle of
# length <= 21 keeps min expanded length >= 65.  Also allow re-choosing H7's special edge.
import sys, time
from ortools.sat.python import cp_model
gfile, cfile, ofile, tl = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
mode = sys.argv[5] if len(sys.argv) > 5 else 'fixed'
L = open(gfile).read().split('\n'); n = int(L[0]); adj = [list(map(int, L[1+i].split())) for i in range(n)]
ori = list(map(int, open(ofile).read().split()))
mn = [(3, 5), (2, 3)]  # (special used, not used) min path lengths for H15, H7
M = cp_model.CpModel()
if mode == 'fixed':
    y = [M.NewBoolVar(f"y{v}") for v in range(n)]
else:
    x = [[M.NewBoolVar(f"x{v}_{c}") for c in range(6)] for v in range(n)]
    for v in range(n): M.AddExactlyOne(x[v])
cnt = 0; slacks = []
for line in open(cfile):
    C = list(map(int, line.split()))[1:]; l = len(C)
    if 3*l >= 65: continue
    base = l; terms = []
    for i, v in enumerate(C):
        js = (adj[v].index(C[i-1]), adj[v].index(C[(i+1) % l]))
        if mode == 'fixed':
            u = ori[v] in js
            base += mn[0][0] if u else mn[0][1]
            red = (mn[0][0]-mn[1][0]) if u else (mn[0][1]-mn[1][1])
            terms.append(red * y[v])
        else:
            for t in range(2):
                for j in range(3):
                    terms.append((mn[t][0] if j in js else mn[t][1]) * x[v][3*t+j])
    if mode == 'fixed':
        slacks.append(base - 65)
        assert base >= 65, (line, base)
        M.Add(sum(terms) <= base - 65)
    else:
        M.Add(sum(terms) >= 65 - l)
    cnt += 1
if mode == 'fixed':
    from collections import Counter
    print("cycles", cnt, "slack histogram", sorted(Counter(slacks).items())[:12])
    M.Maximize(sum(y))
else:
    for v in range(n):
        M.AddHint(x[v][ori[v]], 1)
        for c in range(6):
            if c != ori[v]: M.AddHint(x[v][c], 0)
    M.Minimize(sum((15 if c < 3 else 7) * x[v][c] for v in range(n) for c in range(6)))
S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = int(__import__("os").environ.get("W","4"))
S.parameters.log_search_progress = False
class CB(cp_model.CpSolverSolutionCallback):
    def __init__(s): super().__init__(); s.best = None
    def on_solution_callback(s):
        if mode == 'fixed': return
        ch = [next(c for c in range(6) if s.Value(x[v][c])) for v in range(n)]
        tot = sum(15 if c < 3 else 7 for c in ch)
        print("improved", tot, round(time.time()-t0,1), flush=True)
        open(__import__("os").environ.get("OUT","mix_joint_best.ch"), "w").write(" ".join(map(str, ch)) + "\n")
t0 = time.time(); st = S.Solve(M, CB())
print(mode, S.StatusName(st), "obj", S.ObjectiveValue(), "bound", S.BestObjectiveBound(), "t", round(time.time()-t0, 1))
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    if mode == 'fixed':
        ch = [ori[v] + (3 if S.Value(y[v]) else 0) for v in range(n)]
    else:
        ch = [next(c for c in range(6) if S.Value(x[v][c])) for v in range(n)]
    tot = sum(15 if c < 3 else 7 for c in ch)
    print("H15", sum(c < 3 for c in ch), "H7", sum(c >= 3 for c in ch), "total vertices", tot)
    open(f"mix_{mode}_{tot}.ch", 'w').write(" ".join(map(str, ch)) + "\n")
