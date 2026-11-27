# Enumerate connected cographs (unlabeled, via canonical cotrees) and record distance eigenvalues below -2.
import sys, numpy as np
from functools import lru_cache
from itertools import combinations_with_replacement
NMAX=int(sys.argv[1])
# objects: ('v',) single vertex; ('J', tuple(children)) join; ('U', tuple(children)) union. children sorted by repr.
conn={1:[('v',)]}; disc={1:[('v',)]}
def partitions(n, minpart=1, maxparts=None):
    # partitions of n into parts >=1, nonincreasing
    def rec(n, maxp):
        if n==0: yield (); return
        for p in range(min(n,maxp),0,-1):
            for rest in rec(n-p,p): yield (p,)+rest
    return rec(n,n)
def multisets(pools):
    # pools: list of (size, list of objects) for a partition; generate multisets respecting equal sizes
    pass
def gen(n, kind):
    # kind 'J': connected on n = join of >=2 parts each from disc (K1 or disconnected); kind 'U': union of >=2 parts from conn
    src = disc if kind=='J' else conn
    out=[]
    for part in partitions(n):
        if len(part)<2: continue
        # group equal sizes
        from collections import Counter
        cnt=Counter(part)
        groups=[]
        for s,c in sorted(cnt.items()):
            groups.append(list(combinations_with_replacement(range(len(src[s])),c)))
        def rec(i,acc):
            if i==len(groups): yield acc; return
            s=sorted(cnt.items())[i][0]
            for comb in groups[i]:
                yield from rec(i+1, acc+[src[s][j] for j in comb])
        for kids in rec(0,[]):
            out.append((kind, tuple(kids)))
    return out
def adj(obj):
    if obj[0]=='v': return np.zeros((1,1))
    mats=[adj(c) for c in obj[1]]
    n=sum(m.shape[0] for m in mats); A=np.zeros((n,n)) if obj[0]=='U' else np.ones((n,n))-np.eye(n)
    o=0
    for m in mats:
        k=m.shape[0]; A[o:o+k,o:o+k]=m; o+=k
    return A
def name(obj):
    if obj[0]=='v': return 'K1'
    return ('(' + (' v ' if obj[0]=='J' else ' + ').join(name(c) for c in obj[1]) + ')')
for n in range(2,NMAX+1):
    conn[n]=gen(n,'J'); disc[n]=gen(n,'U')
    best=-1e9; bo=None; cntbelow=0
    for g in conn[n]:
        A=adj(g); D=2*(np.ones((n,n))-np.eye(n))-A
        w=np.linalg.eigvalsh(D)
        below=w[w< -2-1e-7]
        if len(below):
            cntbelow+=1
            if below.max()>best: best=below.max(); bo=g
    print("n=%d connected=%d with_eig_below_-2=%d closest_below=%.6f at %s"%(n,len(conn[n]),cntbelow,best,name(bo) if bo else '-'),flush=True)
