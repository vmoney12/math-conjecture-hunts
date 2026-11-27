# Candidate ESO minimum with given domination number: degree sequence of family T (n1=n-3g+2 leaves,
# n3=n-3g vertices of degree 3, rest degree 2) but with every leaf hung on a degree-3 vertex.
import re,sys
from math import sqrt
def F(a,b): return (a+b)*sqrt(a*a+b*b)
def F2(a,b): q=a*a+b*b; return q*sqrt(q)
def fE(a,b): return sqrt(a*a+b*b+a*b)
def cand(n,G,f):
  n3=n-3*G; n1=n3+2
  if n3==0: return 2*f(1,2)+(n-3)*f(2,2)
  e23=2*(n3-1); e22=n-1-n1-e23
  if e22<0: return None
  return n1*f(1,3)+e23*f(2,3)+e22*f(2,2)
pat=re.compile(r'n (\d+) (\S+) (\d+) trees \d+ min (\S+) cmin (\d+)')
for fn in sys.argv[1:]:
  for line in open(fn):
    m=pat.match(line)
    if not m: continue
    n,t,k,mn,c=m.groups(); n=int(n);k=int(k);mn=float(mn)
    f={'ESO|gamma':F,'ESO2|gamma':F2,'EU|gamma':fE}.get(t)
    if not f or not (3*k<=n<=6*k-2): continue
    v=cand(n,k,f)
    st='NA' if v is None else ('EQ' if abs(v-mn)<1e-6*(1+v) else ('CAND-LOWER' if v<mn else 'above'))
    print(t,n,k,st,mn,v,c)
