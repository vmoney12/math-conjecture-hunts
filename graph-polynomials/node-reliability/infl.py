# exact count of sign changes of nRel'' in (0,1) for candidate lines "INF name... c c0 c1 ... cn"
import sys
from fractions import Fraction as Fr
def trim(p):
    p=list(p)
    while len(p)>1 and p[-1]==0: p.pop()
    return p
def deriv(p): return trim([i*p[i] for i in range(1,len(p))] or [0])
def rem(a,b):
    a=[Fr(x) for x in a]; b=[Fr(x) for x in b]
    while len(a)>=len(b) and any(a):
        c=a[-1]/b[-1]; s=len(a)-len(b)
        for i in range(len(b)): a[s+i]-=c*b[i]
        a.pop()
    a=trim(a) if a else [Fr(0)]
    return a
def gcd(a,b):
    while not (len(b)==1 and b[0]==0): a,b=b,rem(a,b)
    return a
def div(a,b):
    a=[Fr(x) for x in a]; q=[Fr(0)]*(len(a)-len(b)+1)
    while len(a)>=len(b) and any(a):
        c=a[-1]/b[-1]; s=len(a)-len(b); q[s]=c
        for i in range(len(b)): a[s+i]-=c*b[i]
        a.pop()
    return trim(q)
def sv(xs):
    s=[x for x in xs if x!=0]; return sum(1 for i in range(len(s)-1) if (s[i]>0)!=(s[i+1]>0))
def npos(p):
    # distinct roots in (0,inf) of square-free p via Sturm: V(0+) - V(inf)
    seq=[p,deriv(p)]
    while True:
        r=rem(seq[-2],seq[-1])
        if len(r)==1 and r[0]==0: break
        seq.append([-x for x in r])
        if len(seq[-1])==1: break
    at0=[q[0] if q[0]!=0 else (q[1] if len(q)>1 else 0) for q in seq]
    atinf=[q[-1] for q in seq]
    return sv(at0)-sv(atinf)
def oddroots(p):
    # number of roots of odd multiplicity in (0,inf)
    p=trim([Fr(x) for x in p]); tot=0
    # square-free factorisation by repeated gcd
    mult=1; cur=p
    g=gcd(cur,deriv(cur))
    # Yun: count roots with multiplicity via distinct counts of cur, gcd, gcd2...
    counts=[]; f=cur
    while len(f)>1:
        g=gcd(f,deriv(f)); sq=div(f,g) if len(g)>1 else f
        counts.append(npos(sq)); f=g if len(g)>1 else [Fr(1)]
    # counts[i] = #distinct positive roots of multiplicity > i ; odd-multiplicity count
    return sum((counts[i]-(counts[i+1] if i+1<len(counts) else 0)) for i in range(0,len(counts),2)), counts
hist={}
for line in sys.stdin:
    if not line.startswith('INF'): continue
    t=line.split(); ic=t.index('c'); c=[int(x) for x in t[ic+1:]]; n=len(c)-1
    D1=[(j+1)*(c[j+1] if j+1<=n else 0)+(j-n)*c[j] for j in range(n+1)]+[0]
    D2=[(j+1)*D1[j+1]+(j-n+1)*D1[j] for j in range(n+1)]
    k,counts=oddroots(D2)
    hist[k]=hist.get(k,0)+1
    if k!=1: print('NOT1',k,counts,' '.join(t[1:ic]))
print('inflection-count histogram over candidates',hist,file=sys.stderr)
