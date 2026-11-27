import sys, sympy as sp
from fractions import Fraction
x=sp.symbols('x')
def trim(c):
    c=list(c)
    while len(c)>1 and c[-1]==0: c.pop()
    return tuple(c)
def topkey(c):  # smaller = smaller for x -> infinity
    return (len(c),)+tuple(reversed(c))
def nonneg_on_pos(d):
    d=trim(d)
    if all(v>=0 for v in d): return True
    P=sp.Poly(list(reversed(d)),x)
    rts=[r for r in sp.Poly(P).real_roots() if r>0]
    pts=sorted(set(rts))
    # test sign at points between and beyond roots
    tests=[]
    if not pts: tests=[sp.Rational(1)]
    else:
        lo=sp.Rational(0)
        for r in pts:
            a=sp.nsimplify(r) if r.is_rational else None
            tests.append((lo+ (r if a is None else a))/2 if True else None)
            lo=r
        tests=[ (pts[0])/2 ]+[ (pts[i]+pts[i+1])/2 for i in range(len(pts)-1)]+[pts[-1]+1]
    for t in tests:
        if P.eval(t) < 0: return False
    return True
n=int(sys.argv[1]); fn=sys.argv[2]
by={}
for line in open(fn):
    a=list(map(int,line.split())); m=a[0]; c=trim(a[1:])
    by.setdefault(m,set()).add(c)
res=[]
for m in sorted(by):
    P=sorted(by[m]); L=min(P); T=min(P,key=topkey)
    if L!=T:
        res.append((m,'NO LEAST: bottom-min %s != top-min %s'%(L,T))); continue
    bad=[Q for Q in P if Q!=L and not nonneg_on_pos(tuple(q-l for q,l in zip(Q+(0,)*(len(L)-len(Q)) if len(Q)<len(L) else Q, L+(0,)*(len(Q)-len(L))))) ]
    res.append((m,'exists' if not bad else 'NO LEAST: candidate %s beaten somewhere by %s'%(L,bad[:2])))
fails=[(m,r) for m,r in res if r!='exists']
print('n=%d: %d sizes m, least-optimal exists for %d; fails at m='%(n,len(res),len(res)-len(fails)), [m for m,_ in fails])
for m,r in fails: print('  m=%d'%m, r)
