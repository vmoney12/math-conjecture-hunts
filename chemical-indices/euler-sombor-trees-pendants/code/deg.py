import sys, math
from collections import Counter
def g6(s):
    n=ord(s[0])-63; bits=[]
    for c in s[1:]:
        v=ord(c)-63
        for b in range(5,-1,-1): bits.append((v>>b)&1)
    E=[];t=0
    for j in range(1,n):
        for i in range(j):
            if bits[t]: E.append((i,j))
            t+=1
    return n,E
for n in range(10,21):
    for line in open(f'tk_{n}.txt'):
        f=line.split(); k=int(f[3]); ex=f[9]
        if k<=(n+2)/2 or k<3: continue
        N,E=g6(ex); d=[0]*N
        for a,b in E: d[a]+=1;d[b]+=1
        ds=Counter(x for x in d if x>1); m=Counter(tuple(sorted((d[a],d[b]))) for a,b in E)
        print(n,k,'cnt',f[7],'deg',dict(sorted(ds.items())),'m',dict(sorted(m.items())))
