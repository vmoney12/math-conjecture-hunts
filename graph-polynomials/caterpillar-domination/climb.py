import random, sys, time
def dom(seq):
    n=len(seq)+sum(seq); A=[0]*(n+1); B=[0]*(n+1); C=[0]*(n+1); B[0]=1
    from math import comb
    for a in seq:
        S=[A[j]+B[j]+C[j] for j in range(n+1)]
        bin_=[comb(a,i) for i in range(a+1)]
        nA=[0]*(n+1)
        for j in range(n+1):
            if S[j]:
                for i,c in enumerate(bin_):
                    if j+1+i<=n: nA[j+1+i]+=S[j]*c
        if a>=1:
            nB=[0]*(n+1)
            for j in range(n+1-a): nB[j+a]=A[j]+B[j]
            nC=[0]*(n+1)
        else: nB=A[:]; nC=B[:]
        A,B,C=nA,nB,nC
    return [A[j]+B[j] for j in range(n+1)]
def score(seq):
    D=dom(seq); n=len(D)-1; g=next(j for j,v in enumerate(D) if v)
    hi=(g+n)//2+1
    return min(D[j]*D[j]/(D[j-1]*D[j+1]) for j in range(g+1,hi)), D
def neighbours(seq):
    out=[]
    for i in range(len(seq)):
        for d in (-1,1):
            s=seq[:]; s[i]+=d
            if s[i]>=0: out.append(s)
        s=seq[:i]+[0]+seq[i:]; out.append(s)
        if len(seq)>2: out.append(seq[:i]+seq[i+1:])
    return [s for s in out if s and s[0]>=1 and s[-1]>=1]
random.seed(int(sys.argv[1])); T=float(sys.argv[2]); NMAX=int(sys.argv[3])
t0=time.time(); best=(9,None)
while time.time()-t0<T:
    k=random.randint(3,NMAX//2); seq=[random.choice([0,0,1,2,3,5]) for _ in range(k)]; seq[0]=max(seq[0],1); seq[-1]=max(seq[-1],1)
    cur,_=score(seq)
    while time.time()-t0<T:
        nb=[s for s in neighbours(seq) if len(s)+sum(s)<=NMAX]
        sc=[(score(s)[0],s) for s in nb]
        if not sc: break
        m=min(sc)
        if m[0]<cur-1e-15: cur,seq=m
        else: break
    if cur<best[0]:
        best=(cur,seq); print("best",cur,seq,"n",len(seq)+sum(seq),flush=True)
        if cur<1: print("FAIL FOUND",seq,score(seq)[1],flush=True)
print("final",best)
