# Su, AIMS Math 10(11) (2025) 27677-27695: min (Thm 3.1/5.1) and max (Thm 4.1/4.2, 5.2/5.3) over trees with n vertices and s segments.
import glob, collections, math
from math import sqrt, pi
IDX={
 '1 recip sum-conn sqrt(x+y)':lambda x,y:sqrt(x+y),
 '2 Sombor':lambda x,y:sqrt(x*x+y*y),
 '3 reduced Sombor':lambda x,y:sqrt((x-1)**2+(y-1)**2),
 '4 Euler Sombor':lambda x,y:sqrt(x*x+y*y+x*y),
 '5a third Sombor sqrt2*pi*(x2+y2)/(x+y)':lambda x,y:sqrt(2)*pi*(x*x+y*y)/(x+y),
 '5b third Sombor sqrt(2pi)*(x2+y2)/(x+y)':lambda x,y:sqrt(2*pi)*(x*x+y*y)/(x+y),
 '6 fourth Sombor':lambda x,y:pi/2*((x*x+y*y)/(x+y))**2,
 '7a diminished sqrt(x2+y2)/(x+y)':lambda x,y:sqrt(x*x+y*y)/(x+y),
 '7b diminished sqrt((x2+y2)/(x+y))':lambda x,y:sqrt((x*x+y*y)/(x+y)),
 '8 elliptic (x+y)sqrt(x2+y2)':lambda x,y:(x+y)*sqrt(x*x+y*y),
}
MINIDX=[k for k in IDX if not k.startswith('8')]
MAXB=['2 Sombor','3 reduced Sombor','4 Euler Sombor']
def claimed_min(f,n,s):
    F=lambda a,b:f(a,b)
    if s%2==1:
        if 3<=s and 3*s<=2*n-5: return (s+3)/2*(F(1,2)+F(2,3))+(s-3)/2*F(3,3)+(2*n-3*s-5)/2*F(2,2)
        if 3*s>=2*n-5 and s<=n-2: return (n-s-1)*F(1,2)+(3*s-2*n+5)/2*F(1,3)+(n-s-1)*F(2,3)+(s-3)/2*F(3,3)
    else:
        if 4<=s<=10 and n-3*s/2-3>=0: return (s/2+2)*F(1,2)+(s-4)*F(2,3)+(6-s/2)*F(2,4)+(s/2-2)*F(3,4)+(n-3*s/2-3)*F(2,2)
        if 12<=s and 3*s<=2*n-6: return (s/2+2)*(F(1,2)+F(2,3))+(s/2-6)*F(3,3)+4*F(3,4)+(n-3*s/2-3)*F(2,2)
        if 3*s>=2*n-6 and s<=n-2 and s>=12: return (n-s-1)*(F(1,2)+F(2,3))+(3*s/2-n+3)*F(1,3)+(s/2-6)*F(3,3)+4*F(3,4)
    return None
def claimed_maxB(f,n,s): return f(1,2)+(s-1)*f(1,s)+(n-s-2)*f(2,2)+f(2,s)
def claimed_maxC(f,n,s):
    if n<=2*s: return (n-s-1)*(f(1,2)+f(2,s))+(2*s-n+1)*f(1,s)
    if n==2*s+1: return s*(f(1,2)+f(2,s))
    return s*(f(1,2)+f(2,s))+(n-2*s-1)*f(2,2)
data=collections.defaultdict(set)
for fn in glob.glob('/home/user/ci/diam/t_*.txt'):
    for L in open(fn):
        t=list(map(int,L.split())); n=t[0]; pr=tuple(t[2:])
        cnt=collections.Counter()
        for p in pr: cnt[p//100]+=1; cnt[p%100]+=1
        n2=cnt[2]//2; s=n-n2-1
        if 3<=s<=n-2: data[(n,s)].add(pr)
print('pairs (n,s):',len(data),' n range',min(k[0] for k in data),max(k[0] for k in data))
def val(f,pr): return sum(f(p//100,p%100) for p in pr)
for name,f in IDX.items():
    bad=[];nocase=0;ok=0
    for (n,s),S in sorted(data.items()):
        if name in MINIDX:
            c=claimed_min(f,n,s); m=min(S,key=lambda pr:val(f,pr)); mv=val(f,m)
            if c is None: nocase+=1; continue
            if mv<c-1e-9: bad.append(('MIN',n,s,round(c,6),round(mv,6),collections.Counter((p//100,p%100) for p in m)))
            elif abs(mv-c)>1e-9: bad.append(('MIN-UNATTAINED',n,s,c,mv))
            else: ok+=1
        if name in MAXB or name.startswith('8'):
            c=(claimed_maxB if name in MAXB else claimed_maxC)(f,n,s); M=max(S,key=lambda pr:val(f,pr)); Mv=val(f,M)
            if Mv>c+1e-9: bad.append(('MAX',n,s,round(c,6),round(Mv,6),collections.Counter((p//100,p%100) for p in M)))
            elif abs(Mv-c)>1e-9: bad.append(('MAX-UNATTAINED',n,s,c,Mv))
    kinds=collections.Counter(b[0] for b in bad)
    print(f"{name:42s} min-ok {ok} no-case {nocase} failures {dict(kinds)}")
    for b in bad[:3]: print('    ',b)
