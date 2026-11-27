# Exact R2 for skeleton trees with integer segment lengths, compare with the path, optimise leg lengths by coordinate search.
import subprocess, itertools, sys
from fractions import Fraction
def build(skel, L):
    nodes={}; e=[]; k=[0]
    def node(a):
        if a not in nodes: nodes[a]=k[0]; k[0]+=1
        return nodes[a]
    for (a,b),l in zip(skel,L):
        u=node(a); prev=u
        for i in range(l-1): v=k[0]; k[0]+=1; e.append((prev,v)); prev=v
        w=node(b); e.append((prev,w))
    return e,k[0]
def par(e,n):
    adj=[[] for _ in range(n)]
    for u,v in e: adj[u].append(v); adj[v].append(u)
    order=[0]; idx={0:0}; p=[0]; h=0
    while h<len(order):
        x=order[h]; h+=1
        for y in adj[x]:
            if y not in idx: idx[y]=len(order); order.append(y); p.append(idx[x]+1)
    return ' '.join(map(str,p))
def ev(trees):
    inp='\n'.join(par(e,n) for e,n in trees)+'\n'
    out=subprocess.run(['./r2v','p','v'],input=inp,capture_output=True,text=True).stdout
    return [(int(l.split()[1]),int(l.split()[2])) for l in out.split('\n') if l.startswith('V ')]
def pathR(n): return Fraction((n-3)*(n-2),n*(n+1))
def opt(skel, internal, n, start=None):
    legs=[i for i in range(len(skel)) if i not in internal]
    L=[1]*len(skel)
    rest=n-1-len(internal)  # edges on legs... total edges n-1
    per=rest//len(legs)
    for i in legs: L[i]=per
    for j in range(rest-per*len(legs)): L[legs[j]]+=1
    cur=Fraction(*ev([build(skel,L)])[0])
    improved=True
    while improved:
        improved=False; cands=[]
        for i in legs:
            for j in legs:
                if i!=j and L[i]>1:
                    M=L[:]; M[i]-=1; M[j]+=1; cands.append(M)
        vals=[Fraction(*v) for v in ev([build(skel,M) for M in cands])]
        b=min(range(len(vals)),key=lambda t:vals[t])
        if vals[b]<cur: cur=vals[b]; L=cands[b]; improved=True
    return cur,L
tops={
 '43':([('A','a1'),('A','a2'),('A','a3'),('A','B'),('B','b1'),('B','b2')],{3}),
 '343':([('A','a1'),('A','a2'),('A','B'),('B','b1'),('B','b2'),('B','C'),('C','c1'),('C','c2')],{2,5}),
 '4 with two deg-3':([('A','a1'),('A','a2'),('A','B'),('B','b1'),('B','b2'),('A','C'),('C','c1'),('C','c2')],{2,5}),
 '44':([('A','a1'),('A','a2'),('A','a3'),('A','B'),('B','b1'),('B','b2'),('B','b3')],{3}),
}
ns=[int(x) for x in sys.argv[1:]] or [22,30,40,60,80,100]
for name,(sk,internal) in tops.items():
    for n in ns:
        v,L=opt(sk,internal,n)
        p=pathR(n)
        print('%-18s n=%d R2=%.6f path=%.6f n*(R-path)=%+.4f %s legs %s'%(name,n,float(v),float(p),float((v-p)*n),'BEATS PATH' if v<p else '',L),flush=True)
