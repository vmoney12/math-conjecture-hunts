# Single-edge toggles (add or delete, keeping connectivity) from the best dumbbell, one representative per vertex-class pair.
import sys; sys.path.insert(0,'.')
from wlc import WLc, dumbbell_edges
from dumbf import WLd
n=int(sys.argv[1])
best=max((WLd(a,n-a-l+1,l),a,n-a-l+1,l) for l in range(1,n) for a in range(1,n) if n-a-l+1>=a)
w0,a,b,l=best
nn,E,path=dumbbell_edges(a,b,l); Es=set(map(tuple,map(sorted,E)))
s=a+l-1
def cls(x):
    if x==0: return ('u',)
    if x<a: return ('A',)
    if x==s: return ('v',)
    if x>s: return ('B',)
    return ('p',x-a+1)
reps={}
for x in range(n):
    c=cls(x); reps.setdefault(c,[]).append(x)
classes=list(reps)
tests=[]
for i,c1 in enumerate(classes):
    for c2 in classes[i:]:
        if c1==c2:
            if len(reps[c1])<2: continue
            x,y=reps[c1][0],reps[c1][1]
        else: x,y=reps[c1][0],reps[c2][0]
        tests.append((c1,c2,(min(x,y),max(x,y))))
print('n',n,'best dumbbell a b l',a,b,l,'W',w0,'class-pair toggles',len(tests),flush=True)
assert WLc(n,E)==w0
res=[]
for c1,c2,e in tests:
    if e in Es: EE=[f for f in Es if f!=e]
    else: EE=list(Es)+[e]
    w=WLc(n,EE)
    if w<0: continue  # disconnected
    res.append((w-w0,c1,c2,'del' if e in Es else 'add'))
res.sort(reverse=True)
for r in res[:5]: print(' top', r)
print('improving toggles:',sum(1 for r in res if r[0]>0),flush=True)
