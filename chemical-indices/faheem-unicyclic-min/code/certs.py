# Exact dual certificates for min SO / ESO over unicyclic graphs with l leaves.
# For each certificate: f(x,y) >= a + b(1/x+1/y) + g*L(x,y) + z*R(x,y) for all integer 1<=x<=y, (x,y)!=(1,1),
# where L = [x=1]+[y=1], z <= 0 and R is the row of a valid inequality  sum_e R(e) <= rhs.
# Then f-index(G) >= (a+b) n + g l + z*rhs.
from mpmath import iv, mp
import sympy as sp
s2,s5,s10,s13=sp.sqrt(2),sp.sqrt(5),sp.sqrt(10),sp.sqrt(13)
def ESO(x,y): return (x+y)*sp.sqrt(x*x+y*y)
def SO(x,y): return sp.sqrt(x*x+y*y)
R0=lambda x,y:0
Rpaths=lambda x,y: sp.Integer(int((x,y) in ((1,2),(2,2)))) - sp.Rational(int(x==2)+int(y==2),2)   # m12+m22-n2 <= 0
Rcore=lambda x,y: sp.Integer(int(x>=3 and y>=3))                                                    # m_{>=3,>=3} <= l-1 (l<=2)
C={
 'ESO-A (n>=3l)':dict(f=ESO,a=30*s13-40*s2,b=48*s2-30*s13,g=4*s10+10*s13-24*s2,z=0,R=R0,rhs=0),
 'ESO-B (2l<=n<=3l)':dict(f=ESO,a=90*s2-20*s13,b=30*s13-108*s2,g=4*s10+54*s2-20*s13,z=0,R=R0,rhs=0),
 'SO-A (n>=3l)':dict(f=SO,a=5*s2,b=-3*s2,g=s5+s13-3*s2,z=5*s2-2*s13,R=Rpaths,rhs=0),
 'SO-B (2l<=n<=3l)':dict(f=SO,a=9*s2-2*(s5+s13-s10),b=3*(s5+s13-s10)-9*s2,g=3*s10+3*s2-2*s5-2*s13,z=None,R=Rpaths,rhs=0),
 'SO-small (l<=2)':dict(f=SO,a=6*s13-10*s2,b=12*s2-6*s13,g=s5+3*s13-8*s2,z=5*s2-2*s13,R=Rcore,rhs='l-1'),
}
c=C['SO-B (2l<=n<=3l)']; c['z']=sp.nsimplify(2*(c['a']+sp.Rational(5,6)*c['b']-s13))
Y=14
iv.dps=40
for name,c in C.items():
    z=sp.simplify(c['z']); assert float(z)<=1e-15, (name,float(z))
    tight=[]; minpos=None
    for y in range(1,Y+1):
        for x in range(1,y+1):
            if x==1 and y==1: continue
            L=int(x==1)+int(y==1)
            r=c['f'](x,y)-(c['a']+c['b']*(sp.Rational(1,x)+sp.Rational(1,y))+c['g']*L+z*c['R'](x,y))
            r=sp.nsimplify(sp.expand(r))
            # exact zero test, else interval sign
            if sp.simplify(r)==0: tight.append((x,y)); continue
            rv=iv.mpf(str(sp.N(r,50)))  # 50-digit value; check sign with margin
            v=sp.N(r,50)
            assert v>0, (name,x,y,v)
            minpos=v if minpos is None or v<minpos else minpos
    # tail: for y>Y, f(x,y)>=y (SO) or y^2+y (ESO); RHS <= a + g + |z|*max|R| since b<0 and L<=1 for (x,y)!=(1,1) with y>=2
    assert float(c['b'])<0
    rhs_bound=float(c['a'])+max(float(c['g']),0)+abs(float(z))*1.0
    fmin=(Y+2)*(Y+1) if c['f'] is ESO else Y+1   # ESO(x,y)>=(1+y)y, SO(x,y)>=y
    tail_ok = fmin>rhs_bound
    print(f"{name}: z={float(z):+.6f}  tight types {tight}; min slack elsewhere (y<={Y}) {float(minpos):.5f}; tail y>{Y}: f>={fmin} > {rhs_bound:.3f}: {tail_ok}")
