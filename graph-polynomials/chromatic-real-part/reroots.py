import sys, numpy as np
sys.path.insert(0,'.')
from screen import to_power
best={}
for line in open(sys.argv[1]):
    t=list(map(int,line.split())); n=t[0]; a=t[1:]
    p=to_power(n,a); r=np.roots(np.array(p[::-1],dtype=float))
    re=r.real.max(); mod=np.abs(r).max()
    nr=r[np.abs(r.imag)>1e-3]; renr=nr.real.max() if len(nr) else -1e9
    b=best.setdefault(n,[(-1e9,None),(-1e9,None),(-1e9,None)])
    for i,v in enumerate((re-(n-1), mod-(n-1), renr-(n-2.5))):
        if v>b[i][0]: b[i]=(v,a)
for n in sorted(best):
    b=best[n]
    print(f"n={n}: max(Re z)-(n-1) = {b[0][0]:+.3e}   max|z|-(n-1) = {b[1][0]:+.3e} {b[1][1]}   max Re(nonreal)-(n-5/2) = {b[2][0]:+.3e} {b[2][1]}")
