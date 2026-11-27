import sys, numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
gfile, cfile = sys.argv[1], sys.argv[2]
L = open(gfile).read().split('\n'); n = int(L[0]); adj = [list(map(int, L[1+i].split())) for i in range(n)]
need = {13: 7, 14: 5, 15: 3, 16: 1}
rows = []
for line in open(cfile):
    C = list(map(int, line.split()))[1:]; Lc = len(C)
    r = []
    for i, v in enumerate(C):
        nb = (C[i-1], C[(i+1) % Lc]); j = [jj for jj in range(3) if adj[v][jj] not in nb][0]
        r.append(3*v + j)
    rows.append((r, need[Lc]))
# maximize slack t: sum x >= need + t ... feasibility: minimize 0 with A_ub x <= b_ub  (-sum x <= -need)
A = lil_matrix((len(rows), 3*n + 1)); b = np.zeros(len(rows))
for i, (r, k) in enumerate(rows):
    for c in r: A[i, c] -= 1
    A[i, 3*n] = 1   # + t  (maximize t)
    b[i] = -k
Aeq = lil_matrix((n, 3*n + 1)); beq = np.ones(n)
for v in range(n):
    for j in range(3): Aeq[v, 3*v + j] = 1
c = np.zeros(3*n + 1); c[-1] = -1
bounds = [(0, 1)] * (3*n) + [(None, 10)]
res = linprog(c, A_ub=A.tocsr(), b_ub=b, A_eq=Aeq.tocsr(), b_eq=beq, bounds=bounds, method='highs')
print(gfile, res.status, "max min-slack t =", -res.fun if res.status == 0 else None)
