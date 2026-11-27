# Lower-bound certificate for regime B of Problem 3.1.1 (min Euler-Sombor over trees with k leaves).
# EUS = (s3/2)k + sum_v [(s3/2)d_v^2 + l_v phi(d_v)] + sum_{T' edges} delta.
# Split each T'-edge's delta: high-low edge -> all to the high end; otherwise half each.
# Requirement per vertex v: value(v) >= alpha + beta(d-2) + gamma*l + lam*[high] - (lam/2)*#high nbrs (if v high).
# Summing: EUS >= (s3/2)k + alpha p + beta(k-2) + gamma k + lam*(#high - e_high) >= ... + lam (high set induces a forest, nonempty).
from mpmath import mp, mpf, sqrt
mp.dps=50
s3=sqrt(3)
f=lambda a,b: sqrt(mpf(a)**2+mpf(a)*b+mpf(b)**2)
dl=lambda a,b: f(a,b)-s3/2*(a+b)
phi=lambda d: dl(1,d)
def params(D):
    d1=dl(D,D+1); beta=s3/2*(2*D+1)+(D-1)*d1; alpha=s3/2*D*D-beta*(D-2)
    return alpha,beta,phi(D),2*d1,d1
def check(D,DMAX=400):
    a,b,g,lam,d1=params(D); worst=[]; fails=[]
    for d in range(2,D+1):
        for l in range(0,d):
            S=s3/2*d*d+l*phi(d)-a-b*(d-2)-g*l
            worst.append((S,'low',d,l))
            if S< -mpf(10)**-30: fails.append(('low',d,l,float(S)))
    for d in range(D+1,DMAX):
        for l in range(0,d):
            t=d-l
            H=s3/2*d*d+l*phi(d)+t*d1-a-b*(d-2)-g*l-lam
            worst.append((H,'high',d,l))
            if H< -mpf(10)**-30: fails.append(('high',d,l,float(H)))
    tight=[w for w in worst if abs(w[0])<mpf(10)**-30]
    pos=sorted([w for w in worst if w[0]>mpf(10)**-30])[:3]
    return fails,tight,pos
for D in range(3,18):
    fails,tight,pos=check(D, 200 if D<10 else 120)
    print('D',D,'fails',len(fails),fails[:3],'tight',[(t[1],t[2],t[3]) for t in tight][:4],'...',len(tight),'min pos',[(float(p[0]),p[1],p[2],p[3]) for p in pos[:2]])
