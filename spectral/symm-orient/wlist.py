import sys, itertools
from fractions import Fraction as F
k=int(sys.argv[1]); vals=list(map(int,sys.argv[2].split(','))); thr=F(31,36)
from itertools import combinations
for w in itertools.product(vals,repeat=k):
    if min(w)!=1 and 1 in vals: pass
    n=sum(w); d=1-F(sum(x*x for x in w),n*n)
    if d<=thr: continue
    from math import gcd
    g=0
    for x in w: g=gcd(g,x)
    if g!=1: continue
    if len(set(w))==1: continue
    e3=sum(a*b*c for a,b,c in combinations(w,3))
    if e3%3: continue
    print(' '.join(map(str,w)))
