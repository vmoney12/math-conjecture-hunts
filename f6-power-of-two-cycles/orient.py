import sys, time
from pysat.formula import CNF, IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver
gfile, cfile = sys.argv[1], sys.argv[2]
solver_name = sys.argv[3] if len(sys.argv) > 3 else 'cd19'
L = open(gfile).read().split('\n'); n = int(L[0]); adj = [list(map(int, L[1+i].split())) for i in range(n)]
cycles = [list(map(int, l.split()))[1:] for l in open(cfile) if l.strip()]
need = {11: 11, 12: 9, 13: 7, 14: 5, 15: 3, 16: 1}
# off index at each vertex of each cycle
def offidx(C):
    res = []
    m = len(C)
    for i, v in enumerate(C):
        a, b = C[i-1], C[(i+1) % m]
        js = [j for j in range(3) if adj[v][j] not in (a, b)]
        assert len(js) == 1, (v, adj[v], a, b)
        res.append((v, js[0]))
    return res
cyc = [(len(C), offidx(C)) for C in cycles if len(C) <= 16]
# Lemma 5.2 check
from collections import defaultdict
for l in sorted({c[0] for c in cyc}):
    cnt = defaultdict(int)  # (v, edge j) -> number of l-cycles containing that edge at v
    N = 0
    for ll, offs in cyc:
        if ll != l: continue
        N += 1
        for v, j in offs:
            for jj in range(3):
                if jj != j: cnt[(v, jj)] += 1
    s = sum(min(cnt[(v, j)] for j in range(3)) for v in range(n))
    print(f"l={l}: N={N}, sum c_min={s}, (3l-33)N={(3*l-33)*N}, obstruction={'YES' if s > (3*l-33)*N else 'no'}")
pool = IDPool(); x = lambda v, j: pool.id(('x', v, j))
cnf = CNF()
for v in range(n):
    lits = [x(v, j) for j in range(3)]
    cnf.extend(CardEnc.equals(lits=lits, bound=1, vpool=pool, encoding=EncType.pairwise).clauses)
for l, offs in cyc:
    k = need[l]
    lits = [x(v, j) for v, j in offs]
    if k == 1: cnf.append(lits)
    else: cnf.extend(CardEnc.atleast(lits=lits, bound=k, vpool=pool, encoding=EncType.seqcounter).clauses)
print("vars", pool.top, "clauses", len(cnf.clauses)); sys.stdout.flush()
t = time.time()
with Solver(name=solver_name, bootstrap_with=cnf.clauses) as S:
    ok = S.solve()
    print("SAT" if ok else "UNSAT", "in %.1fs" % (time.time() - t))
    if ok:
        model = set(l for l in S.get_model() if l > 0)
        u = [next(j for j in range(3) if x(v, j) in model) for v in range(n)]
        open(gfile + '.orient', 'w').write(' '.join(map(str, u)) + '\n')
