from edge2 import run
from edge import AG
for Dm in [43,44,45,46,47]:
    hits=[(a,b,r[0]) for a in range(1,Dm+1) for b in range(max(a,2),Dm+1) for r in [run(AG,a,b,Dm)[0]] if r and r[1]]
    print('Dm',Dm,'hits',len(hits),hits[:3],flush=True)
