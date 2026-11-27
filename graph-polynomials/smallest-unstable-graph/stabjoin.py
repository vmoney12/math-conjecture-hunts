import numpy as np
P=[]
for line in open('../data/indep_distinct_le10.txt'):
    t=list(map(int,line.split())); P.append((t[0],t[1:]))
best=[]
for h,c in P:
    for m in range(1,25-h):
        q=list(c)+[0]*max(0,2-len(c)); q[1]+=m
        r=np.roots(q[::-1]); mr=r.real.max()
        best.append((mr,h+m,m,h,c))
best.sort(reverse=True)
for b in best[:10]: print("maxRe=%.5f order=%d m=%d |H|=%d I(H)=%s"%b)
