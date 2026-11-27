# second code path: C evaluator (APSP + min endpoint distance) over every dumbbell (a<=b, l>=1) at n, vs K_n by C and by formula
import sys; sys.path.insert(0,'.')
from wlc import WLc, dumbbell_edges
from dumbf import kn
from math import comb
for n in map(int,sys.argv[1:]):
    E=[(i,j) for i in range(n) for j in range(i+1,n)]
    wk=WLc(n,E); assert wk==kn(n)
    best=(-1,None); cnt=0
    for l in range(1,n):
        for a in range(1,n):
            b=n-a-l+1
            if b<a: continue
            nn,EE,_=dumbbell_edges(a,b,l); assert nn==n
            if len(EE)<2: continue
            w=WLc(n,EE); cnt+=1
            if w>best[0]: best=(w,(a,b,l))
    print(n,'K_n',wk,'dumbbells checked',cnt,'best',best,'K_n - best =',wk-best[0],flush=True)
