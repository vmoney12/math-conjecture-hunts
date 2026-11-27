import sys
NMAX=int(sys.argv[1]); L=int(sys.argv[2])
def g6(n,E):
    adj=set((min(u,v),max(u,v)) for u,v in E)
    bits=[1 if (i,j) in adj else 0 for j in range(n) for i in range(j)]
    while len(bits)%6: bits.append(0)
    return chr(63+n)+''.join(chr(63+int(''.join(map(str,bits[k:k+6])),2)) for k in range(0,len(bits),6))
import itertools
spl=[()]+[(a,) for a in range(0,6)]+[(a,b) for a in range(0,6) for b in range(a,6)]
decs=[(p,sp) for p in range(0,7) for sp in spl]
size=[2*p+sum(2*j+1 for j in sp) for p,sp in decs]
out=0
def emit(combo):
    global out
    rots=[combo[i:]+combo[:i] for i in range(L)]; rots+=[tuple(reversed(r)) for r in rots]
    if combo!=min(rots): return
    E=[(i,(i+1)%L) for i in range(L)]; nxt=L
    for i,c in enumerate(combo):
        p,sp=decs[c]
        for _ in range(p): E+=[(i,nxt),(nxt,nxt+1)]; nxt+=2
        for s in sp:
            hub=nxt; E.append((i,hub)); nxt+=1
            for _ in range(s): E+=[(hub,nxt),(nxt,nxt+1)]; nxt+=2
    print(g6(nxt,E)); out+=1
def rec(combo,n):
    if len(combo)==L: emit(tuple(combo)); return
    for c in range(len(decs)):
        if n+size[c]<=NMAX: rec(combo+[c],n+size[c])
rec([],L)
print(out,file=sys.stderr)
