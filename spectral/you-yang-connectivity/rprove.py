import sympy as sp, numpy as np
x,y,z,t=sp.symbols('x y z t',nonnegative=True)
def R(n,k,i,t):
    b=n-k-i; sig=2*n+k-4; pi=4*i*b+2*(k-2)*(n-1)
    return k/(n-2+t)+((i-1)/(i+k-2+t) if (i-1)!=0 else 0)+(b-1)/(b+k-2+t)+(sig+2*t)/(t**2+sig*t+pi)
# numeric check first
bad=0; mn=1e9
for n in range(4,121):
    for k in range(1,n-2):
        for i in range(2,(n-k)//2+1):
            for tt in [0,1e-3,0.1,0.5,1,2,5,10,30,100,1000]:
                d=R(n,k,i,tt)-R(n,k,1,tt)
                if d<=0: bad+=1
                mn=min(mn,d)
print('numeric fails',bad,'min',mn)
# symbolic: i=2+x, N=n-k=2i+y, k=1+z
i=2+x; k=1+z; N=2*i+y; n=N+k
expr=sp.together(R(n,k,i,t)-R(n,k,1,t))
num,den=sp.fraction(expr)
num=sp.expand(num); den=sp.expand(den)
P=sp.Poly(num,x,y,z,t); Dp=sp.Poly(den,x,y,z,t)
neg=[ (m,c) for m,c in zip(P.monoms(),P.coeffs()) if c<0]
negd=[ (m,c) for m,c in zip(Dp.monoms(),Dp.coeffs()) if c<0]
print('num terms',len(P.coeffs()),'negative',len(neg)); print(neg[:10])
print('den terms',len(Dp.coeffs()),'negative',len(negd)); print(negd[:5])
