from zpy import zz, spider
P={1:(1,0)}
for a in range(2,31): P[a]=zz(spider([a-1]))
def parts(n,m=None):
    if m is None: m=n
    if n==0: yield []; return
    for k in range(min(n,m),0,-1):
        for r in parts(n-k,k): yield [k]+r
for n in range(9,31):
    s=zz(spider([3,3,n-7]))[1] if n>=8 else None; s2=zz(spider([1,1,n-3]))[1]
    best=0;bp=None
    for p in parts(n):
        if len(p)<2: continue
        z0=1;z1=0
        for a in p:
            a0,a1=P[a]; z1=z1*a0+z0*a1; z0=z0*a0
        if z1>best: best,bp=z1,p
    print(n,"Z0,Z1(path)",P[n],"[P3,P3,P%d]"%(n-7),s,"[P1,P1,P%d]"%(n-3),s2,"best disconnected",best,bp, "ok" if best<s else "FOREST >=")
