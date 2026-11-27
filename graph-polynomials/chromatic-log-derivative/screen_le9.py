import sys, numpy as np
def to_power(n,a):
    p=np.zeros(n+1,dtype=object); p[0]=0
    for k in range(1,n+1):
        if a[k-1]==0: continue
        f=[1]
        for j in range(k):
            g=[0]*(len(f)+1)
            for i,c in enumerate(f): g[i+1]+=c; g[i]-=j*c
            f=g
        for i,c in enumerate(f): p[i]+=a[k-1]*c
    return [int(x) for x in p]
LAM=np.concatenate([np.linspace(0.02,6,1500),np.linspace(6.05,40,700)])
def scan(p):
    r=np.roots(np.array(p[::-1],dtype=float))
    H=np.exp(-np.outer(LAM,r)).sum(axis=1).real
    hm=float(H.min())
    worst=-np.inf
    for k in (2,3,4,5,6,8,10,13,16,20,25,30,40,50,60,80,100,130,160,200):
        X=-np.linspace(0.02,max(3,k/1.5),1500)
        D=r[None,:]-X[:,None]; m=np.abs(D).min(axis=1)
        S=np.exp(-k*(np.log(D)-np.log(m)[:,None])).sum(axis=1).real
        worst=max(worst,float(-S.min()))
    return hm,worst
if __name__=="__main__":
    best=[]; cnt=0; fails=0
    for line in open(sys.argv[1]):
        t=list(map(int,line.split())); n=t[0]; a=t[1:]
        p=to_power(n,a); hm,w=scan(p); cnt+=1
        if hm<0 or w>0: fails+=1; print("FAIL",n,a,hm,w)
        best.append((hm,n,a))
    best.sort()
    print("polys",cnt,"fails",fails)
    for b in best[:5]: print("smallest h",b)
