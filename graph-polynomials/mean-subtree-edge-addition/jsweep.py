from cg import *
import sys
a=int(sys.argv[1]); l=int(sys.argv[2]); specs=[]
for j in range(1,a):
    g=CG()
    for t in 'AB':
        g.c(t+'R',a-j).c(t+'J',j).e(t+'R',t+'J')
    path=[f'p{i}' for i in range(1,l+1)]
    for p in path: g.c(p)
    for x,y in zip(path,path[1:]): g.e(x,y)
    g.e('AJ',path[0]); g.e('BJ',path[-1]); specs.append((f"a={a} j={j} l={l}",g))
res=run([g for _,g in specs],verbose=True).rstrip().split("\n")
for r in res: print(r if r.startswith("  ") else r.split('|')[1])
