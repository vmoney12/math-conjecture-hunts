# Exact two-stream search for odd-L cycle blow-ups whose transmission profile has exactly two unit steps.
# Stream A = levels k near 0, stream B = levels m+k near the antipode (L = 2m+1, L a multiple of the base period P).
# Exact equations (from Delta^2 of T; D(h,j) has second difference 2 at h=j and -1 at h=j+m, j+m+1):
#  EA(a): 2X_a - Z_a - Z_{a+1} + Y_{a+1} - 2Y_a + Y_{a-1} = gA(a)
#  EB(u): 2Z_u - X_u - X_{u-1} + V_{u+1} - 2V_u + V_{u-1} = gB(u)
# X,Y = change of (w,s) in stream A; Z,V = change in stream B; g = steps of the profile.
# Usage: python3 autom.py "base types" TARGET WMAX
import sys
from collections import deque
base=sys.argv[1].split(); TARGET=int(sys.argv[2]); WMAX=int(sys.argv[3]); DMAX=int(sys.argv[4]) if len(sys.argv)>4 else 99
TY={"1":(1,0),"K2":(2,1),"2K1":(2,2),"K3":(3,2),"3K1":(3,4),"K4":(4,3),"C4":(4,4),"2K2":(4,5),"4K1":(4,6),"K5":(5,4),"C5":(5,6),"5K1":(5,8)}
P=len(base); bw=[TY[b][0] for b in base]; bs=[TY[b][1] for b in base]
types=[]
for w in range(1,WMAX+1):
    for r in range(0,w):
        if (w*r)%2==0: types.append((w,2*(w-1)-r))
valid=set(types)
def name(w,s):
    r=2*(w-1)-s
    return {(1,0):"1",(2,1):"K2",(2,2):"2K1"}.get((w,s), f"R{w}.{r}")
shift=(P-1)//2
rb=lambda w,s: 2*(w-1)-s
if max(rb(bw[i],bs[i])+bw[i-1]+bw[(i+1)%P] for i in range(P))>DMAX: print("base degree too high"); sys.exit()
# products allowed for the two steps
if TARGET==3: prodsets={(1,2),(2,1)}
else: prodsets=None
def okprods(pd,pu):
    return pd*1+pu*1==TARGET if prodsets is None else (pd,pu) in prodsets
# state: (ph, X1,X0,Y1,Y0,Z1,V1,V0, dAprev,dBprev, usedD,usedU) where X1=X_{k-1}(last),X0=X_{k-2}; ph = phase of last index k-1
# plus record products of D and U steps (pD,pU), 0 if unused
best=None
for phi in range(P):
    start=(phi,0,0,0,0,0,0,0,0,0,0,0,0)
    par={start:None}; dq=deque([start]); found=None
    while dq and found is None:
        st=dq.popleft()
        ph,X1,X0,Y1,Y0,Z1,Z0,V1,V0,dAp,dBp,pD,pU=st
        k=(ph+1)%P  # phase of new index
        wA1=bw[ph]+X1; wB1=bw[(ph+shift)%P]+Z1
        pm=(ph-1)%P
        rA1=rb(bw[ph]+X1,bs[ph]+Y1); rB1=rb(wB1,bs[(ph+shift)%P]+V1)
        wA0=bw[pm]+X0; wB0=bw[(pm+shift)%P]+Z0
        for (wa,sa) in types:
            Xk=wa-bw[k]; Yk=sa-bs[k]
            if rA1+wA0+wa>DMAX: continue
            for dA in (0,-1,1):
                if dA==-1 and pD: continue
                if dA==1 and pU: continue
                prodA=wA1*wa
                gA=dA-dAp
                Zk=2*X1-Z1+Yk-2*Y1+Y0-gA
                wb=bw[(k+shift)%P]+Zk
                if wb<1 or wb>WMAX: continue
                if rB1+wB0+wb>DMAX: continue
                for dB in (0,-1,1):
                    if dB!=0 and dB==dA: continue
                    if dB==-1 and pD: continue
                    if dB==1 and pU: continue
                    gB=dB-dBp
                    Vk=-2*Z1+X1+X0+2*V1-V0+gB
                    sb=bs[(k+shift)%P]+Vk
                    if (wb,sb) not in valid: continue
                    prodB=wB1*wb
                    nD,nU=pD,pU
                    for d,pr in ((dA,prodA),(dB,prodB)):
                        if d==-1: nD=pr
                        if d==1: nU=pr
                    if nD and nU and not okprods(nD,nU): continue
                    if (nD and nD>=TARGET) or (nU and nU>=TARGET): continue
                    ns=(k,Xk,X1,Yk,Y1,Zk,Z1,Vk,V1,dA,dB,nD,nU)
                    if ns in par: continue
                    par[ns]=(st,(wa,sa),(wb,sb),dA,dB)
                    if Xk==X1==Yk==Y1==Zk==Z1==Vk==V1==0 and dA==0 and dB==0 and nD and nU:
                        found=ns; break
                    dq.append(ns)
                if found: break
            if found: break
    print("phase",phi,"states",len(par),"found",found is not None)
    if found:
        seqA=[];seqB=[];cur=found
        while par[cur] is not None:
            prev,ta,tb,dA,dB=par[cur]; seqA.append((ta,dA)); seqB.append((tb,dB)); cur=prev
        seqA.reverse(); seqB.reverse()
        print(" A:", ' '.join(name(*t)+("v" if d==-1 else "^" if d==1 else "") for t,d in seqA))
        print(" B:", ' '.join(name(*t)+("v" if d==-1 else "^" if d==1 else "") for t,d in seqB))
        print(" start phase", phi, "len", len(seqA))
        best=(phi,seqA,seqB); break
