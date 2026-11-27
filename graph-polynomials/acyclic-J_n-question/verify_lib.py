"""Helpers shared with verify.py (same code, no checks run on import)."""
from fractions import Fraction as F
from itertools import combinations

def acyclic_poly(n, edges):
    adj=[0]*n
    for a,b in edges: adj[a]|=1<<b; adj[b]|=1<<a
    c=[0]*(n+1)
    for S in range(1<<n):
        verts=[v for v in range(n) if S>>v&1]
        e=sum(bin(adj[v]&S).count('1') for v in verts)//2
        # components by DFS
        seen=0; comp=0
        for v in verts:
            if seen>>v&1: continue
            comp+=1; stack=[v]; seen|=1<<v
            while stack:
                u=stack.pop(); nb=adj[u]&S&~seen
                while nb:
                    w=(nb&-nb).bit_length()-1; nb&=nb-1; seen|=1<<w; stack.append(w)
        if e==len(verts)-comp: c[len(verts)]+=1
    while c[-1]==0: c.pop()
    return c

def complement(n, edges):
    E=set(tuple(sorted(e)) for e in edges)
    return [(a,b) for a,b in combinations(range(n),2) if (a,b) not in E]

def J(n):
    # S_{n-4}: star on n-4 vertices (centre 0, leaves 1..n-5); C_4 on n-4..n-1
    E=[(0,i) for i in range(1,n-4)]
    c=list(range(n-4,n)); E+=[(c[0],c[1]),(c[1],c[2]),(c[2],c[3]),(c[3],c[0])]
    return complement(n,E)

def ev(p,x): return sum(F(a)*F(x)**i for i,a in enumerate(p))

def has_root_at_least(p, R):
    """Schur-Cohn on q(z)=p(Rz), exact.  True iff p has a root with |z| >= R (no roots on |z|=R assumed; raises if degenerate)."""
    q=[F(c)*F(R)**i for i,c in enumerate(p)]
    while len(q)>1:
        a0,ad=q[0],q[-1]
        if abs(a0)==abs(ad): raise ValueError("degenerate")
        if abs(a0)>abs(ad): return True
        rev=q[::-1]; q=[ad*q[i]-a0*rev[i] for i in range(len(q))][1:]
    return False

G9=[(0,3),(0,4),(0,5),(0,7),(0,8),(1,3),(1,5),(1,6),(1,7),(2,4),(2,5),(2,6),(2,7),(3,4),(3,6),(3,8),(4,6),(4,8),(5,7),(5,8),(7,8)]
G10=[(0,3),(0,6),(0,7),(0,9),(1,4),(1,6),(1,8),(1,9),(2,5),(2,7),(2,8),(3,6),(3,7),(3,9),(4,6),(4,8),(4,9),(5,7),(5,8),(6,9)]

