from math import isqrt
def sq(m): return m>=0 and isqrt(m)**2==m
def reps(n):
    out=[]
    for x in range(isqrt(n)+1):
        for y in range(isqrt(n-x*x)+1):
            for z in range(isqrt(n-x*x-y*y)+1):
                r=n-x*x-y*y-z*z; w=isqrt(r)
                if w*w==r and z<w and sq(4*x*x+5*y*y+20*z*w): out.append((x,y,z,w))
    return out
for n in (3013,12052,3012,3014):
    R=reps(n); print(n,len(R),R[:5])
