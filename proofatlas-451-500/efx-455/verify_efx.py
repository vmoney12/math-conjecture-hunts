#!/usr/bin/env python3
"""Independent brute-force EFX check with exact rational arithmetic.
Usage: verify_efx.py matrix.txt   (rows = agents, columns = goods, entries are decimals or fractions)
Reports whether some complete allocation is EFX:
  for all i != j with X_j nonempty and all g in X_j:  v_i(X_i) >= v_i(X_j) - v_i(g).
"""
import sys, itertools
from fractions import Fraction
rows=[[Fraction(x) for x in line.split()] for line in open(sys.argv[1]) if line.strip()]
n=len(rows); m=len(rows[0])
best=None
count=0
for assign in itertools.product(range(n), repeat=m):
    bundles=[[g for g in range(m) if assign[g]==a] for a in range(n)]
    ok=True; worst=None
    for i in range(n):
        own=sum(rows[i][g] for g in bundles[i])
        for j in range(n):
            if i==j or not bundles[j]: continue
            other=sum(rows[i][g] for g in bundles[j]); mn=min(rows[i][g] for g in bundles[j])
            d=other-mn-own
            if worst is None or d>worst: worst=d
    if worst is None or worst<=0:
        count+=1
        if count==1: print("EFX allocation found:", assign, "max violation", worst)
    if best is None or (worst is not None and worst<best): best=worst
print("agents",n,"goods",m,"EFX allocations:",count,"min over allocations of max violation:",best, float(best))
