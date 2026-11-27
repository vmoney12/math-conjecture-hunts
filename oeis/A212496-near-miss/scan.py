import numpy as np, sys
from ev import S, g
K=int(sys.argv[1]); t0=float(sys.argv[2]); t1=float(sys.argv[3]); thr=float(sys.argv[4])
t=np.arange(t0,t1,1e-4)
s=S(t,K,False)
# local maxima above thr
idx=np.where((s[1:-1]>s[:-2])&(s[1:-1]>=s[2:])&(s[1:-1]>thr))[0]+1
best=sorted(idx,key=lambda i:-s[i])[:25]
print("K=%d range x in [e^%.1f, e^%.1f], max approx S = %.4f at x=%.4e"%(K,t0,t1,s.max(),np.exp(t[s.argmax()])))
for i in sorted(best): print("  x=%.6e  log10=%.3f  S~%.4f"%(np.exp(t[i]),t[i]/np.log(10),s[i]))
