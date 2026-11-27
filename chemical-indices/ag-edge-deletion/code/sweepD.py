import sys
from edge2 import run
from edge import AG
for Dm in [12,16,20,24,30,36,42,48,56,64]:
    hits=[]
    for a in range(1,Dm+1):
        for b in range(max(a,2),Dm+1):
            r,msg=run(AG,a,b,Dm)
            if r and r[1]: hits.append((a,b,r[0]))
    print('Dm',Dm,'hits',len(hits),flush=True)
    for h in hits[:5]: print('  ',h,flush=True)
    if hits: break
