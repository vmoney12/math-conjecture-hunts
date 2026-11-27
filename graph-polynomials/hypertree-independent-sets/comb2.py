import sys, flint
from comb import run
l=int(sys.argv[1]); nmax=int(sys.argv[2]); step=int(sys.argv[3]) if len(sys.argv)>3 else 1
nonuni=[]; nonlc=[]; worst=(9,None)
for n,p in run(l,nmax):
    if n%step and n!=nmax: continue
    c=[int(x) for x in p.coeffs()]; d=len(c)-1; pk=c.index(max(c))
    if not (all(c[i]<=c[i+1] for i in range(pk)) and all(c[i]>=c[i+1] for i in range(pk,d))): nonuni.append(n)
    for k in range(1,d):
        a=c[k]*c[k]; b=c[k-1]*c[k+1]
        if a<b: nonlc.append((n,k))
        r=(a*10**18//b)/1e18
        if r<worst[0]: worst=(r,(n,k,d))
print(f"l={l} n<= {nmax} (every {step}): non-unimodal {nonuni[:5]} non-LC {nonlc[:5]} min LC ratio {worst[0]:.12f} at (n,k,deg)={worst[1]}",flush=True)
