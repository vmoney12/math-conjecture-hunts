# Same as eccds.py, larger n, memory-light: integer-rounded spectra, np.unique on rows, two rounding offsets.
import sys, numpy as np
from eccds_lib import adj_batch, ecc_batch
N0,N1,mode=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
for n in range(N0,N1+1):
    M=1<<(n-2); W=np.empty((M,n))
    for s in range(0,M,16384):
        idx=np.arange(s,min(M,s+16384))
        bits=((idx[:,None]>>np.arange(n-3,-1,-1))&1).astype(np.int8)
        seqs=np.concatenate([bits,np.ones((len(idx),1),dtype=np.int8)],1)
        W[s:s+len(idx)]=np.linalg.eigvalsh(ecc_batch(adj_batch(n,seqs),mode))
    out=[]
    for off in (0.0,0.5):
        K=np.floor(W*1e6+off).astype(np.int64)
        u,inv,cnt=np.unique(K,axis=0,return_inverse=True,return_counts=True)
        out.append(int((cnt>1).sum()))
    gap=None
    print(f"n={n} mode={mode} graphs={M} cospectral classes (two roundings): {out}",flush=True)
