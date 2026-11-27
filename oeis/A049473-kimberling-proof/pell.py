# A049473 (Kimberling 2014): for n>=1, s(a(n)) < 1/n^2 < s(a(n)-1), s(M)=zeta(3)-H_M^(3) = zeta(3, M+1); a(n)=round(n/sqrt 2).
# The delicate n are Pell: m^2 - 2 n^2 = -1. Test them with Hurwitz zeta at high precision.
from mpmath import mp, mpf, zeta, sqrt, floor, nstr
import sys
mp.dps = int(sys.argv[2]) if len(sys.argv)>2 else 200
K = int(sys.argv[1])
m, n = 1, 1
for i in range(K):
    R = int(floor(mpf(n)/sqrt(2) + mpf(1)/2))    # a(n)
    t = mpf(1)/mpf(n)**2
    lo = zeta(3, R+1)          # s(R) should be < t
    hi = zeta(3, R) if R >= 1 else mpf('inf')   # s(R-1) = zeta(3,R) should be > t
    ok = (lo < t) and (hi > t)
    print(i, "n=%s" % (str(n) if n < 10**30 else nstr(mpf(n),8)), "a(n)=R ok=%s" % ok, "rel margin (s(R-1)-1/n^2)*n^5 = %s" % nstr((hi - t)*mpf(n)**5, 12))
    m, n = 3*m + 4*n, 2*m + 3*n
