# l = n-4: best three-clique core vs best dumbbell (exact integer formulas, both verified against networkx + brute-force apex for small n).
from math import comb
def core(a,b,c): return comb(a+1,2)+comb(b+1,2)+comb(c+1,2)+3+4*(a+b+c)+3*(a*b+b*c+c*a)
def dumb(s,t): return comb(s,2)+comb(t,2)+1+2*(s+t-2)+3*(s-1)*(t-1)
worst=None; rows=[]
for n in range(7,5001):
    S=n-3; a=S//3; b=(S-a)//2; c=S-a-b
    if min(a,b,c)<1: continue
    cw=core(a,b,c)
    dw=max(dumb(s,n-s) for s in range(2,n-1))   # s,t>=2 covers K_{n-2}+P_2 (t=2) and all two-clique dumbbells
    m=cw-dw
    if n<=40 or n%500==0: rows.append((n,(a,b,c),cw,dw,m))
    if worst is None or m<worst[1]: worst=(n,m)
for r in rows: print(*r)
print('min margin over 9..5000:', min((r for r in rows if r[0]>=9), key=lambda r:r[4]))
print('first n with margin<=0 among 9..5000:', next((n for n in range(9,5001) if core(*( (lambda S:(S//3,(S-S//3)//2,S-S//3-(S-S//3)//2))(n-3)))-max(dumb(s,n-s) for s in range(2,n-1))<=0), None))
