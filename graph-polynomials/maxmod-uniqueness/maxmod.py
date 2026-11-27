import sys, numpy as np
# stdin lines: g6 | i0 i1 ... ; report max modulus of roots and graphs attaining it (within tol), plus top distinct values
tol=1e-7
cache={}; best=[]  # list of (mm, poly)
cnt=0
for line in sys.stdin:
    g,_,c=line.partition(' | '); key=c.strip()
    cnt+=1
    if key in cache: cache[key][1].append(g.strip()) if len(cache[key][1])<5 else None; continue
    co=[int(t) for t in key.split()]
    mm=float(max(abs(np.roots(co[::-1])))) if len(co)>1 else 0.0
    cache[key]=[mm,[g.strip()]]
vals=sorted(cache.items(), key=lambda kv:-kv[1][0])
print("graphs",cnt,"distinct I",len(cache))
for key,(mm,gs) in vals[:8]:
    print(f"{mm:.10f} | {key} | {' '.join(gs)}")
