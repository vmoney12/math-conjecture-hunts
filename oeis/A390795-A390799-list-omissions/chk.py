# brute-force check of a(78) (A390795) and a(635) (A390799); practical by subset sums of divisors
from sympy import isprime, divisors
def practical(n):
    reach=1  # bitmask of subset sums
    for d in divisors(n): reach |= reach<<d
    return all((reach>>k)&1 for k in range(1,n))
S=[m for m in range(0,60) if m==0 or practical(2*m)]
T=[0]+[(p-1)//2 for p in range(3,200,2) if isprime(p)]
print("S:",S[:25]); print("T:",T[:15])
n=78; reps=[(t,x,y,z) for t in T for x in S for y in S for z in S if t**4+x*x+2*y*y+3*z*z==n]
print("A390795 a(78) reps:",reps)
n=635; reps=[(t,s,u,v) for t in T for s in T for u in S if u>0 for v in S if t**4+2*s*s+u*u+3*v*v==n]
print("A390799 a(635) reps:",reps)
print("--- all reps with x,y,z unrestricted (A390795, n=78):")
for t in T:
    if t**4>78: break
    for x in range(0,9):
        for y in range(0,7):
            for z in range(0,6):
                if t**4+x*x+2*y*y+3*z*z==78: print((t,x,y,z),"bad:",[e for e in (x,y,z) if e not in S])
print("--- A390799 n=635 with u,v unrestricted, s,t in T:")
for t in T:
    if t**4>635: break
    for s in T:
        if t**4+2*s*s>635: break
        for u in range(1,26):
            for v in range(0,15):
                if t**4+2*s*s+u*u+3*v*v==635: print((t,s,u,v),"bad:",[e for e in (u,v) if e not in S])
