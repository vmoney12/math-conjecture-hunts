# Interval evaluator against exact high-precision sums on mid-size graphs (path up to 2*10^5 vertices,
# modules up to 10^6 vertices), at eps=1e-3 so that the long sums are bounded piecewise as in the big case.
import random, mpmath as mp
from gen import exact
from verify import H_iv
random.seed(7); mp.mp.dps=60; bad=0; tot=0
for trial in range(8):
    M=random.randint(50000,200000); p=random.randint(1,M-1)
    mods=[(('KC',random.randint(10**5,10**6)),0),(('MP',random.randint(20,400),random.randint(1,3000)),p)]
    c,N=exact(M,mods)
    for a in ['0.21','0.58','0.9']:
        he=mp.fsum(v*mp.power(b,mp.mpf(a)) for b,v in c.items())
        hi,_=H_iv(mp.mpf(a),M,mods,eps=1e-3); ok=hi.a<=he<=hi.b; tot+=1; bad+=(not ok)
        w=float((mp.mpf(hi.b)-mp.mpf(hi.a))/abs(he))
        print('M=%d mods=%s alpha=%s exact=%s interval width/|h|=%.1e %s'%(M,mods,a,mp.nstr(he,10),w,'contains exact' if ok else 'FAIL'),flush=True)
print('contained',tot-bad,'of',tot)
