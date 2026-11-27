# Same exhaustive check, for alternative readings of the uncertain Table 1 rows (radicals/fractions lost in PDF text).
import subprocess, collections, sys
from mpmath import mp, mpf, sqrt as s, exp as e, pi
mp.dps=40
V={'1a sqrt(x+y)':(1,lambda x,y:s(x+y)),'1b 1/sqrt(x+y)':(1,lambda x,y:1/s(x+y)),
   '5a sqrt2*pi*(x2+y2)/(x+y)':(1,lambda x,y:s(2)*pi*mpf(x*x+y*y)/(x+y)),
   '5b pi*sqrt(2)*sqrt((x2+y2))/(x+y)':(1,lambda x,y:s(2)*pi*s(x*x+y*y)/(x+y)),
   '6a pi/2*((x2+y2)/(x+y))^2':(1,lambda x,y:pi/2*(mpf(x*x+y*y)/(x+y))**2),
   '10a sqrt(xy)':(3,lambda x,y:s(x*y)),'10b 1/sqrt(xy)':(3,lambda x,y:1/s(x*y)),
   '11 (x+y)^2':(3,lambda x,y:mpf(x+y)**2),
   '12 x+y+xy':(3,lambda x,y:mpf(x+y+x*y)),
   '13a sqrt((x+y)xy)':(3,lambda x,y:s((x+y)*x*y)),'13b 1/sqrt((x+y)xy)':(3,lambda x,y:1/s((x+y)*x*y)),
   '14a e^sqrt(x+y)':(3,lambda x,y:e(s(x+y))),'14b e^(1/sqrt(x+y))':(3,lambda x,y:e(1/s(x+y))),
   '15a e^(1/x2+1/y2)':(3,lambda x,y:e(mpf(1)/x**2+mpf(1)/y**2)),'15b e^(1/x+1/y)':(3,lambda x,y:e(mpf(1)/x+mpf(1)/y))}
def bound(c,f,n,k):
    if c==1: return k*f(1,2)+k*f(2,3)+(k-3)*f(3,3)+(n-3*k+2)*f(2,2)
    return k*f(1,2)+(3*k-6)*f(2,3)+(n-4*k+5)*f(2,2)
def g(f,x,y): return f(x,y)+f(3,3)-2*f(2,3)+6*(mpf(x+y)/(x*y)-1)*(f(3,3)-f(2,3))
N=int(sys.argv[1]); trees=[]
for n in range(5,N+1):
    for gg in subprocess.run(f"nauty-gentreeg -q {n} | nauty-copyg -gq",shell=True,capture_output=True,text=True).stdout.split():
        nn=ord(gg[0])-63; bits=[]
        for ch in gg[1:]: v=ord(ch)-63; bits+=[(v>>t)&1 for t in range(5,-1,-1)]
        E=[];i0=0
        for j in range(1,nn):
            for i in range(j):
                if bits[i0]: E.append((i,j))
                i0+=1
        d=collections.Counter()
        for u,v in E: d[u]+=1; d[v]+=1
        k=sum(1 for v in range(nn) if d[v]==1)
        if 3<=k<=(n+2)/3: trees.append((n,gg,k,collections.Counter(tuple(sorted((d[u],d[v]))) for u,v in E)))
for name,(c,f) in V.items():
    best={}
    for n,gg,k,m in trees:
        val=sum(cnt*f(a,b) for (a,b),cnt in m.items())
        if (n,k) not in best or val<best[(n,k)][0]: best[(n,k)]=(val,gg)
    br=[(n,k,bound(c,f,n,k),v,gg) for (n,k),(v,gg) in sorted(best.items()) if v<bound(c,f,n,k)-mpf(10)**-25]
    g22=g(f,2,2); hyp=min(g(f,1,x)-g(f,1,2) for x in range(2,15))
    dl=f(1,3)+f(2,2)-f(1,2)-f(2,3)
    print(f"{name:34s} case {'i' if c==1 else 'iii'}: g(2,2)={float(g22):+.4f}  min_x g(1,x)-g(1,2)={float(hyp):+.4f}  move delta={float(dl):+.4f}  broken {len(br)}/{len(best)}"+(f"  first n={br[0][0]} k={br[0][1]} bound {float(br[0][2]):.6f} min {float(br[0][3]):.6f} {br[0][4]}" if br else ""))
