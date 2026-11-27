import sys, subprocess
from math import factorial
from strong import *
n=int(sys.argv[1]); part=sys.argv[2:]  # optional "m x y" split for genposetg
args=['nauty-genposetg',str(n),'t','q']+(['m']+part if part else [])
lines=subprocess.run(args,capture_output=True,text=True).stdout.split()
P=[]
for s in lines:
    nn,lt=parse_d6(s)
    if is31free(nn,lt): P.append((s,lt,is22free(nn,lt)))
g6=[g6_inc(n,lt) for _,lt,_ in P]
out=subprocess.run(['/home/user/gp/src/fhm/epos','/home/user/gp/src/fhm/inv%d.txt'%n,'dump'],input="\n".join(g6)+"\n",capture_output=True,text=True).stdout
dumps=[l for l in out.splitlines() if l.startswith('DUMP')]
assert len(dumps)==len(P), (len(dumps),len(P))
def flam(lam):
    h=1; lc=conj(lam)
    for i,r in enumerate(lam):
        for j in range(r): h*=(r-j-1)+(lc[j]-i-1)+1
    return factorial(len(lam) and sum(lam))//h
lams=list(partitions(n))
viol=[]; eq2=0; checks=0; tight=0; nonuio=0; empty_pos=0
for (s,lt,u),d in zip(P,dumps):
    c={}
    for tok in d.split()[2:]:
        l,v=tok[1:].split(':'); c[tuple(map(int,l.split(',')))]=int(v)
    tot=0
    if not u: nonuio+=1
    for lam in lams:
        allT,st=count(n,lt,lam); tot+=allT*flam(lam)
        cl=c.get(lam,0); checks+=1
        if st>cl: viol.append((s,lam,st,cl,'NUIO' if u else 'not (2+2)-free'))
        if st==0 and cl>0: empty_pos+=1
        if lam[0]<=2 and st!=cl: print('TWO-COLUMN MISMATCH',s,lam,st,cl)
        if st==cl: tight+=1
    if tot!=factorial(n): print('SCHUR CHECK FAIL',s,tot)
print('n',n,'split',part,'posets(3+1)-free',len(P),'of which not (2+2)-free',nonuio,'(P,lam) pairs',checks,'equal',tight,'strong-empty but c>0',empty_pos,'VIOLATIONS',len(viol))
for v in viol[:20]: print('VIOL',*v)
