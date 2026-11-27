from math import sqrt
from lp import load
s2,s5,s10,s13=sqrt(2),sqrt(5),sqrt(10),sqrt(13)
def esoA(n,l): return 4*l*s10+10*l*s13+8*(n-3*l)*s2
def esoB(n,l): return 4*l*s10+10*(n-2*l)*s13+18*(3*l-n)*s2
def soA(n,l): return l*(s5+s13+3*s2)+2*s2*(n-3*l)
def soB(n,l): return (n-2*l)*(s5+s13)+(3*l-n)*s10+3*s2*l
def so1(n): return s5+3*s13+2*s2*(n-4)
def so2(n): return 2*s5+4*s13+3*s2+2*s2*(n-7)
data=load(); bad=0; cnt=0; lowviol=0
for (n,l),v in sorted(data.items()):
    if l<1 or l>n-3: continue
    # lower bounds valid for every (n,l): never above the true minimum
    lbE=max(esoA(n,l),esoB(n,l)); lbS=max(soA(n,l),soB(n,l)) if l>=3 else max(soA(n,l),soB(n,l),so1(n) if l==1 else so2(n))
    if v['ESO']<lbE-1e-9 or v['SO']<lbS-1e-9: lowviol+=1; print("BOUND VIOLATED",n,l)
    if n>=2*l:
        cnt+=1
        e=esoA(n,l) if n>=3*l else esoB(n,l)
        if l>=3: s=soA(n,l) if n>=3*l else soB(n,l)
        else: s=so1(n) if l==1 else so2(n)
        okE=abs(v['ESO']-e)<1e-8; okS=abs(v['SO']-s)<1e-8
        if not(okE and okS): bad+=1; print(n,l,"ESO",v['ESO'],e,okE,"SO",v['SO'],s,okS)
print("pairs with n>=2l:",cnt,"mismatches:",bad,"bound violations anywhere:",lowviol, "n range", min(k[0] for k in data), max(k[0] for k in data))
