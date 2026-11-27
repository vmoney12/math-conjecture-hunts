# Independent check (Python sieve, separate from r.gp): divisor counts by sieve, then
# (1) a(n) for n <= 2000 directly from the definition, (2) primes p <= X with C4(p-1) <= pi(p-1).
import sys
X=int(sys.argv[1])
d=[0]*(X+1)
for i in range(1,X+1):
    for j in range(i,X+1,i): d[j]+=1
cnt={}; first={}
for m in range(1,X+1):
    c=cnt.get(d[m],0)
    if c not in first: first[c]=m
    cnt[d[m]]=c+1
a=[first[n] for n in range(1,2001)]
print("a(1..15)",a[:15])
print("prime terms a(n), n<=2000:",[v for v in a if d[v]==2])
c4=0; pc=0; bad=[]; mn=None
for x in range(1,X+1):
    if d[x]==2:
        if c4<=pc: bad.append(x)
        pc+=1
    elif d[x]==4: c4+=1
    if x>=1765:
        mn = c4-pc if mn is None else min(mn,c4-pc)
print("primes p<=%d with C4(p-1)<=pi(p-1):"%X,bad); print("min C4(x)-pi(x), 1765<=x<=X:",mn)
