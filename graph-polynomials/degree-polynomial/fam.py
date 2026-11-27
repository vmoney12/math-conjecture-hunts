import numpy as np, mpmath as mp
def ratio(coef_low_high, n):
    r=np.roots(np.array(coef_low_high[::-1],dtype=float))
    r=r[np.abs(r)>1e-12]
    v=np.log(np.abs(r)) - np.abs(np.angle(r))/np.pi*np.log(n-1)
    return float(np.exp(v.max()))
for n in [10,20,50,100,200,400,800]:
    if n%2==0:
        c=[0]*n; c[n-1]=1; c[2]=n-2; c[1]=1   # K1,n-1 plus matching
        a=ratio(c,n)
    c=[0]*(n-1); c[n-2]=1; c[1]=n-2; c[0]=1   # star K1,n-2 plus isolated vertex
    b=ratio(c,n)
    print(n, "hub+matching", a if n%2==0 else None, "star+isolated", b)
