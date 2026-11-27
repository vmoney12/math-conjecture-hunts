# Threshold survey OP 15.1 second part: cospectral pairs of connected threshold graphs for D^Q = Tr + D.
import numpy as np, itertools
from collections import defaultdict
from eccds_lib import adj_batch
for n in range(3,17):
    seqs=np.array([list(s)+[1] for s in itertools.product([0,1],repeat=n-2)],dtype=np.int8).reshape(-1,n-1)
    A=adj_batch(n,seqs); I=np.eye(n); D=np.where(A>0,1.0,2.0)*(1-I); Tr=D.sum(2)
    M=D+Tr[:,:,None]*I; w=np.linalg.eigvalsh(M)
    g=defaultdict(list)
    for k,row in enumerate(np.round(w,6)): g[tuple(row)].append(''.join(map(str,seqs[k])))
    c=[v for v in g.values() if len(v)>1]
    print(f"n={n}: {len(seqs)} connected threshold graphs, D^Q-cospectral classes {len(c)}"+(f", e.g. {c[0]}" if c else ""),flush=True)
