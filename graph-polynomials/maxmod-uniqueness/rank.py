import sys, numpy as np
rows=[]
for line in open(sys.argv[1]):
    p,c,e=line.split(); co=[int(t) for t in p.split(',')]
    mm=max(abs(np.roots(co[::-1]))) if len(co)>1 else 0
    rows.append((mm,p,int(c),int(e)))
rows.sort(reverse=True)
for r in rows[:3]: print("%.10f poly %s labeled-count %d example-mask %d"%r)
