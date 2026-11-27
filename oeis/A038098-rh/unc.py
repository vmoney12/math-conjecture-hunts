# Unconditional part (Buthe, Math. Comp. 87 (2018), arXiv:1511.02032, Thm 2 (1.9),(1.10): 0 < li(x)-pi(x) <= sqrt(x)/ln x*(1.95+3.9/ln x+19.5/ln^2 x), 2<=x<=1e19).
# U(n,k): n^(k/2)*ln(1+1/n) > c(n^k)*ln(n+1). Sufficient for pi((n+1)^k)/(n+1)^k < pi(n^k)/n^k when (n+1)^k <= 1e19 and n^k >= t1.
import math
from mpmath import mp, mpf, li, log, findroot
mp.dps=30
g=lambda t: li(t)-t/log(t)-t/log(t)**2
t1=findroot(g, (10,20), solver="bisect")
print("li(t)-t/ln t-t/ln^2 t = 0 at t1 =", t1, " (positive above, derivative 2/ln^3 t)")
def U(n,k):
    x=float(n)**k; L=math.log(x); c=1.95+3.9/L+19.5/L**2
    return math.exp(k/2*math.log(n))*math.log1p(1/n)/(c*math.log(n+1))
X=1e19
for k in range(3,64):
    nmax=int(X**(1/k))
    while (nmax+1)**k>10**19: nmax-=1
    while (nmax+2)**k<=10**19: nmax+=1
    # pairs (n,n+1) with (n+1)^k <= 1e19: n <= nmax where (nmax+1)^k <= 1e19
    fails=[n for n in range(2,nmax+1) if not (U(n,k)>1.000001 and n**k>=t1)]
    lastfail=max(fails) if fails else None
    minr=min(U(n,k) for n in range(max(2,(lastfail or 1)+1),nmax+1)) if nmax>=2 else None
    if k<=14 or k%10==3: print(f"k={k}: pairs up to n={nmax}; U fails (or x<t1) at n={fails[:6]}{'...' if len(fails)>6 else ''} last={lastfail}; min ratio after = {minr:.4f}" if minr else f"k={k}: nmax={nmax}")
