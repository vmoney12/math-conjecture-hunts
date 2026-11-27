# Local dual certificate for the balanced formula, regime A of band D.
# For every tree with p=n-k>=3 internal vertices:
#   EUS(T) - (sqrt3/2)k = sum_v [ (sqrt3/2) d_v^2 + l_v phi(d_v) ] + sum_{internal edges} delta
# Group each internal vertex that is not a leaf of the internal tree T' ("centre", t>=2) with the
# T'-leaves hanging on it (each T'-leaf keeps the delta of its one internal edge).
# If every group has slack >= 0 against alpha + beta(d-2) + gamma*l, then
#   EUS(T) >= (sqrt3/2)k + alpha p + beta (k-2) + gamma k  for all such trees.
import sys
from mpmath import mp, mpf, sqrt
mp.dps=50
s3=sqrt(3)
f=lambda a,b: sqrt(mpf(a)**2+mpf(b)**2+mpf(a)*b)
phi=lambda d: f(1,d)-s3/2*(d+1)
dl=lambda a,b: f(a,b)-s3/2*(a+b)
def dual(D):
    g=phi(D+1); rhs1=s3/2*(D+1)**2; rhs2=s3/2*D**2+(D-1)*phi(D)+dl(D,D+1)-g*(D-1)
    b=rhs1-rhs2; a=rhs1-b*(D-1); return a,b,g
EMAX=int(sys.argv[1]) if len(sys.argv)>1 else 300
for D in range(2,17):
    a,b,g=dual(D)
    s=lambda d,e: s3/2*d*d+(d-1)*phi(d)+dl(d,e)-a-b*(d-2)-g*(d-1)
    mins={}
    for e in range(2,EMAX):
        vals=[(s(d,e),d) for d in range(2,EMAX)]; mins[e]=min(vals)
    tight=[];fail=[];minpos=None
    for e in range(2,EMAX):
        m,dm=mins[e]; mneg=min(m,0)
        for t in range(2,e+1):
            cen=s3/2*e*e+(e-t)*phi(e)-a-b*(e-2)-g*(e-t)
            for kind,j in (('nonstar',t-1),('star',t)):
                val=cen+j*mneg
                if abs(val)<mpf(10)**-35: tight.append((kind,e,t,j if mneg<0 else 0,dm if mneg<0 else None))
                elif val<0: fail.append((kind,e,t,float(val)))
                elif minpos is None or val<minpos[0]: minpos=(val,kind,e,t)
    # tail: for e>=EMAX, cen+t*mneg >= s3/2 e^2 - a - b(e-2) - |g-phi stuff| ... check monotone growth at the end
    print('D',D,'tight groups:',sorted(set((k_,e,t) for k_,e,t,_,_ in tight))[:8], '... count',len(tight))
    print('   leaf-type minima m(e) for e=D,D+1,D+2:',[(e,float(mins[e][0]),mins[e][1]) for e in (D,D+1,D+2)])
    print('   smallest positive slack',float(minpos[0]),minpos[1:],'  failures',len(fail),fail[:3])
