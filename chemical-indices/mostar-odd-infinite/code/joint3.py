# Joint MILP: gadget A, block X (P levels) repeated a times, gadget B, block Y (P levels, its own types) repeated a+d times,
# for several a at once, all with Mostar index exactly TARGET. Levels: K1, K2, 2K1, K3, 3K1.
import sys, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
gA=int(sys.argv[1]); gB=int(sys.argv[6]); P=int(sys.argv[2]); A=list(map(int,sys.argv[3].split(","))); TARGET=int(sys.argv[4]); TL=float(sys.argv[5]); g=gA+gB; d=int(sys.argv[7])
TY=[("1",1,0),("K2",2,1),("2K1",2,2),("K3",3,2),("3K1",3,4)]; NT=len(TY)
nsh=(g+2*P)*NT
CUR=[0]
def lvl(h):
    a=CUR[0]
    if h<gA: return h
    h-=gA
    if h<P*a: return g+h%P
    h-=P*a
    if h<gB: return gA+h
    h-=gB
    return g+P+h%P
blocks=[]; nv=nsh
for a in A:
    L=g+P*(2*a+d); blocks.append((L,nv,a)); nv+=4*L
rows=[];lo=[];hi=[]
def add(r,l,u): rows.append(r); lo.append(l); hi.append(u)
X=lambda i,t: i*NT+t
for i in range(g+2*P):
    r=np.zeros(nv); r[[X(i,t) for t in range(NT)]]=1; add(r,1,1)
ub=np.full(nv,np.inf); lb=np.zeros(nv); ub[:nsh]=1
for L,off,aa in blocks:
    CUR[0]=aa
    D=lambda a,b: min(abs(a-b),L-abs(a-b)); M=3*L*L; K=9*M
    Pv=lambda h: off+h; Qv=lambda h: off+L+h; Bv=lambda h: off+2*L+h; Cv=lambda h: off+3*L+h
    def Trow(h):
        r=np.zeros(nv)
        for j in range(L):
            for t in range(NT): r[X(lvl(j),t)]+=D(h,j)*TY[t][1]
        for t in range(NT): r[X(lvl(h),t)]+=TY[t][2]
        return r
    Tr=[Trow(h) for h in range(L)]
    for h in range(L):
        gg=(h+1)%L; r=Tr[h]-Tr[gg]; r[Pv(h)]-=1; r[Qv(h)]+=1; add(r,0,0)
        r=np.zeros(nv); r[Pv(h)]=1; r[Bv(h)]=-M; add(r,-np.inf,0)
        r=np.zeros(nv); r[Qv(h)]=1; r[Bv(h)]=M; add(r,-np.inf,M)
        for t in range(NT):
            for u in range(NT):
                ww=TY[t][1]*TY[u][1]; i1=lvl(h); i2=lvl(gg)
                r=np.zeros(nv); r[Cv(h)]=1; r[Pv(h)]-=ww; r[Qv(h)]-=ww; r[X(i1,t)]-=K; r[X(i2,u)]-=K; add(r,-2*K,np.inf)
                r=np.zeros(nv); r[Cv(h)]=1; r[Pv(h)]-=ww; r[Qv(h)]-=ww; r[X(i1,t)]+=K; r[X(i2,u)]+=K; add(r,-np.inf,2*K)
        ub[Bv(h)]=1; ub[Pv(h)]=M; ub[Qv(h)]=M; ub[Cv(h)]=TARGET
    r=np.zeros(nv); r[[Cv(h) for h in range(L)]]=1; add(r,TARGET,TARGET)
res=milp(np.zeros(nv),constraints=LinearConstraint(np.array(rows),lo,hi),integrality=np.ones(nv),bounds=Bounds(lb,ub),options={"time_limit":TL})
print("gA",gA,"gB",gB,"P",P,"d",d,"A",A,"target",TARGET,"status",res.status)
if res.x is not None and res.status==0:
    lev=[TY[max(range(NT),key=lambda t:res.x[X(i,t)])][0] for i in range(g+2*P)]
    print("gadgetA"," ".join(lev[:gA]),"| gadgetB"," ".join(lev[gA:g]),"| X"," ".join(lev[g:g+P]),"| Y"," ".join(lev[g+P:]))
    sys.path.insert(0,"."); from cyclib import mo_cycle
    for a in range(0,14):
        seq=lev[:gA]+lev[g:g+P]*a+lev[gA:g]+lev[g+P:]*(a+d); m,n,_=mo_cycle(seq); print("  a",a,"L",len(seq),"n",n,"Mo",m)
