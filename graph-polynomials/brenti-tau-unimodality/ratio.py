import sys
sys.path.insert(0,'/home/user/gp/src/tau')
from tau import lah
best={}
for line in sys.stdin:
    t=line.split(); n=int(t[0]); a=[0]+list(map(int,t[1:]))
    c=[sum((-1)**(n-k)*a[k]*lah(k,j) for k in range(j,n+1)) for j in range(1,n+1)]
    r=c[1]**2/(c[0]*c[2]); m=min(c[i]**2/(c[i-1]*c[i+1]) for i in range(1,n-1))
    if n not in best or r<best[n][0]: best[n]=(r,m)
for n,(r,m) in sorted(best.items()): print(f'n={n} min c2^2/(c1c3)={r:.6f} min over all j={m:.6f}')
