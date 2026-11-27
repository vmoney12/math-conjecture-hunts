from mpmath import mp, mpf, sqrt
mp.dps=40
sig={0:[0,1],1:[0,1,0,0]}
lam2=1-sqrt(3); r=(3+sqrt(3))/3; f0=1/r
def dl(p): z=p.count(0); return z-f0*len(p)
dec={b:[(sig[b][:i],sig[b][i]) for i in range(len(sig[b]))] for b in sig}
NEG=mpf(-10)**9
Wmax={0:mpf(0),1:NEG}; Wmin={0:mpf(0),1:-NEG}
for j in range(0,150):
    nm={};nn={}
    for b in sig:
        nm[b]=max(lam2**j*dl(p)+Wmax[c] for p,c in dec[b] if Wmax[c]>NEG/2) if any(Wmax[c]>NEG/2 for p,c in dec[b]) else NEG
        nn[b]=min(lam2**j*dl(p)+Wmin[c] for p,c in dec[b] if Wmin[c]<-NEG/2) if any(Wmin[c]<-NEG/2 for p,c in dec[b]) else -NEG
    Wmax,Wmin=nm,nn
    if j in (10,20,40,80,149): print(j, r*(Wmax[0]+1-f0), r*(Wmin[0]+1-f0))
