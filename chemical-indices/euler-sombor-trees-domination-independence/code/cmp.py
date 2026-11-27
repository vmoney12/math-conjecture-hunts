import re,sys
from math import sqrt
s3,s7,s19=sqrt(3),sqrt(7),sqrt(19)
def g(n,G): return (3*s19+s7-6*s3)*n+(24*s3-9*s19-3*s7)*G+2*s7-6*s3
def f(a,b): return sqrt(a*a+b*b+a*b)
def h(n,G): x=n-G; return (n-2*G+1)*sqrt(x*x+1+x)+(G-1)*sqrt(x*x+4+2*x)+(G-1)*s7
def S(n,B): return (2*B-n+1)*sqrt(B*B+1+B)+(n-B-1)*sqrt(B*B+4+2*B)+(n-B-1)*s7
pat=re.compile(r'n (\d+) (\S+) (\d+) trees (\d+) min (\S+) cmin (\d+) exmin \[(.*?)\] max (\S+) cmax (\d+) exmax \[(.*?)\]')
bad=[]
for fn in sys.argv[1:]:
  for line in open(fn):
    m=pat.match(line)
    if not m: continue
    n,typ,k,T,mn,cmn,exn,mx,cmx,exx=m.groups(); n=int(n);k=int(k);mn=float(mn);mx=float(mx)
    if typ=='EU|gamma':
      gv=g(n,k); fam=(3*k<=n<=6*k-2)
      st='eq' if abs(mn-gv)<1e-7 else ('above' if mn>gv else 'BELOW')
      if st=='BELOW' or (fam and st!='eq') or (not fam and st=='eq'): bad.append(('min',n,k,mn,gv,st,fam,cmn,exn))
      hv=h(n,k)
      st2='eq' if abs(mx-hv)<1e-7 else ('below' if mx<hv else 'ABOVE')
      if st2!='eq' or int(cmx)!=1: bad.append(('max',n,k,mx,hv,st2,cmx,exx))
    if typ=='EU|beta':
      sv=S(n,k); st='eq' if abs(mx-sv)<1e-7 else ('below' if mx<sv else 'ABOVE')
      if st!='eq' or int(cmx)!=1: bad.append(('maxbeta',n,k,mx,sv,st,cmx,exx))
for b in bad: print(b)
print(len(bad),'issues')
