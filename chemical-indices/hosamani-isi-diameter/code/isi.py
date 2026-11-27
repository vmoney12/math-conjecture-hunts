import glob, collections, subprocess
f=lambda x,y:x*y/(x+y)
def tstar(n,d): D=n-d+1; return (n-d)*f(1,D)+(d-3)*f(2,2)+f(2,D)+f(1,2)
data=collections.defaultdict(list)
for fn in sorted(glob.glob('t_*.txt')):
    for L in open(fn):
        t=list(map(int,L.split())); n,d=t[0],t[1]
        if d>=3 and n>=d+3: data[(n,d)].append(tuple((p//100,p%100) for p in t[2:]))
bad=[]
for (n,d),L in sorted(data.items()):
    best=max(L,key=lambda pr:sum(f(a,b) for a,b in pr)); bv=sum(f(a,b) for a,b in best)
    if bv>tstar(n,d)+1e-9: bad.append((n,d,tstar(n,d),bv,collections.Counter(best)))
print('trees: T* beaten in',len(bad),'of',len(data))
for b in bad[:6]: print(b)
