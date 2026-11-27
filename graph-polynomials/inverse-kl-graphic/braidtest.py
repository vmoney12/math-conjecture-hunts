import sys,subprocess
sys.path.insert(0,'/home/user/gp/src/mms')
from rrexact import exact_rr
from math import comb
import ast
def lc(c):
    nz=[i for i,x in enumerate(c) if x]
    if nz and nz[-1]-nz[0]+1!=len(nz): return False
    return all(c[i]*c[i]>=c[i-1]*c[i+1] for i in range(1,len(c)-1))
def uni(c):
    i=0
    while i+1<len(c) and c[i]<=c[i+1]: i+=1
    while i+1<len(c) and c[i]>=c[i+1]: i+=1
    return i==len(c)-1
for line in sys.stdin:
    t=line.split(None,1); n=int(t[0]); rest=t[1]
    parts={}
    for key in ('P','Q','Y','Z'):
        a=rest.index(key+' ['); b=rest.index(']',a); parts[key]=ast.literal_eval(rest[a+2:b+1])
    P,Q,Y,Z=parts['P'],parts['Q'],parts['Y'],parts['Z']
    s=len(Q)-1; BQ=[comb(s,i)*Q[i] for i in range(len(Q))]
    res=dict(Prr=exact_rr(P),Zrr=exact_rr(Z),Qlc=lc(Q),Qrr=exact_rr(Q),BQrr=exact_rr(BQ),Ylc=lc(Y),Yuni=uni(Y),Yrr=exact_rr(Y))
    bad=[k for k,v in res.items() if not v]
    print(n,'fails:',bad if bad else 'none',flush=True)
