import re,sys
from math import sqrt
def F(a,b): return (a+b)*sqrt(a*a+b*b)
def F2(a,b): q=a*a+b*b; return q*sqrt(q)
def fE(a,b): return sqrt(a*a+b*b+a*b)
def Ttree(n,G,f):  # star S_{n-G+1} (centre degree n-G) with a pendant edge on G-1 of its leaves
  D=n-G; return (D-(G-1))*f(1,D)+(G-1)*f(2,D)+(G-1)*f(1,2)
def low(n,G,f):
  n1=n-3*G+2; n3=n-3*G; return n1*f(1,2)+3*n3*f(2,3)+(n-1-n1-3*n3)*f(2,2)
pat=re.compile(r'n (\d+) (\S+) (\d+) trees (\d+) min (\S+) cmin (\d+) exmin \[(.*?)\] max (\S+) cmax (\d+) exmax \[(.*?)\]')
res={}
for fn in sys.argv[1:]:
  for line in open(fn):
    m=pat.match(line)
    if not m: continue
    n,typ,k,T,mn,cmn,exn,mx,cmx,exx=m.groups(); n=int(n);k=int(k)
    res[(typ,n,k)]=(float(mn),int(cmn),float(mx),int(cmx),exn,exx)
issues=0; eqlow={}
for (typ,n,k),(mn,cmn,mx,cmx,exn,exx) in sorted(res.items()):
  f={'EU|gamma':fE,'ESO|gamma':F,'ESO2|gamma':F2}.get(typ)
  if not f or n<4: continue
  t=Ttree(n,k,f)
  if abs(mx-t)>1e-6*(1+t) or cmx!=1: print('MAX',typ,n,k,mx,t,cmx,exx); issues+=1
  l=low(n,k,f)
  if mn<l-1e-6*(1+l): print('BELOW',typ,n,k,mn,l,exn); issues+=1
  if abs(mn-l)<1e-6*(1+l): eqlow.setdefault(typ,[]).append((n,k,cmn))
for t,v in eqlow.items(): print(t,'attains low bound at',v)
print('issues',issues)
