import sys, math
sys.argv=['x','5','5']
from regB import params, s3, mpf
exec(open('uni.py').read().split('bad=0')[0])
def bound(n,k):
    p=n-k; D=2+(k-2)//p; r=(k-2)%p
    a,b,g,lam,d1=params(D)
    return s3/2*k+a*p+b*(k-2)+g*k+lam, D, r
# 1) equals formula B in regime B (and <= formula elsewhere) for many n,k
cnt={'A':0,'B':0}; eqB=0; maxgap=0; viol=0
for n in range(6,400):
    for k in range(3,n-1):
        p=n-k
        if p<2: continue
        D=2+(k-2)//p; r=(k-2)%p
        if r==0 or D>15: continue
        val,reg=formula(n,k); bd,_,_=bound(n,k)
        cnt[reg]+=1
        if reg=='B':
            if abs(float(bd)-val)<1e-9: eqB+=1
            else: print('B mismatch',n,k,val,float(bd))
        if float(bd)>val+1e-9: viol+=1; print('bound above formula',n,k,reg)
print(cnt,'B equal',eqB,'violations',viol)
# 2) bound <= exhaustive minimum for every tree n<=24 (and equal exactly in regime B)
eq=0; tot=0
for n in range(5,25):
    for line in open(f'tk_{n}.txt'):
        fl=line.split(); k=int(fl[3]); mn=float(fl[5]); p=n-k
        if k<3 or p<2: continue
        D=2+(k-2)//p; r=(k-2)%p
        if r==0 or D>15: continue
        bd=float(bound(n,k)[0]); tot+=1
        assert bd<=mn+1e-9,(n,k,bd,mn)
        if abs(bd-mn)<1e-9: eq+=1
print('exhaustive n<=24: cases',tot,'bound attained',eq)
