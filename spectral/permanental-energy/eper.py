import sys, numpy as np
# stdin: lines "g6 c_n ... c_0" ; print per-graph E_per, and the top few
res=[]
for line in sys.stdin:
    t=line.split(); g=t[0]; c=[int(x) for x in t[1:]]
    r=np.roots(np.array(c,dtype=float))
    res.append((float(np.abs(r).sum()),g))
res.sort(reverse=True)
for v,g in res[:int(sys.argv[1]) if len(sys.argv)>1 else 5]: print(f"{v:.9f} {g}")
