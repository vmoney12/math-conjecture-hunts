# A070823: a(1)=0, a(2)=1, a(n+2) = |concat(a(n+1),a(n)) - concat(a(n),a(n+1))|.
# Question: is a(n) always 2^r 3^s * squarefree?  Look for p^2 | a(n), p >= 5 prime.
import sys, gmpy2
from gmpy2 import mpz
N=int(sys.argv[1]); P=int(sys.argv[2])
def L(x): return len(str(x)) if x>0 else 1
a=[None,mpz(0),mpz(1)]
for n in range(3,N+1):
    x,y=a[n-1],a[n-2]   # a(n) = |concat(x,y)-concat(y,x)|
    cxy=int(str(x)+str(y)); cyx=int(str(y)+str(x))
    a.append(mpz(abs(cxy-cyx)))
page=[0,1,9,72,243,47871,23523372,2434786275501,8244905115337247871,58101188398354233807319449027630,243478627550182449084906698122045988902204111779759]
assert [int(v) for v in a[1:12]]==page, "mismatch"
print("first 11 terms match; a(12) digits", L(a[12]))
# sieve primes up to P
import array
s=bytearray([1])*(P+1); s[0]=s[1]=0
for i in range(2,int(P**0.5)+1):
    if s[i]: s[i*i::i]=bytearray(len(range(i*i,P+1,i)))
primes=[i for i in range(5,P+1) if s[i]]
for n in range(3,N+1):
    v=a[n]
    if v==0: continue
    hits=[p for p in primes if v % (p*p) == 0]
    print(n, "digits", L(v), "v2", gmpy2.bit_scan1(v) if v else 0, "v3", gmpy2.remove(v,3)[1], "square factors p>=5 up to", P, ":", hits[:5]); sys.stdout.flush()
