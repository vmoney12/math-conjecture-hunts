# Oboudi Conj 1 (trees comparable) and Conj 2 (chains in (T_n, >=) have at most n-2 elements).
import sys, subprocess
from fractions import Fraction as Fr
from sympy import Poly, symbols, QQ, Rational, sqf_list
from cert import fail_cert
from indtree_lib import parse_g6, indpoly
x=symbols('x')
def P(c): return Poly(list(c)[::-1],x,domain=QQ)
def holds(G,H):
    """Exact: G >= H, i.e. I(H)-I(G) >= 0 on [xi(G),0]."""
    pG=P(G); D=P(H)-P(G)
    if D.is_zero: return True
    c=D.all_coeffs()[::-1]; lo=next(i for i,v in enumerate(c) if v!=0)
    if c[lo]*(-1)**lo<0: return False       # sign just left of 0
    (a,b),_=max(pG.intervals(),key=lambda t:(t[0][0],t[0][1]))
    a,b=Rational(a),Rational(b)
    _,fs=sqf_list(D.as_expr())
    for f,m in fs:
        f=Poly(f,x,domain=QQ)
        if m%2==0 or f.eval(0)==0: continue
        g=f.gcd(pG)
        shares = g.degree()>0 and g.count_roots(a,b)>0
        # shrink [a,b] until f has no root in it, unless xi itself is a root of f
        it=0
        while f.count_roots(a,b)>(1 if shares else 0):
            a,b=pG.refine_root(a,b,eps=(b-a)/8); it+=1
            if it>200: raise RuntimeError('refine')
        if not shares and f.count_roots(a,b)>0: return False
        if f.count_roots(b,0)>0: return False      # odd root of D in (xi,0)
        # if shares, the only root of f in [a,b] is xi itself: fine
        # but a root of f in (xi,b] other than xi?  excluded by count==1
    return True
n=int(sys.argv[1])
g6=subprocess.run(['nauty-gentreeg','-q',str(n)],capture_output=True,text=True).stdout
g6=subprocess.run(['nauty-copyg','-g','-q'],input=g6,capture_output=True,text=True).stdout.split()
polys={}
for s in g6: polys.setdefault(tuple(indpoly(*parse_g6(s))),[]).append(s)
L=list(polys); N=len(L)
ge=[[holds(L[i],L[j]) if i!=j else True for j in range(N)] for i in range(N)]
inc=[(i,j) for i in range(N) for j in range(i+1,N) if not ge[i][j] and not ge[j][i]]
# cross-check every incomparable pair with rational failure certificates
for i,j in inc: assert fail_cert(L[i],L[j]) is not None and fail_cert(L[j],L[i]) is not None
# cross-check every 'holds' with absence of a failure certificate
for i in range(N):
    for j in range(N):
        if i!=j and ge[i][j]: assert fail_cert(L[i],L[j]) is None,(L[i],L[j])
# longest chain G1 > G2 > ... (strict, distinct polynomials)
import functools
@functools.lru_cache(None)
def lp(i):
    best=(1,[i])
    for j in range(N):
        if j!=i and ge[i][j]:
            l,p=lp(j)
            if l+1>best[0]: best=(l+1,[i]+p)
    return best
best=max((lp(i) for i in range(N)),key=lambda t:t[0])
print('n=%d trees=%d distinct I=%d incomparable pairs=%d longest chain=%d (Conj 2 bound n-2=%d)'%(n,len(g6),N,len(inc),best[0],n-2),flush=True)
if len(sys.argv)>2:
    for i,j in inc[:3]: print(' incomparable:',polys[L[i]],L[i],'|',polys[L[j]],L[j])
    print(' chain:',[polys[L[i]][0] for i in best[1]])
