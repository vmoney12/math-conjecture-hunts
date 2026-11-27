import sys, itertools
f=sys.argv[1]; K=int(sys.argv[2]) if len(sys.argv)>2 else 3
W=[l.strip() for l in open(f) if l.strip()]
n=len(W[0])
for k in range(1,K+1):
    best=(0,None)
    for S in itertools.combinations(range(n),k):
        for drops in itertools.product('012',repeat=k):
            c=sum(1 for w in W if all(w[j]!=d for j,d in zip(S,drops)))
            if c>best[0]: best=(c,(S,drops))
    print(f,len(W),"n=%d"%(n-k),best[0],best[1])
