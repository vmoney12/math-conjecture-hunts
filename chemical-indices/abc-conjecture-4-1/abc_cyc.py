import load, numpy as np
from math import sqrt
def abc_H(n,nu):
    # star S_n with centre c (deg n-1); leaf u joined to nu other leaves
    # degrees: c: n-1, u: nu+1, nu leaves: 2, remaining n-2-nu leaves: 1
    t=0
    f=lambda a,b: sqrt((a+b-2)/(a*b))
    t+=f(n-1,nu+1)+nu*f(n-1,2)+(n-2-nu)*f(n-1,1)+nu*f(nu+1,2)
    return t
for n in range(5,11):
    a=load.load(f'conn{n}.bin') if n<10 else load.load('conn10_*.bin')
    for nu in range(1,n-2):
        m=n+nu-1; b=a[a['M']==m]
        mx=b['ABC'].max(); arg=b[b['ABC']>mx-1e-9]
        h=abc_H(n,nu)
        flag='  <-- H not max' if mx>h+1e-9 else ''
        print(n,nu,'max',round(mx,6),'H',round(h,6),'#argmax',len(arg),arg['g6'][0].decode(),'degs maxd/mind',int(arg['MAXD'][0]),int(arg['MIND'][0]),flag)
