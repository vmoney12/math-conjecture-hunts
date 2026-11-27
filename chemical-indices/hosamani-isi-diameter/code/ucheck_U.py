# Su, AIMS Math 2026, Thms 3.1-3.3: max over unicyclic graphs with diameter d (verbatim statements only).
import subprocess, collections, sys
from math import sqrt, pi
IDX0={'Sombor':lambda x,y:sqrt(x*x+y*y),'reduced Sombor':lambda x,y:sqrt((x-1)**2+(y-1)**2),
 'third Sombor a':lambda x,y:sqrt(2)*pi*(x*x+y*y)/(x+y),'third Sombor b':lambda x,y:sqrt(2)*pi*sqrt(x*x+y*y)/(x+y),
 'fourth Sombor':lambda x,y:pi/2*((x*x+y*y)/(x+y))**2,'Euler Sombor':lambda x,y:sqrt(x*x+y*y+x*y)}
for a in [0.5,0.6,0.7,0.8,0.9,0.95,0.99]: IDX0[f'general Sombor a={a}']=(lambda al:(lambda x,y:(x*x+y*y)**al))(a)
IDX={'ISI xy/(x+y)':lambda x,y:x*y/(x+y)} if len(sys.argv)>2 else IDX0
def ecount(E,n):
    d=[0]*n
    for a,b in E: d[a]+=1; d[b]+=1
    return d,tuple(sorted(collections.Counter(tuple(sorted((d[a],d[b]))) for a,b in E).items()))
def diam(E,n):
    A=[[] for _ in range(n)]
    for a,b in E: A[a].append(b); A[b].append(a)
    best=0
    for s0 in range(n):
        dist=[-1]*n; dist[s0]=0; q=[s0]
        for u in q:
            for v in A[u]:
                if dist[v]<0: dist[v]=dist[u]+1; q.append(v)
        best=max(best,max(dist))
    return best
def claimed(n,d):
    # build the stated extremal graph; return its edge pattern
    if d==2: E=[(0,1),(0,2),(1,2)]+[(0,k) for k in range(3,n)]
    elif d==3: E=[(0,1),(1,2),(0,2),(1,3)]+[(0,k) for k in range(4,n)]
    elif d>=4 and n>=d+2: E=[(i,i+1) for i in range(d)]+[(1,d+1),(3,d+1)]+[(1,k) for k in range(d+2,n)]   # U_{n,d}: w=d+1 adj v1,v3 (paper's v2,v4), n-d-2 pendants at v1 (paper's v2)
    else: return None
    assert diam(E,n)==d and len(E)==n, (n,d)
    return ecount(E,n)[1]
res=collections.defaultdict(list)
for n in range(4,int(sys.argv[1])+1):
    byd=collections.defaultdict(set)
    for gg in subprocess.run(f"nauty-geng -cq {n} {n}:{n}",shell=True,capture_output=True,text=True).stdout.split():
        nn=ord(gg[0])-63; bits=[]
        for ch in gg[1:]: v=ord(ch)-63; bits+=[(v>>t)&1 for t in range(5,-1,-1)]
        E=[];i0=0
        for j in range(1,nn):
            for i in range(j):
                if bits[i0]: E.append((i,j))
                i0+=1
        byd[diam(E,n)].add(ecount(E,n)[1])
    for d,S in byd.items():
        if not (d in (2,3) or (d>=4 and n>=d+2)): continue
        if d==2 and n<4 or d==3 and n<5: continue
        cp=claimed(n,d)
        for name,f in IDX.items():
            val=lambda pr:sum(c*f(a,b) for (a,b),c in pr)
            mx=max(S,key=val); cv=val(cp)
            res[name].append((n,d,cv,val(mx),mx, sum(1 for pr in S if abs(val(pr)-cv)<1e-9)))
for name in IDX:
    for r in res[name]: print(name, "n",r[0],"d",r[1],"claimed",round(r[2],6),"max",round(r[3],6),"BEATEN" if r[3]>r[2]+1e-9 else "ok", r[4] if r[3]>r[2]+1e-9 else "")
    L=res[name]; bad=[r for r in L if r[3]>r[2]+1e-9]; tie=[r for r in L if r[5]>1]
    print(f"{name:26s} cases {len(L)} claimed graph beaten {len(bad)}"+(f" first n={bad[0][0]} d={bad[0][1]} claimed {bad[0][2]:.5f} max {bad[0][3]:.5f} {bad[0][4]}" if bad else "")+f"; ties {len(tie)}")
