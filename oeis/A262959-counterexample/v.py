# A262959 second check: direct definition, n is a term iff no x>=0, y>=0, z>=1 with n = x^4 + y^2 + z(z+1)/2
import math
def ist(m):
    if m<1: return False
    r=math.isqrt(8*m+1); return r*r==8*m+1
def isterm(n):
    x=0
    while x**4<=n:
        y=0
        while x**4+y*y<n:
            if ist(n-x**4-y*y): return False
            y+=1
        x+=1
    return True
v=[n for n in range(1,20001) if isterm(n)]
print('count<=20000:',len(v)); print('a(99)=',v[98],' a(117)=',v[116],' a(138)=',v[137],' a(139)=',v[138])
print('not 3,4,5,9 mod 10:',[(i+1,t) for i,t in enumerate(v) if t%10 not in (3,4,5,9)])
