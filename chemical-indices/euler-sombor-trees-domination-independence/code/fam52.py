# Candidate minimum of EU over trees of order n with matching number nu (independence number n-nu):
# nu centres, skeleton tree on the centres with every edge subdivided once, leaves on centres.
import sys,re
from math import sqrt
from functools import lru_cache
def f(a,b): return sqrt(a*a+a*b+b*b)
def phi(c,l): d=c+l; return l*f(1,d)+c*f(2,d)
def best(n,nu):
  if nu==1: return (n-1)*f(1,n-1),((0,n-1),)  # star
  C=2*nu-2; L=n-2*nu+1
  if L<1: return None,None
  INF=float('inf')
  # dp over centres: dp[k][c][l] = min sum using k centres
  dp={ (0,0):(0.0,()) }
  for k in range(nu):
    nd={}
    for (c,l),(v,seq) in dp.items():
      for ci in range(1,C-c+1-(nu-k-1)+1):
        for li in range(0,L-l+1):
          w=v+phi(ci,li); key=(c+ci,l+li)
          if key not in nd or w<nd[key][0]-1e-12: nd[key]=(w,seq+((ci,li),))
    dp=nd
  v,seq=dp.get((C,L),(None,None))
  return v,seq
pat=re.compile(r'n (\d+) EU\|beta (\d+) trees (\d+) min (\S+) cmin (\d+)')
for fn in sys.argv[1:]:
  for line in open(fn):
    m=pat.match(line)
    if not m: continue
    n,b,T,mn,c=m.groups(); n=int(n);b=int(b);mn=float(mn); nu=n-b
    v,seq=best(n,nu)
    st='EQ' if v is not None and abs(v-mn)<1e-7 else ('FAM-LOWER?' if v is not None and v<mn-1e-7 else 'FAM-HIGHER')
    if st!='EQ' or n>=20: print(n,b,nu,'%.6f'%mn,'%.6f'%(v if v else -1),st,'cnt',c,sorted(seq,key=lambda s:(-s[0]-s[1],-s[0])) if seq else '')
