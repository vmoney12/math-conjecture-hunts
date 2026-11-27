# MILP: is there a blow-up of C_L (levels K1, K2, 2K1, K3, 3K1) with Mostar index exactly P?
import sys, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
L=int(sys.argv[1]); P=int(sys.argv[2]); TL=float(sys.argv[3]) if len(sys.argv)>3 else 300
TY=[("1",1,0),("K2",2,1),("2K1",2,2),("K3",3,2),("3K1",3,4)]; NT=len(TY)
D=lambda a,b: min(abs(a-b),L-abs(a-b))
# variables: x[h,t] (L*NT), p[h], q[h], b[h], c[h]
X=lambda h,t: h*NT+t; base=L*NT; Pv=lambda h: base+h; Qv=lambda h: base+L+h; Bv=lambda h: base+2*L+h; Cv=lambda h: base+3*L+h
nv=base+4*L; M=3*L*L; K=9*M
rows=[];lo=[];hi=[]
def add(r,l,u): rows.append(r); lo.append(l); hi.append(u)
for h in range(L):
    r=np.zeros(nv); r[[X(h,t) for t in range(NT)]]=1; add(r,1,1)
def Trow(h):
    r=np.zeros(nv)
    for j in range(L):
        for t in range(NT): r[X(j,t)]+=D(h,j)*TY[t][1]
    for t in range(NT): r[X(h,t)]+=TY[t][2]
    return r
for h in range(L):
    g=(h+1)%L; r=Trow(h)-Trow(g); r[Pv(h)]-=1; r[Qv(h)]+=1; add(r,0,0)
    r=np.zeros(nv); r[Pv(h)]=1; r[Bv(h)]=-M; add(r,-np.inf,0)
    r=np.zeros(nv); r[Qv(h)]=1; r[Bv(h)]=M; add(r,-np.inf,M)
    for t in range(NT):
        for u in range(NT):
            ww=TY[t][1]*TY[u][1]
            # c_h - ww*(p+q) >= -K(2 - x_ht - x_gu)  and <= K(2 - ...)
            r=np.zeros(nv); r[Cv(h)]=1; r[Pv(h)]-=ww; r[Qv(h)]-=ww; r[X(h,t)]-=K; r[X(g,u)]-=K; add(r,-2*K,np.inf)
            r=np.zeros(nv); r[Cv(h)]=1; r[Pv(h)]-=ww; r[Qv(h)]-=ww; r[X(h,t)]+=K; r[X(g,u)]+=K; add(r,-np.inf,2*K)
r=np.zeros(nv); r[[Cv(h) for h in range(L)]]=1; add(r,P,P)
# break rotation symmetry a little: level 0 is a single vertex
lb=np.zeros(nv); ub=np.full(nv,np.inf)
for h in range(L):
    for t in range(NT): ub[X(h,t)]=1
    ub[Bv(h)]=1; ub[Pv(h)]=M; ub[Qv(h)]=M; ub[Cv(h)]=P
lb[X(0,0)]=1
res=milp(np.zeros(nv),constraints=LinearConstraint(np.array(rows),lo,hi),integrality=np.ones(nv),bounds=Bounds(lb,ub),options={"time_limit":TL})
print("status",res.status,res.message)
if res.x is not None and res.status==0:
    seq=[TY[max(range(NT),key=lambda t:res.x[X(h,t)])][0] for h in range(L)]
    sys.path.insert(0,"."); from cyclib import mo_cycle
    print("L",L,"seq"," ".join(seq),"check",mo_cycle(seq)[:2])
