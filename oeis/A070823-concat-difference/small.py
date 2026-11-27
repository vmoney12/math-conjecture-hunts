import gmpy2
from gmpy2 import mpz
a=[None,mpz(0),mpz(1)]
for n in range(3,21):
    x,y=a[n-1],a[n-2]; a.append(mpz(abs(int(str(x)+str(y))-int(str(y)+str(x)))))
P=10**7
s=bytearray([1])*(P+1); s[0]=s[1]=0
for i in range(2,int(P**0.5)+1):
    if s[i]: s[i*i::i]=bytearray(len(range(i*i,P+1,i)))
pr=[i for i in range(5,P+1) if s[i]]
for n in range(13,21):
    v=a[n]; h=[p for p in pr if v%p==0]
    sq=[p for p in h if v%(p*p)==0]
    print(n, "prime factors 5..1e7:", h, "squares:", sq, flush=True)
