# Second code path: read unicyclic graphs (graph6), recompute SO/ESO from scratch, and check
#   value == formula  <=>  edge types are all tight (and the inequality used is tight)
import sys
from math import sqrt
from vsdata import esoA,esoB,soA,soB,so1,so2
def g6(s):
    n=ord(s[0])-63; bits=[]
    for ch in s[1:]:
        v=ord(ch)-63; bits+= [(v>>k)&1 for k in range(5,-1,-1)]
    E=[];k=0
    for j in range(1,n):
        for i in range(j):
            if bits[k]: E.append((i,j))
            k+=1
    return n,E
stats={}; bad=0
for line in sys.stdin:
    n,E=g6(line.strip()); d=[0]*n
    for u,v in E: d[u]+=1; d[v]+=1
    l=d.count(1)
    if l<1 or n<2*l: continue
    T={}
    for u,v in E:
        t=tuple(sorted((d[u],d[v]))); T[t]=T.get(t,0)+1
    eso=sum((d[u]+d[v])*sqrt(d[u]**2+d[v]**2) for u,v in E); so=sum(sqrt(d[u]**2+d[v]**2) for u,v in E)
    n2=d.count(2); paths_tight = (T.get((1,2),0)+T.get((2,2),0)==n2)
    core=sum(c for (a,b),c in T.items() if a>=3)
    ty=set(T)
    # ESO
    fE=esoA(n,l) if n>=3*l else esoB(n,l)
    tightE= ty<= ({(1,3),(2,3),(2,2)} if n>=3*l else {(1,3),(2,3),(3,3)})
    # (at n=3l both certificates apply; A's set then forces m22=0 i.e. same as B's set intersect)
    if n==3*l: tightE = ty<={(1,3),(2,3)}
    if n==2*l: tightE = ty<={(1,3),(3,3)}
    minE=abs(eso-fE)<1e-8
    # SO
    if l>=3:
        fS=soA(n,l) if n>=3*l else soB(n,l)
        tightS= (ty<= ({(1,2),(2,2),(2,3),(3,3)} if n>=3*l else {(1,2),(1,3),(2,3),(3,3)})) and paths_tight
    else:
        fS=so1(n) if l==1 else so2(n)
        tightS= ty<={(1,2),(2,2),(2,3),(3,3)} and core==l-1
    minS=abs(so-fS)<1e-8
    key=(n,l); st=stats.setdefault(key,[0,0,0])
    st[0]+=1; st[1]+=minE; st[2]+=minS
    if minE!=tightE or minS!=tightS:
        bad+=1
        if bad<10: print("MISMATCH",n,l,line.strip(),minE,tightE,minS,tightS,T)
for k in sorted(stats): print(k,"graphs",stats[k][0],"ESO minimizers",stats[k][1],"SO minimizers",stats[k][2])
print("mismatches",bad)
