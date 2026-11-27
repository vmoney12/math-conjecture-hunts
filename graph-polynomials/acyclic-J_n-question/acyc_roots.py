import sys, numpy as np
# stdin: "g6[ flags] | a0 a1 ..." from ./acyclic all ; report graphs with smallest real root, largest modulus, and any root with positive real part
cache={}
cnt=0
for line in sys.stdin:
    g,_,c=line.partition(' | '); key=c.strip(); g=g.split()[0]; cnt+=1
    if key in cache:
        if len(cache[key][3])<4: cache[key][3].append(g)
        continue
    co=[int(t) for t in key.split()]
    r=np.roots(co[::-1]) if len(co)>1 else np.array([])
    reals=[z.real for z in r if abs(z.imag)<1e-9]
    minreal=min(reals) if reals else None
    mm=max(abs(r)) if len(r) else 0
    maxre=max(z.real for z in r) if len(r) else -1e9
    cache[key]=[minreal,mm,maxre,[g]]
print("graphs",cnt,"distinct A",len(cache))
items=list(cache.items())
rr=[(v[0],k,v[3]) for k,v in items if v[0] is not None]; rr.sort()
print("smallest real roots:")
for x in rr[:5]: print(" %.10f | %s | %s"%(x[0],x[1],' '.join(x[2])))
mm=sorted(((v[1],k,v[3]) for k,v in items), reverse=True)
print("largest moduli:")
for x in mm[:3]: print(" %.10f | %s | %s"%(x[0],x[1],' '.join(x[2])))
mr=sorted(((v[2],k,v[3]) for k,v in items), reverse=True)
print("largest real parts:")
for x in mr[:3]: print(" %.10f | %s | %s"%(x[0],x[1],' '.join(x[2])))
