# Independent check of Su-Deng (MATCH 95 (2026) 179-192) Theorem 4 by exhaustive search over all trees (nauty gentreeg).
import subprocess, collections, math, sys
from mpmath import mp, mpf, sqrt as msqrt, exp as mexp, pi
mp.dps=40
R={1:('reciprocal sum-connectivity',lambda x,y: msqrt(x+y)),
   2:('Sombor',lambda x,y: msqrt(x*x+y*y)),
   3:('reduced Sombor',lambda x,y: msqrt((x-1)**2+(y-1)**2)),
   4:('Euler Sombor',lambda x,y: msqrt(x*x+y*y+x*y)),
   5:('third Sombor',lambda x,y: msqrt(2)*pi*mpf(x*x+y*y)/(x+y)),
   6:('fourth Sombor',lambda x,y: pi/2*(mpf(x*x+y*y)/(x+y))**2),
   7:('first Zagreb',lambda x,y: mpf(x+y)),
   8:('forgotten',lambda x,y: mpf(x*x+y*y)),
   9:('modified first Zagreb',lambda x,y: mpf(1)/x**3+mpf(1)/y**3),
   10:('reciprocal Randic',lambda x,y: msqrt(x*y)),
   11:('first hyper-Zagreb',lambda x,y: mpf(x+y)**2),
   12:('first Gourava',lambda x,y: mpf(x+y+x*y)),
   13:('product-connectivity Gourava',lambda x,y: msqrt((x+y)*x*y)),
   14:('exp reciprocal sum-connectivity',lambda x,y: mexp(msqrt(x+y))),
   15:('exp inverse degree',lambda x,y: mexp(mpf(1)/x**2+mpf(1)/y**2))}
case={**{i:1 for i in range(1,7)},**{i:2 for i in range(7,10)},**{i:3 for i in range(10,16)}}
def bound(i,n,k):
    f=R[i][1]
    if case[i]==1: return k*f(1,2)+k*f(2,3)+(k-3)*f(3,3)+(n-3*k+2)*f(2,2)
    if case[i]==2: return k*f(1,2)+(n-4*k+5)*f(2,2)+(3*k-6)*f(2,3)   # value for m33=0; same for all m33 when f22+f33=2f23
    return k*f(1,2)+(3*k-6)*f(2,3)+(n-4*k+5)*f(2,2)
def eqset(i,n,k,m):   # paper's equality condition
    m12,m22,m23,m33=m.get((1,2),0),m.get((2,2),0),m.get((2,3),0),m.get((3,3),0)
    others=sum(c for e,c in m.items() if e not in [(1,2),(2,2),(2,3),(3,3)])
    if others: return False
    if case[i]==1: return m12==k and m23==k and m33==k-3 and m22==n-3*k+2
    if case[i]==2: return m12==k and m22==n-4*k+5+m33 and m23==3*k-6-2*m33 and 0<=m33<=k-3
    return m12==k and m23==3*k-6 and m22==n-4*k+5
N=int(sys.argv[1])
res=collections.defaultdict(list)
for n in range(5,N+1):
    out=subprocess.run(f"nauty-gentreeg -q {n} | nauty-copyg -gq",shell=True,capture_output=True,text=True).stdout.split()
    trees=[]
    for g in out:
        nn=ord(g[0])-63; bits=[]
        for ch in g[1:]: v=ord(ch)-63; bits+= [(v>>s)&1 for s in range(5,-1,-1)]
        E=[]; idx=0
        for j in range(1,nn):
            for i in range(j):
                if bits[idx]: E.append((i,j))
                idx+=1
        d=collections.Counter()
        for u,v in E: d[u]+=1; d[v]+=1
        k=sum(1 for v in range(nn) if d[v]==1)
        if not (3<=k<=(n+2)/3): continue
        m=collections.Counter(tuple(sorted((d[u],d[v]))) for u,v in E)
        trees.append((g,k,m))
    for i in R:
        f=R[i][1]; cache={}
        byk=collections.defaultdict(list)
        for g,k,m in trees:
            val=sum(c*f(a,b) for (a,b),c in m.items()); byk[k].append((val,g,m))
        for k,L in byk.items():
            b=bound(i,n,k); mn=min(v for v,_,_ in L)
            below=[(v,g) for v,g,m in L if v<b-mpf(10)**-25]
            eq_not_in_set=[g for v,g,m in L if abs(v-b)<mpf(10)**-25 and not eqset(i,n,k,m)]
            in_set_not_eq=[g for v,g,m in L if eqset(i,n,k,m) and abs(v-b)>mpf(10)**-25]
            res[i].append((n,k,float(b),float(mn),len(below),below[:1],len(eq_not_in_set),eq_not_in_set[:1],len(in_set_not_eq)))
for i in R:
    L=res[i]
    nb=sum(1 for r in L if r[4]); ne=sum(1 for r in L if r[6]); ns=sum(1 for r in L if r[8])
    first_b=next((r for r in L if r[4]),None); first_e=next((r for r in L if r[6]),None)
    print(f"No.{i:2d} {R[i][0]:32s} case {case[i]}: pairs {len(L)}; bound broken in {nb}"+(f" (first n={first_b[0]} k={first_b[1]} bound {first_b[2]:.6f} true min {first_b[3]:.6f} tree {first_b[5][0][1]})" if first_b else "")+f"; equality also at trees outside the stated set in {ne}"+(f" (first n={first_e[0]} k={first_e[1]} tree {first_e[7][0]})" if first_e else "")+f"; stated set misses bound in {ns}")
