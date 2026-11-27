# local search for graphs on n vertices whose independence polynomial has a root with large real part
import numpy as np, random, sys, itertools
n=int(sys.argv[1]); seed=int(sys.argv[2]); iters=int(sys.argv[3])
random.seed(seed)
pairs=list(itertools.combinations(range(n),2))
def ipoly(adj):
    c=[0]*(n+1)
    def rec(avail,k):
        c[k]+=1
        while avail:
            v=(avail&-avail).bit_length()-1; avail&=avail-1
            rec(avail&~adj[v],k+1)
    rec((1<<n)-1,0)
    while c[-1]==0: c.pop()
    return c
def score(adj):
    c=ipoly(adj)
    if len(c)<6: return -1.0,c   # alpha<=4 gives degree<=4; alpha<=3 always stable
    return np.roots(c[::-1]).real.max(),c
best_overall=(-9,None,None)
while iters>0:
    p=random.uniform(0.3,0.8)
    adj=[0]*n
    for a,b in pairs:
        if random.random()<p: adj[a]|=1<<b; adj[b]|=1<<a
    s,c=score(adj); stall=0
    while stall<400 and iters>0:
        iters-=1
        k=random.randint(1,2); flips=random.sample(pairs,k)
        for a,b in flips: adj[a]^=1<<b; adj[b]^=1<<a
        s2,c2=score(adj)
        if s2>=s: 
            if s2>s: stall=0
            else: stall+=1
            s,c=s2,c2
        else:
            for a,b in flips: adj[a]^=1<<b; adj[b]^=1<<a
            stall+=1
    if s>best_overall[0]:
        best_overall=(s,c,[(a,b) for a,b in pairs if adj[a]>>b&1])
        print("n=%d best maxRe %.6f I=%s"%(n,s,c),flush=True)
        if s>0: print("EDGES",best_overall[2],flush=True)
