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
