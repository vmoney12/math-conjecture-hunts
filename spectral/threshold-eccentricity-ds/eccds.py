# Threshold survey (arXiv 2610.22838) Open Problem 15.7: are connected threshold graphs determined by their
# eccentricity spectrum (among threshold graphs)? Both definitions: standard (keep d iff d = min{e(u),e(v)})
# and the survey's (keep d iff d = max{e(u),e(v)}). Creation sequence b_2..b_n (vertex 1 has no bit), connected iff b_n = 1.
import sys, numpy as np, itertools
from collections import defaultdict
def adj_batch(n, seqs):
    # seqs: (B, n-1) array of bits for vertices 2..n
    B=len(seqs); A=np.zeros((B,n,n))
    for j in range(1,n):
        dom=seqs[:,j-1].astype(bool)
        A[dom,j,:j]=1; A[dom,:j,j]=1
    return A
def ecc_batch(A,mode):
    n=A.shape[1]; I=np.eye(n)
    D=np.where(A>0,1.0,2.0)*(1-I)              # connected threshold: diameter <= 2
    e=np.where((A.sum(2)==n-1),1.0,2.0)       # eccentricity
    f=np.minimum(e[:,:,None],e[:,None,:]) if mode=='min' else np.maximum(e[:,:,None],e[:,None,:])
    return np.where(D==f,D,0.0)*(1-I)
NMAX=int(sys.argv[1])
for n in range(3,NMAX+1):
    allseq=np.array(list(itertools.product([0,1],repeat=n-2)),dtype=np.int8).reshape(-1,n-2)
    seqs=np.concatenate([allseq,np.ones((len(allseq),1),dtype=np.int8)],1)
    res={}
    for mode in ['min','max']:
        groups=defaultdict(list)
        for s in range(0,len(seqs),20000):
            sb=seqs[s:s+20000]; w=np.linalg.eigvalsh(ecc_batch(adj_batch(n,sb),mode))
            for k,row in enumerate(np.round(w,6)):
                groups[tuple(row)].append(''.join(map(str,sb[k])))
        coll=[g for g in groups.values() if len(g)>1]
        res[mode]=coll
    print(f"n={n} connected threshold graphs={len(seqs)}  cospectral classes: standard={len(res['min'])} survey={len(res['max'])}",flush=True)
    for mode in ['min','max']:
        for g in res[mode][:3]: print(f"   {mode}: {g[:6]}",flush=True)
