import sys, numpy as np
sys.path.insert(0,'/home/user/gp/src/nrel')
from fractions import Fraction as Fr
def trim(p):
    while len(p)>1 and p[-1]==0: p.pop()
    return p
def deriv(p): return trim([i*p[i] for i in range(1,len(p))] or [0])
def rem(a,b):
    a=[Fr(x) for x in a]; b=[Fr(x) for x in b]
    while len(a)>=len(b) and any(a):
        c=a[-1]/b[-1]; s=len(a)-len(b)
        for i in range(len(b)): a[s+i]-=c*b[i]
        a.pop()
    return trim(a) if a else [Fr(0)]
def gcd(a,b):
    while not (len(b)==1 and b[0]==0): a,b=b,rem(a,b)
    return a
def div(a,b):
    a=[Fr(x) for x in a]; q=[Fr(0)]*(len(a)-len(b)+1)
    while len(a)>=len(b) and any(a):
        c=a[-1]/b[-1]; s=len(a)-len(b); q[s]=c
        for i in range(len(b)): a[s+i]-=c*b[i]
        a.pop()
    return trim(q)
def sv(xs):
    s=[x for x in xs if x!=0]; return sum(1 for i in range(len(s)-1) if (s[i]>0)!=(s[i+1]>0))
def exact_rr(p):
    p=trim([Fr(x) for x in p])
    while len(p)>1 and p[0]==0: p=p[1:]
    if len(p)<=2: return True
    g=gcd(p,deriv(p)); q=div(p,g) if len(g)>1 else p
    seq=[q,deriv(q)]
    while True:
        r=rem(seq[-2],seq[-1])
        if len(r)==1 and r[0]==0: break
        seq.append([-x for x in r])
    neg=[s[-1]*(-1)**(len(s)-1) for s in seq]; pos=[s[-1] for s in seq]
    return sv(neg)-sv(pos)==len(q)-1
cur=None; npoly=0; flagged=0; bad=0
for line in sys.stdin:
    if line[0]=='G': cur=line.strip(); continue
    t=list(map(int,line.split())); k,j,c=t[0],t[1],t[2:]
    c=trim(list(c))
    while len(c)>1 and c[0]==0: c=c[1:]
    npoly+=1
    if len(c)<=2: continue
    r=np.roots(c[::-1])
    if np.max(np.abs(r.imag)/np.maximum(1,np.abs(r)))>1e-7:
        flagged+=1
        if not exact_rr(c): bad+=1; print('NONRR',cur,k,j,*t[2:],flush=True)
print('polys',npoly,'flagged',flagged,'nonRR',bad,file=sys.stderr)
