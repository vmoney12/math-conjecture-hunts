# Star-shaped internal tree: centre (hub) joined to p-1 carriers; carriers get balanced degrees.
# Compares with the balanced formula (uni.py) for p = 4..60 and k up to 60p.
import math
exec(open('uni.py').read().split('bad=0')[0])
f=lambda a,b: math.sqrt(a*a+b*b+a*b)
found=0
for p in range(4,61):
    q=p-1
    for k in range(p,60*p):
        n=p+k; F,reg=formula(n,k); S=k+2*(p-1); best=None
        for h in range(q,S):
            rest=S-h
            if rest<2*q: break
            c=rest//q; r=rest%q
            v=(h-q)*f(1,h)+(q-r)*((c-1)*f(1,c)+f(h,c))+r*(c*f(1,c+1)+f(h,c+1))
            if best is None or v<best[0]: best=(v,h,c,r)
        if best[0]<F-1e-9:
            found+=1; print('BEATS p',p,'k',k,'n',n,'star',best[0],'formula',F,reg,'diff',best[0]-F,'hub',best[1],'carriers',best[2],best[3])
print('found',found)
