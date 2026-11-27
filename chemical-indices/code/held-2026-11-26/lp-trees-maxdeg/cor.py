import subprocess
from math import sqrt, floor, ceil
def F(idx,a,b):
    x,y=min(a,b),max(a,b)
    return {3:(y-x)*(x+y)**2, 4:(x+y)/(2*sqrt(x*y))}[idx]
def dp(D,nmax,idx,basis):
    out=subprocess.run(['./dp',str(D),str(nmax),str(idx),basis],capture_output=True,text=True).stdout.split('\n')
    r={}
    for l in out:
        if l:
            p=dict(kv.split('=') for kv in l.split()); r[int(p['n'])]=(float(p['max']),float(p['basis_only']),float(p['nonbasis']))
    return r
def val(idx,m): return sum(c*F(idx,a,b) for (a,b),c in m.items())
print("Cor 8: AG, D=3")
r=dp(3,200,4,'1,3/3,3')
for n in range(5,201):
    if n%2==0: m={(1,3):(n+2)//2,(3,3):(n-4)//2}
    else: m={(2,3):2,(1,3):(n+1)//2,(3,3):(n-5)//2}
    if min(m.values())<0: print(' n',n,'claim has negative count',m); continue
    cl=val(4,m); mx=r[n][0]
    if abs(cl-mx)>1e-9: print(' n',n,'claim',cl,'dp max',mx,'BEATEN' if mx>cl else 'claim above max?')
    if n%2==0 and abs(r[n][2]-r[n][1])<1e-9: print(' n',n,'TIE with a non-basis tree')
print("Cor 9: AG, D=4")
r=dp(4,200,4,'1,4/4,4')
for n in range(6,201):
    if n%3==2: n4=(n-2)//3; m={(1,4):(2*n+2)//3,(4,4):(n-5)//3}
    elif n%3==1: n4=(n-4)//3; L=n-1-n4; m={(1,4):L,(3,4):3,(4,4):n4-3}
    else: n4=(n-3)//3; L=n-1-n4; m={(1,4):L,(2,4):2,(4,4):n4-2}
    if min(m.values())<0: print(' n',n,'claimed structure impossible',m,'dp max',round(r[n][0],6)); continue
    cl=val(4,m); mx=r[n][0]
    if abs(cl-mx)>1e-9: print(' n',n,'claim',cl,'dp max',mx,'BEATEN' if mx>cl else 'claim above max?')
print("Cor 10: SO11, D>=9")
for D in range(9,15):
    M=lambda k:-k**3-(D+1)*k**2+(D*D-D-1)*k
    xs=(sqrt(4*D*D-D-2)-(D+1))/3; ks=[k for k in {floor(xs),ceil(xs)} if k>=2]; kst=max(ks,key=M)
    nmax=400
    r=dp(D,nmax,3,'1,D/2,D')
    for q in range(1,6):
        n=q*(kst-1)*D+D+1
        if n>nmax: break
        h=q*(kst-1)+1; L=h*D-q*kst
        cl=L*F(3,1,D)+q*kst*F(3,kst,D)
        mx=r[n][0]
        print(f" D={D} k*={kst} q={q} n={n}: T(k*,D,q)={cl:.0f}  exact max={mx:.0f}  {'BEATEN' if mx>cl+1e-6 else ('equal' if abs(mx-cl)<1e-6 else '?')}")
