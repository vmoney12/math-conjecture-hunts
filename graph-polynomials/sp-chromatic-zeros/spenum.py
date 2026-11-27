# Enumerate two-terminal series-parallel graphs by number of edges, deduped by the ratio a:b, where
# a = colourings with s,t given the same colour (per colour), b = per ordered pair of distinct colours.
# Edge: (0,1). Parallel: (a1a2, b1b2). Series: (a1a2+(q-1)b1b2, a1b2+b1a2+(q-2)b1b2).
# Chromatic polynomial = q*(a+(q-1)b). We record nonzero roots q != 1 (after dividing out (q-1)^k).
import sys, numpy as np, random
M=int(sys.argv[1])
P=(1<<61)-1; pts=[random.randrange(10**6,P) for _ in range(3)]
def mul(x,y):
    if not x or not y: return []
    r=[0]*(len(x)+len(y)-1)
    for i,u in enumerate(x):
        if u:
            for j,v in enumerate(y): r[i+j]+=u*v
    return r
def add(x,y):
    r=[0]*max(len(x),len(y))
    for i,u in enumerate(x): r[i]+=u
    for i,u in enumerate(y): r[i]+=u
    while r and r[-1]==0: r.pop()
    return r
Q1=[-1,1]; Q2=[-2,1]
def ev(x,t): 
    s=0
    for c in reversed(x): s=(s*t+c)%P
    return s
def key(a,b):
    # projective class of (a:b) via cross-ratio-free hashing: a(t)/b(t) mod P at random t
    out=[]
    for t in pts:
        A,B=ev(a,t),ev(b,t)
        out.append((A*pow(B,P-2,P))%P if B else -1)
    return tuple(out)
levels={1:[([],[1])]}; seen={key([],[1])}
best=[]  # (|q-1|, q, m, kind)
def zeros(a,b):
    z=add(a,mul(Q1,b))
    while len(z)>1 and sum(z)==0:  # divide by (q-1)
        # synthetic division
        n=len(z)-1; r=[0]*n; acc=0
        for i in range(n,0,-1): acc=acc+z[i]; r[i-1]=acc
        z=r
    while z and z[0]==0: z=z[1:]
    if len(z)<=1: return []
    return np.roots(np.array(z[::-1],dtype=float))
tot=0
for m in range(2,M+1):
    new=[]
    for i in range(1,m//2+1):
        j=m-i
        L1=levels[i]; L2=levels[j]
        for x,(a1,b1) in enumerate(L1):
            for y,(a2,b2) in enumerate(L2):
                if i==j and y<x: continue
                for kind in (0,1):
                    if kind==0: a=mul(a1,a2); b=mul(b1,b2)
                    else:
                        bb=mul(b1,b2); a=add(mul(a1,a2),mul(Q1,bb)); b=add(add(mul(a1,b2),mul(b1,a2)),mul(Q2,bb))
                    k=key(a,b)
                    if k in seen: continue
                    seen.add(k); new.append((a,b))
    levels[m]=new; tot+=len(new)
    mins=[]
    for a,b in new:
        r=zeros(a,b)
        for q in r:
            d=abs(q-1)
            if d<0.6: best.append((d,complex(q),m))
    best.sort(key=lambda t:t[0]); best=best[:30]
    print(m,len(new),'closest to 1 so far:',[ (round(d,5), complex(round(q.real,5),round(q.imag,5)), mm) for d,q,mm in best[:4]],flush=True)
