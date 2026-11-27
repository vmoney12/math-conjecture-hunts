# Steepest descent with subtree moves, keeping max degree >= 4; reports best R2 vs path for each n.
import subprocess, sys
from fractions import Fraction
sys.setrecursionlimit(10000)
from skel import build, par, ev, pathR
def maxdeg(e,n):
    d=[0]*n
    for u,v in e: d[u]+=1; d[v]+=1
    return max(d)
def neighbours(edges,n):
    res=[]
    for i,(u,v) in enumerate(edges):
        rest=edges[:i]+edges[i+1:]
        adj=[[] for _ in range(n)]
        for a,b in rest: adj[a].append(b); adj[b].append(a)
        side={v}; st=[v]
        while st:
            x=st.pop()
            for y in adj[x]:
                if y not in side: side.add(y); st.append(y)
        for w in range(n):
            if w not in side and w!=u: res.append(rest+[(w,v)])
    return res
def descend(e,n):
    cur=Fraction(*ev([(e,n)])[0])
    while True:
        nb=[t for t in neighbours(e,n) if maxdeg(t,n)>=4]
        vals=[Fraction(*x) for x in ev([(t,n) for t in nb])]
        j=min(range(len(vals)),key=lambda k:vals[k])
        if vals[j]<cur: cur,e=vals[j],nb[j]
        else: return cur,e
sk=[('A','a1'),('A','a2'),('A','B'),('B','b1'),('B','b2'),('B','C'),('C','c1'),('C','c2')]
for n in map(int,sys.argv[1:]):
    rest=n-3; per=rest//6; L=[per,per,1,per,per,1,per,per]
    legs=[0,1,3,4,6,7]
    for j in range(rest-6*per): L[legs[j]]+=1
    e,nn=build(sk,L); assert nn==n
    v,e2=descend(e,n); p=pathR(n)
    print(n,'best',float(v),'path',float(p),'BEATS' if v<p else 'no','diff*n %+.4f'%float((v-p)*n), par(e2,n),flush=True)
