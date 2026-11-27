import sys, numpy as np, networkx as nx, math
from math import floor, ceil, sqrt
n=int(sys.argv[1])
lo=n//2; hi=ceil((1-1/sqrt(5))*n)
import subprocess
out=subprocess.run(['nauty-gentreeg','-q',str(n)],capture_output=True).stdout.split(b'\n')
cnt=0; bad=[]
hist={}
for line in out:
    if not line: continue
    G=nx.from_sparse6_bytes(line) if line.startswith(b':') else nx.from_graph6_bytes(line)
    D=np.array(nx.floyd_warshall_numpy(G),dtype=float)
    ev=np.linalg.eigvalsh(D)
    c=np.poly(-ev)  # coefficients of prod (x+ev)= det(xI + D)?? use |delta_k|
    # det(D - xI) coefficients: magnitudes equal to coefficients of prod(x - ev) up to sign
    c=np.poly(ev)[::-1]  # c[k] = coeff of x^k in prod(x-ev)
    d=[abs(c[k])/2**(n-k-2) for k in range(n-1)]
    p=int(np.argmax(d))
    hist[p]=hist.get(p,0)+1
    cnt+=1
    if p<lo or p>hi: bad.append((p,line.decode()))
print(n,cnt,'range',lo,hi,'hist',sorted(hist.items()),'bad',len(bad))
for b in bad[:5]: print(b)
