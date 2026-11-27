# brute force strong independence polynomial of the hypercomb for tiny n,l to validate comb.py
import itertools, sys
from comb import run
def comb_edges(n,l):
    V=0; E=[]
    def new(k):
        nonlocal V; r=list(range(V,V+k)); V+=k; return r
    s=new(n-1)
    t1,tn=new(1)[0],new(1)[0]
    for i in range(n):
        vs=[]
        if i>0: vs.append(s[i-1])
        if i<n-1: vs.append(s[i])
        if i==0: vs.append(t1)
        if i==n-1: vs.append(tn)
        vs+=new(l-len(vs)); E.append(vs)
    for v in s+[t1,tn]: E.append([v]+new(l-1))
    return V,E
for l in (3,4):
    res=dict(run(l,5))
    for n in (2,3,4):
        V,E=comb_edges(n,l); adj=[set() for _ in range(V)]
        for e in E:
            for a in e:
                for b in e:
                    if a!=b: adj[a].add(b)
        cnt=[0]*(V+1)
        def rec(i,cur,sz):
            if i==V: cnt[sz]+=1; return
            rec(i+1,cur,sz)
            if not (adj[i]&cur): rec(i+1,cur|{i},sz+1)
        rec(0,frozenset(),0)
        while cnt and cnt[-1]==0: cnt.pop()
        mine=[int(x) for x in res[n].coeffs()]
        print(l,n,"V",V,"edges",len(E),"match" if cnt==mine else ("DIFF",cnt,mine))
