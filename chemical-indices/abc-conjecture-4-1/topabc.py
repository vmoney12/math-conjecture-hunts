import ci, numpy as np, sys, heapq
n=int(sys.argv[1]); m=int(sys.argv[2]); key=sys.argv[3] if len(sys.argv)>3 else 'ABC'
best=[]; tot=0
for a in ci.stream(f'nauty-geng -c {n} {m}:{m} -q', fast=True, chunk=500000):
    tot+=len(a); v=a[key]; idx=np.argsort(-v)[:5]
    best=sorted(best+[(float(v[i]),a['g6'][i].decode(),int(a['MAXD'][i]),int(a['MIND'][i])) for i in idx],reverse=True)[:5]
print(n,m,'nu=',m-n+1,'graphs',tot,'top',best,flush=True)
