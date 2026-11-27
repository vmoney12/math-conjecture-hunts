# A038098 assuming RH: checks every numerical fact used in README.md.
# C(n,k): R(n,k) > 1, R(n,k) = 4*pi*n^(k/2)*ln(1+1/n) / (k^2 * ln(n)^2 * ln(n+1)).
from mpmath import mp, mpf, log, pi, sqrt, li
mp.dps = 40
def R(n,k):
    n=mpf(n); return 4*pi*n**(mpf(k)/2)*log(1+1/n)/(k**2*log(n)**2*log(n+1))
ok=True
t=mpf(2657); g=li(t)-t/log(t)-t/log(t)**2
print("(a) li(t)-t/ln t-t/ln^2 t at t=2657:", g); ok&= g>0
# (b) k=4 tail: R(n,4) >= pi*(n-1/2)/(4 ln^3(n+1)) =: B4(n); B4 increasing for n>=20
B4=lambda n: pi*(n-mpf(1)/2)/(4*log(n+1)**3)
n0=20
while not B4(n0)>1: n0+=1
print("(b) B4(n) > 1 for n >=", n0); ok&= n0<=316
N={4:316,5:100,6:46,7:26,8:17,9:12,10:10,11:8,12:6}
bad=[(k,n) for k in range(4,13) for n in range(N[k], n0+1) if n**k<2657 or not R(n,k)>1]
print("(c) failures of C(n,k), 4<=k<=12, N(k)<=n<=n0:", bad); ok&= not bad
bad13=[n for n in range(2,n0+1) if not R(n,13)>1]
print("(d) failures of C(n,13), 2<=n<=n0:", bad13); ok&= not bad13
r2=sqrt(2)*36/mpf(49); r3=sqrt(3)*16/mpf(25); r4=2*9/mpf(16)
print("(e) R(n,k+1)/R(n,k) = sqrt(n) k^2/(k+1)^2 >= 1: n=2,k>=6:", r2, " n=3,k>=4:", r3, " n>=4,k>=3:", r4); ok&= r2>1 and r3>1 and r4>1
B3=lambda n: 4*pi*sqrt(mpf(n))*(1-1/(2*mpf(n)))/(9*log(n+1)**3)
lo,hi=10**3,10**9
while hi-lo>1:
    m=(lo+hi)//2
    if B3(m)>1: hi=m
    else: lo=m
print("(f) k=3: B3(n) > 1 from n =", hi, "(B3 increasing for n >= 403)"); 
print("ALL OK" if ok else "SOMETHING FAILED")
