# Independent check (pure Python integers, no PARI): which Fibonacci numbers are perimeters a+b+c
# of a Pythagorean triple a^2+b^2=c^2 with a,b,c positive integers?
# Method here differs from the PARI one: factor by trial division / Pollard rho, then search
# Euclid generators (m,n) with 2*m*(m+n) dividing P directly.
import math, random
def fib(k):
    a,b=0,1
    for _ in range(k): a,b=b,a+b
    return a
def is_probable_prime(n):
    if n<2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%p==0: return n==p
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def rho(n):
    if n%2==0: return 2
    while True:
        c=random.randrange(1,n); f=lambda x:(x*x+c)%n
        x=y=random.randrange(2,n); d=1
        while d==1:
            x=f(x); y=f(f(y)); d=math.gcd(abs(x-y),n)
        if d!=n: return d
def factor(n,out):
    if n==1: return
    if is_probable_prime(n): out[n]=out.get(n,0)+1; return
    for p in range(2,10000):
        if n%p==0:
            while n%p==0: out[p]=out.get(p,0)+1; n//=p
            factor(n,out); return
    d=rho(n); factor(d,out); factor(n//d,out)
def divisors(n):
    f={}; factor(n,f); ds=[1]
    for p,e in f.items(): ds=[d*p**i for d in ds for i in range(e+1)]
    return sorted(ds)
def perimeter_triple(P):
    # find m>n>=1, gcd(m,n)=1, m-n odd, k>=1 with P = k*2*m*(m+n); return (a,b,c) scaled
    if P%2: return None
    N=P//2
    for m in divisors(N):
        if m<2: continue
        M=N//m
        for q in divisors(M):          # q = m+n must divide N/m
            if q<=m: continue
            if q>=2*m: break
            n=q-m
            if math.gcd(m,n)==1 and (m-n)%2==1:
                k=N//(m*q)
                a,b,c=k*(m*m-n*n),k*2*m*n,k*(m*m+n*n)
                assert a*a+b*b==c*c and a+b+c==P and a>0 and b>0
                return (a,b,c)
    return None
fibs6={fib(6*j) for j in range(0,40)}
print("k, perimeter?  (claim says: yes iff k divisible by 6, k>=12)")
bad=[]
for k in range(3,121):
    F=fib(k); t=perimeter_triple(F)
    claim = (k%6==0 and k>=12)
    if (t is not None)!=claim: bad.append((k,t))
for k,t in bad: print("MISMATCH k=%d F=%d triple=%s"%(k,fib(k),t))
F45=fib(45); a,b,c=344191945,320443248,470267977
print("F(45) =",F45)
print("a^2+b^2 =",a*a+b*b," c^2 =",c*c," equal:",a*a+b*b==c*c)
print("a+b+c =",a+b+c," equals F(45):",a+b+c==F45)
print("F(42) =",fib(42)," F(48) =",fib(48)," so F(45) is not F(6n):", fib(42)<F45<fib(48) and F45 not in fibs6)
print("gcd(a,b,c) =",math.gcd(a,math.gcd(b,c)), " primitive triple =",(a//109441,b//109441,c//109441))
# Infinite family: F(45) | F(45j), and 2*61*85 = 10370 divides F(45), so F(45j) = k*(perimeter of (3145,2928,4297)).
# For odd j, 45j is odd, so F(45j) is not F(6n).
for j in (1,3,5,7,9,11):
    Fk=fib(45*j); assert Fk%10370==0; k=Fk//10370
    a,b,c=3145*k,2928*k,4297*k
    assert a*a+b*b==c*c and a+b+c==Fk and (45*j)%6!=0
print("F(45j) is the perimeter of k*(3145,2928,4297) for j = 1,3,5,7,9,11: checked")
