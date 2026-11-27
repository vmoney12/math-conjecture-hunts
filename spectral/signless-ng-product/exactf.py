from mpmath import mp, mpf, sqrt, findroot, diff
mp.dps=40
f=lambda a: 2*(1-a)*(mpf(1)/2+a+sqrt(1+4*a-4*a*a)/2)
a=findroot(lambda a: diff(f,a), mpf('0.164'))
print('alpha*',a); print('f(alpha*)',f(a)); t=mpf(5)/18*(4+sqrt(14)); print('paper',t,'f(1/6)',f(mpf(1)/6)); print('diff',f(a)-t)
# exact P(n,k)
def P(n,k):
    n=mpf(n);k=mpf(k)
    return (n/2+k-1+sqrt(n*n+4*n*k-4*n-4*k*k+4)/2)*2*(n-k-1)
for n in [60,600,6000,60000,600000]:
    best=max(range(1,n),key=lambda k:P(n,k)) if n<=6000 else None
    if best is None:
        k0=int(a*n); best=max(range(k0-3,k0+4),key=lambda k:P(n,k))
    k6=round(n/6)
    print(n,'best k',best,'ratio',P(n,best)/n**2,'k=n/6',P(n,k6)/n**2)
