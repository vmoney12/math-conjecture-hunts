import sys, numpy as np
sys.path.insert(0,'/home/user/gp/src/mms')
from rrexact import exact_rr
from math import comb
def trim(c):
    c=list(c)
    while len(c)>1 and c[-1]==0: c.pop()
    return c
def lc(c):  # log-concave & no internal zeros
    nz=[i for i,x in enumerate(c) if x]
    if nz and nz[-1]-nz[0]+1!=len(nz): return False
    return all(c[i]*c[i]>=c[i-1]*c[i+1] for i in range(1,len(c)-1))
def uni(c):
    i=0
    while i+1<len(c) and c[i]<=c[i+1]: i+=1
    while i+1<len(c) and c[i]>=c[i+1]: i+=1
    return i==len(c)-1
def rr(c):
    c=trim(c)
    if len(c)<=2: return True
    r=np.roots(c[::-1])
    if np.max(np.abs(r.imag)/np.maximum(1,np.abs(r)))<1e-9: return True
    return exact_rr(c)
st=dict(n=0,Qlc=0,Ylc=0,Yuni=0,Qrr=0,Yrr=0,BQrr=0,Prr=0)
ex={}
for fn in sys.argv[1:]:
    for line in open(fn):
        t=line.split(); g=t[0]; k=len(t)-1-t[::-1].index('Y'); j=len(t)-1-t[::-1].index('Q'); i=len(t)-1-t[::-1].index('P')
        P=trim(map(int,t[i+1:j])); Q=trim(map(int,t[j+1:k])); Y=trim(map(int,t[k+1:]))
        st['n']+=1
        s=len(Q)-1; BQ=[comb(s,i)*Q[i] for i in range(len(Q))]
        for key,ok in (('Qlc',lc(Q)),('Ylc',lc(Y)),('Yuni',uni(Y)),('Qrr',rr(Q)),('Yrr',rr(Y)),('BQrr',rr(BQ)),('Prr',rr(P))):
            if not ok:
                st[key]+=1
                if key not in ex: ex[key]=(g,P,Q,Y)
print(st)
for k,v in ex.items(): print('FAIL',k,v)
