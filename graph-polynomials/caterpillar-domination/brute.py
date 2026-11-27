import itertools
bad=0; tot=0
for line in open('dump9.txt'):
    p=line.split(); seq=list(map(int,p[1].split(','))); D=list(map(int,p[2:]))
    adj={}; k=len(seq); n=k+sum(seq); nxt=k
    for i in range(n): adj[i]=set()
    for i in range(k-1): adj[i].add(i+1); adj[i+1].add(i)
    for i,a in enumerate(seq):
        for _ in range(a): adj[i].add(nxt); adj[nxt].add(i); nxt+=1
    cnt=[0]*(n+1)
    for mask in range(1<<n):
        ok=all((mask>>v)&1 or any((mask>>u)&1 for u in adj[v]) for v in range(n))
        if ok: cnt[bin(mask).count('1')]+=1
    tot+=1
    if cnt!=D: bad+=1; print("MISMATCH",seq,cnt,D)
print("checked",tot,"mismatches",bad)
