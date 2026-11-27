from cg import *
import sys
a=int(sys.argv[1]); out=[]; labels=[]
def barbell_j(a,j,l,leaf=None):
    g=CG()
    for t in 'AB':
        if a-j>0: g.c(t+'R',a-j)
        g.c(t+'J',j)
        if a-j>0: g.e(t+'R',t+'J')
    path=[f'p{i}' for i in range(1,l+1)]
    for p in path: g.c(p)
    for x,y in zip(path,path[1:]): g.e(x,y)
    g.e('AJ',path[0]); g.e('BJ',path[-1])
    if leaf:
        for i,where in enumerate(leaf): g.c(f'L{i}'); g.e(f'L{i}',where)
    return g
specs=[]
for l in (2,3,4,6):
    for j in (1,2,3):
        specs.append((f"j={j} l={l}",barbell_j(a,j,l)))
for l in (3,4,6):
    specs.append((f"j=1 l={l} leaf on p1,p{l}",barbell_j(a,1,l,['p1',f'p{l}'])))
    specs.append((f"j=1 l={l} leaf on AJ,BJ",barbell_j(a,1,l,['AJ','BJ'])))
    specs.append((f"j=1 l={l} leaf on p2",barbell_j(a,1,l,['p2'])))
res=run([g for _,g in specs]).strip().split("\n")
for (lab,g),r in zip(specs,res): print(lab.ljust(28),r.split('|')[1])
