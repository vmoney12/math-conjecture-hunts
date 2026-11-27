import gmpy2
def seq(N,p):
    a=[0]
    for n in range(N): a.append(((pow(2,n,p)-1)*a[-1]+pow(2,n*(n+1)//2,p))%p)
    return a   # a[n] = A340881(n), n>=1
bad=[]; cnt=0; minper={}
for p in range(3,6000):
    if not gmpy2.is_prime(p): continue
    cnt+=1; L=2*(p-1); N=4*L+10
    a=seq(N+L,p)
    for n in range(1,N):
        if a[n+L]!=a[n]: bad.append((p,n)); break
print('A340881: purely periodic mod p with period dividing 2(p-1), from n=1: odd primes <6000:',cnt,'breaks',bad[:30])
