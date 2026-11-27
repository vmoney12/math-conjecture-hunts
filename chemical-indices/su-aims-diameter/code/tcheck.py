# Su, AIMS Math 11(2) (2026) 4985-5005, Thm 2.2: max BID over trees with n vertices, diameter d (d>=3, n>=d+3) is T*_{n,d}.
import glob, collections
from mpmath import mp, mpf, sqrt as s, pi
mp.dps=30
IDX={'Sombor':lambda x,y:s(x*x+y*y),'reduced Sombor':lambda x,y:s((x-1)**2+(y-1)**2),
 'third Sombor a':lambda x,y:s(2)*pi*mpf(x*x+y*y)/(x+y),'third Sombor b':lambda x,y:s(2)*pi*s(x*x+y*y)/(x+y),
 'fourth Sombor':lambda x,y:pi/2*(mpf(x*x+y*y)/(x+y))**2,'Euler Sombor':lambda x,y:s(x*x+y*y+x*y)}
for a in ['0.5','0.6','0.7','0.8','0.9','0.95','0.99']: IDX['general Sombor a='+a]=(lambda al: (lambda x,y:mpf(x*x+y*y)**al))(mpf(a))
IDX['ABS (not claimed)']=lambda x,y:s(mpf(x+y-2)/(x+y)); IDX['forgotten (not claimed)']=lambda x,y:mpf(x*x+y*y)
def tstar(f,n,d): D=n-d+1; return (n-d)*f(1,D)+(d-3)*f(2,2)+f(2,D)+f(1,2)
data=collections.defaultdict(list)
for fn in sorted(glob.glob('t_*.txt')):
    for L in open(fn):
        t=list(map(int,L.split())); n,d=t[0],t[1]
        if d>=3 and n>=d+3: data[(n,d)].append(tuple((p//100,p%100) for p in t[2:]))
for name,f in IDX.items():
    viol=[];ties=[];tot=0
    for (n,d),L in sorted(data.items()):
        tot+=1; T=tstar(f,n,d); best=max(L,key=lambda pr:sum(f(a,b) for a,b in pr)); bv=sum(f(a,b) for a,b in best)
        if bv>T+mpf(10)**-20: viol.append((n,d,float(T),float(bv),best))
        else:
            others=[pr for pr in L if abs(sum(f(a,b) for a,b in pr)-T)<mpf(10)**-20]
            if len(others)>1: ties.append((n,d))
    print(f"{name:28s} (n,d) pairs {tot}: T* beaten in {len(viol)}"+(f", first n={viol[0][0]} d={viol[0][1]} T*={viol[0][2]:.6f} max={viol[0][3]:.6f} {collections.Counter(viol[0][4])}" if viol else "")+f"; ties with another edge pattern {len(ties)}"+(f" first {ties[0]}" if ties else ""))
