import re,sys
from math import sqrt
from collections import Counter
s3,s7,s19=sqrt(3),sqrt(7),sqrt(19)
def g(n,G): return (3*s19+s7-6*s3)*n+(24*s3-9*s19-3*s7)*G+2*s7-6*s3
pat=re.compile(r'n (\d+) (\S+) (\d+) trees (\d+) min (\S+) cmin (\d+) exmin \[(.*?)\]')
def etypes(pa):
  p=list(map(int,pa.split())); n=len(p); d=[0]*(n+1)
  for i in range(2,n+1): d[i]+=1; d[p[i-1]]+=1
  return dict(sorted(Counter(tuple(sorted((d[i],d[p[i-1]]))) for i in range(2,n+1)).items()))
typ=sys.argv[2]
for line in open(sys.argv[1]):
  m=pat.match(line)
  if not m or m.group(2)!=typ: continue
  n,_,k,T,mn,c,ex=m.groups(); n=int(n);k=int(k);mn=float(mn)
  print(n,k,'%.6f'%mn,'g=%.6f'%g(n,k),'EQ' if abs(mn-g(n,k))<1e-7 else '  ', 'cnt',c, etypes(ex))
