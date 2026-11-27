import sys
sys.path.insert(0,'/home/user/gp/src/epos')
from ebrute import X_e
n=int(sys.argv[2]); bad=0; k=0
for line in open(sys.argv[1]):
    if not line.startswith('T '): continue
    body=line[2:]; arr=body.split('(')[0].split()
    a=list(map(int,arr[:n])); par=[0]+[x-1 for x in a[1:]]
    got={}
    for tok in body.split()[n:]:
        m,c=tok.split(':'); got[tuple(map(int,m.strip('()').split(',')))]=int(c)
    want=X_e(n,par); k+=1
    if got!=want: bad+=1; print('MISMATCH',arr)
print('compared',k,'mismatches',bad)
