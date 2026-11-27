import itertools, sys
from pairfam import A_poly, minreal
k=int(sys.argv[1]); n=2*k+4; B=n*n/2+5*n/2-17
Tset=[T for r in (2,3,4) for T in itertools.combinations(range(4),r)]
pairs=list(itertools.combinations(range(4),2))
# EX up to iso: canonical by brute force
seen=set(); EXs=[]
for m in range(64):
    E=[pairs[i] for i in range(6) if m>>i&1]
    can=min(tuple(sorted(tuple(sorted((p[a],p[b]))) for a,b in E)) for p in itertools.permutations(range(4)))
    if can not in seen: seen.add(can); EXs.append(E)
best=[]
for E in EXs:
    for Ts in itertools.combinations_with_replacement(Tset,k):
        a=A_poly(E,list(Ts)); r=minreal(a)
        best.append((r,a,E,Ts))
best.sort(key=lambda t:t[0])
print(f"k={k} n={n} J_n root > -{B}")
for r,a,E,Ts in best[:3]: print(" %.3f"%r, a, E, Ts)
