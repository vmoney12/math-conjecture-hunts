# Sanity check (floating point) of each inequality used in the README's argument for n >= 30.
# D(n) = P1 + P2, P1 = 3(a-3) w(n-1,n-3) - 2(a-2) w(n-1,n-2), P2 = b[3w(n-3,a) - 2w(n-2,a) - w(n-1,a)],
# a = floor(n/2), b = n - a, w(x,y) = sqrt(x^2-y^2)/x.
from math import sqrt
def w(x,y): return sqrt(x*x-y*y)/x
worst_margin=None
for n in list(range(30,5000))+[10**5,10**6,10**7]:
    a=n//2; b=n-a
    P1=3*(a-3)*w(n-1,n-3)-2*(a-2)*w(n-1,n-2)
    P2=b*(3*w(n-3,a)-2*w(n-2,a)-w(n-1,a))
    L1=(1.55*(n-7)*sqrt(n-2)-2*sqrt(2*n))/(n-1)   # claimed lower bound for P1
    U2=1.19                                       # claimed bound for |P2|
    assert P1>=L1-1e-12 and L1>=5.97 and abs(P2)<=U2 and P2<=0, n
    assert abs((P1+P2)-0)>0 and P1+P2>0
print("all checks pass for n in [30,4999] and n = 1e5, 1e6, 1e7")
for n in (30,100,1000,10**6):
    a=n//2;b=n-a
    P1=3*(a-3)*w(n-1,n-3)-2*(a-2)*w(n-1,n-2); P2=b*(3*w(n-3,a)-2*w(n-2,a)-w(n-1,a))
    print(n,"P1=%.4f P2=%.4f D=%.4f D/sqrt(n)=%.4f"%(P1,P2,P1+P2,(P1+P2)/sqrt(n)))
