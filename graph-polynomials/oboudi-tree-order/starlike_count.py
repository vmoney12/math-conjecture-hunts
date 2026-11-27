import sys
from itertools import combinations
from order_lib import holds
from cert import fail_cert
from starlike_lib import Istar, parts
nmax=int(sys.argv[1])
rev=inc=tot=0; firsts=[]
for order in range(5,nmax+1):
    allstar={}   # for Conj 1 restricted to starlike trees of this order (any max degree)
    for k in range(3,order):
        T=list(parts(order+k-1,k,order+k-1))
        for t in T: allstar[t]=Istar(t)
        for A,B in combinations(T,2):      # A >lex B; Conj 3 says T(B) > T(A)
            tot+=1
            a,b=allstar[A],allstar[B]
            if holds(b,a) and a!=b: continue
            assert fail_cert(b,a) is not None
            rev+=1
            if len(firsts)<5: firsts.append((order,A,B))
    S=list(allstar.items())
    ninc=0
    for (s,p),(t,q) in combinations(S,2):
        if p!=q and not holds(p,q) and not holds(q,p):
            assert fail_cert(p,q) is not None and fail_cert(q,p) is not None, (s,t)
            ninc+=1; inc+=1
            if ninc<=2: print('  starlike incomparable at order',order,s,t,flush=True)
    print('order %d: Conj3 pairs so far %d, failures so far %d; incomparable starlike pairs at this order %d'%(order,tot,rev,ninc),flush=True)
print('first failures',firsts)
