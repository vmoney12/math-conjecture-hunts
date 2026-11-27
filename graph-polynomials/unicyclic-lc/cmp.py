import subprocess, sys
sys.path.insert(0,'.')
from verify import parse_g6, indep
gs=[l.strip() for l in open('sample.g6') if l.strip()]
bad=0
for g in gs:
    out=subprocess.run(['./ulcdbg'],input=g+'\n',capture_output=True,text=True,env={'DBG':'1'}).stdout.splitlines()[0]
    c=list(map(int,out.split()))
    n,E=parse_g6(g); p=indep(n,E)
    if c!=p: bad+=1; print('MISMATCH',g,c,p)
print('compared',len(gs),'mismatches',bad)
