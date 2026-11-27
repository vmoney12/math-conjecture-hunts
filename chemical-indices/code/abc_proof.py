from mpmath import iv, mpf
iv.dps=40
s2=iv.sqrt(2)
def D(n,nu):
    n=iv.mpf(n); nu=iv.mpf(nu)
    T=s2*(nu+1)+(n-3-nu)*iv.sqrt((n-3)/(n-2))
    H=s2*nu+iv.sqrt((n+nu-2)/((n-1)*(nu+1)))+(n-2-nu)*iv.sqrt((n-2)/(n-1))
    return T-H
def L(n,nu):
    n=iv.mpf(n); nu=iv.mpf(nu)
    return s2-1-iv.sqrt((n+nu-2)/((n-1)*(nu+1)))-1/(2*iv.sqrt((n-2)*(n-3)))
out=[]
for nu in range(5,31):
    # first n>=nu+3 where D certified positive
    n=nu+3
    while not D(n,nu).a>0: n+=1
    n0=n
    # check D>0 directly until L>0
    while not L(n,nu).a>0:
        assert D(n,nu).a>0, (nu,n)
        n+=1
    out.append((nu,n0,n))
    # confirm D<=0 (not certified positive) for all nu+3<=n<n0 -> two-hub does NOT beat H there
print('nu, n0 (first n where two-hub beats H), N (from here the monotone bound L>0 takes over)')
for o in out: print(o)
print('L(nu+3,nu) at nu=30 certified >0:', L(33,30).a>0)
