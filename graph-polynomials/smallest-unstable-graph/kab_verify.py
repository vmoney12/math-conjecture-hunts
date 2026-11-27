"""Complete bipartite graphs: i(K_{a,b},x) = (1+x)^a + (1+x)^b - 1.  Exact Routh counts (standard library only):
every K_{a,b} with a+b <= 30 has no root with positive real part, and K_{9,22}, K_{10,21} (31 vertices) have two each.
Run: python3 -I kab_verify.py"""
from math import comb
import importlib.util, os
spec=importlib.util.spec_from_file_location("v",os.path.join(os.path.dirname(os.path.abspath(__file__)),"verify.py"))
src=open(spec.origin).read(); ns={}
exec(src[:src.index("def join")],ns)
routh_count=ns['routh_count']; hurwitz_all_positive=ns['hurwitz_all_positive']
def I(a,b):
    c=[0]*(b+1)
    for k in range(a+1): c[k]+=comb(a,k)
    for k in range(b+1): c[k]+=comb(b,k)
    c[0]-=1; return c
cnt=0
for N in range(2,31):
    for a in range(1,N//2+1):
        b=N-a; r=routh_count(I(a,b))
        assert r==0,(a,b,r)   # r is None would mean a zero entry; none occurs
        cnt+=1
print(f"{cnt} complete bipartite graphs K_(a,b) with a+b <= 30: Routh count 0 (no root with Re>0)")
for a,b in [(9,22),(10,21)]:
    r=routh_count(I(a,b)); assert r==2
    print(f"K_({a},{b}), {a+b} vertices: Routh count {r} roots with Re>0")
print("ALL CHECKS PASSED")
