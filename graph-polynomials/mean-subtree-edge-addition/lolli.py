from cg import *
import sys
specs=[]
for a in (4,6,8,10,14):
    for l in (1,2,3,5,8,12,16):
        g=CG().c('R',a-1).c('J',1).e('R','J')
        path=[f'p{i}' for i in range(1,l+1)]
        for p in path: g.c(p)
        for x,y in zip(path,path[1:]): g.e(x,y)
        g.e('J','p1'); specs.append((f"lollipop a={a} l={l}",g))
res=run([g for _,g in specs]).strip().split("\n")
for (lab,g),r in zip(specs,res): print(lab.ljust(24),r.split('|')[1])
