import sys
sys.path.insert(0,'.')
from ebrute import parts, plam_in_e
n=int(sys.argv[1])
P=list(parts(n)); idx={p:i for i,p in enumerate(P)}
mx=0
with open(f'pe{n}.txt','w') as f:
    f.write(f'{len(P)}\n')
    for p in P: f.write(' '.join(map(str,p))+'\n')
    for p in P:
        d=plam_in_e(p); items=[(idx[m],c) for m,c in d.items() if c]
        mx=max(mx,max(abs(c) for _,c in items))
        f.write(f'{len(items)} '+' '.join(f'{i} {c}' for i,c in items)+'\n')
print(n,len(P),'max|coef|',mx, mx<2**62)
