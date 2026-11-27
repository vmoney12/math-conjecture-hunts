# exact G^{(m)} for a tree given as 1-indexed parent array; polynomial as dict exponent-tuple -> coeff
# exponent tuple: (|A_1|..|A_m|, d, e(A_1)..e(A_m))
import sys
from collections import defaultdict
def poly(par, m):
    n=len(par); p=[x-1 for x in par]
    L=2*m+1
    def unit(i):  # vertex in state i
        e=[0]*L
        if i>0: e[i-1]=1
        return {tuple(e):1}
    def mul(a,b):
        r=defaultdict(int)
        for ea,ca in a.items():
            for eb,cb in b.items():
                r[tuple(x+y for x,y in zip(ea,eb))]+=ca*cb
        return dict(r)
    def add(a,b):
        r=defaultdict(int,a)
        for e,c in b.items(): r[e]+=c
        return dict(r)
    def edgew(s,t):
        e=[0]*L
        if s==0 and t==0: pass
        elif s==t: e[m+1+s-1]=1
        else: e[m]=1
        return {tuple(e):1}
    f=[[unit(s) for s in range(m+1)] for v in range(n)]
    for v in range(n-1,0,-1):
        u=p[v]
        for s in range(m+1):
            acc={}
            for t in range(m+1): acc=add(acc,mul(edgew(s,t),f[v][t]))
            f[u][s]=mul(f[u][s],acc)
    tot={}
    for s in range(m+1): tot=add(tot,f[0][s])
    return {e:c for e,c in tot.items() if c}
if __name__=='__main__':
    # star K_{1,3}: paper Example 2.3, exponents (x,y,z)
    st=poly([0,1,1,1],1)
    exp={(4,0,3):1,(3,3,0):1,(3,1,2):3,(2,2,1):3,(2,2,0):3,(1,3,0):1,(1,1,0):3,(0,0,0):1}
    print('star example matches paper:', st==exp)
