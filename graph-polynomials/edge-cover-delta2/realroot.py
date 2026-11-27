# exact real-rootedness: reads edgecover lines, strips x^lo, uses sympy Sturm count of real roots (with multiplicity via sqf)
import sys
from sympy import Poly, symbols, sqf_list
x=symbols('x')
cnt=0; rr=0
for line in sys.stdin:
    if ' | ' not in line: continue
    head,co=line.rsplit(' | ',1); e=[int(t) for t in co.split()]
    lo=next(i for i,c in enumerate(e) if c)
    a=e[lo:]; deg=len(a)-1; cnt+=1
    if deg==0: continue
    P=Poly(list(reversed(a)),x)
    # count real roots with multiplicity
    _,facs=sqf_list(P)
    nreal=sum(Poly(f,x).count_roots()*m for f,m in facs)
    if nreal==deg:
        rr+=1; print('REALROOTED',head,'|',' '.join(map(str,e)),flush=True)
print('checked',cnt,'realrooted',rr,file=sys.stderr)
