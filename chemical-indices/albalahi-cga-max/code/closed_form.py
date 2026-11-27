# Separate path: D(n) = cGA(T_n) - cGA(conjectured graph) from the degree-pair counts in the README,
# evaluated with mpmath interval arithmetic (rigorous enclosure), for 12 <= n <= 5000.
from mpmath import iv
iv.dps=40
def w(x,y): return iv.sqrt(iv.mpf(x*x-y*y))/x
lo_min=None
for n in range(12,5001):
    a=n//2; b=n-a
    P1=3*(a-3)*w(n-1,n-3)-2*(a-2)*w(n-1,n-2)
    P2=b*(3*w(n-3,a)-2*w(n-2,a)-w(n-1,a))
    Dn=P1+P2
    assert Dn.a>0, n
    if lo_min is None or Dn.a<lo_min[0]: lo_min=(Dn.a,n)
    if n in (12,13,14,20,30,100,1000,5000): print(n, "D in", Dn)
print("D(n) > 0 rigorously for every 12 <= n <= 5000; smallest lower end", lo_min)
