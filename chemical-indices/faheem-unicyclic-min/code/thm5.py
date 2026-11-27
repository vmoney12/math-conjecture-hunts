from math import sqrt
import sys, networkx as nx
def eso(x,y): return (x+y)*sqrt(x*x+y*y)
def so(x,y): return sqrt(x*x+y*y)
def fam_count(n,l):
    # hub on cycle C_k (k>=3), l pendant paths each of length >= 2, all other vertices degree <= 2
    from functools import lru_cache
    @lru_cache(None)
    def P(m,parts,mn):  # partitions of m into exactly 'parts' parts each >= mn (nonincreasing)
        if parts==0: return 1 if m==0 else 0
        return sum(P(m-a,parts-1,a) for a in range(mn,m+1) if a*parts<=m) if False else _P(m,parts,mn)
    def _P(m,parts,mn):
        if parts==0: return 1 if m==0 else 0
        tot=0
        for a in range(mn, m//parts+1): tot+=_P(m-a,parts-1,a)
        return tot
    c=0
    for k in range(3,n+1):
        rest=n-k   # vertices in paths
        if rest>=2*l: c+=_P(rest,l,2)
    return c
def eso_hub_tri(n,l):
    x,y=2*l-n+3,n-l-3; D=x+y+2
    return x*eso(D,1)+y*(eso(D,2)+eso(2,1))+2*eso(D,2)+eso(2,2)
def eso_fam(n,l):
    D=l+2  # hub; edges: 2 hub-cycle (D,2), l hub-path (D,2), l (2,1), rest (2,2): total edges n
    return (l+2)*eso(D,2)+l*eso(2,1)+(n-2*l-2)*eso(2,2)
def so_claim(n,l):
    k=n-l; D=l+2
    if l==0: return n*so(2,2)
    return l*so(D,1)+2*so(D,2)+(k-2)*so(2,2)
bad=0;rows=0
for f in sys.argv[1:]:
  for line in open(f):
    t=line.split(); n=int(t[0][2:]); l=int(t[1][2:])
    if l<1 or n<5: continue
    i=t.index('ESOmax'); v=float(t[i+1]); c=int(t[i+2][1:])
    if n<=2*l+2: cl=eso_hub_tri(n,l); fc=1
    else: cl=eso_fam(n,l); fc=fam_count(n,l)
    j=t.index('SOmax'); sv=float(t[j+1]); sc=int(t[j+2][1:]); scl=so_claim(n,l)
    ok=abs(v-cl)<1e-7 and c==fc and abs(sv-scl)<1e-7 and sc==1
    rows+=1
    if not ok: bad+=1; print("MISMATCH",n,l,"ESOmax",v,"x%d"%c,"claim",cl,"family count",fc,"| SOmax",sv,"x%d"%sc,"claim",scl)
print("rows",rows,"mismatches",bad)
