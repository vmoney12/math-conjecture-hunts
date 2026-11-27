# Exact real-rootedness test (Sturm sequences over Q) for P and Z columns of kl output.
import sys
from fractions import Fraction as Fr
def trim(p):
    while len(p)>1 and p[-1]==0: p.pop()
    return p
def deriv(p): return trim([i*p[i] for i in range(1,len(p))] or [0])
def rem(a,b):
    a=[Fr(x) for x in a]; b=[Fr(x) for x in b]
    while len(a)>=len(b) and any(a):
        c=a[-1]/b[-1]; s=len(a)-len(b)
        for i in range(len(b)): a[s+i]-=c*b[i]
        a.pop(); 
        while len(a)>1 and a[-1]==0: a.pop()
        if not a: a=[Fr(0)]
    return trim(a) if a else [Fr(0)]
def gcd(a,b):
    while len(b)>1 or b[0]!=0:
        a,b=b,rem(a,b)
    return a
def div(a,b):
    a=[Fr(x) for x in a]; q=[Fr(0)]*(len(a)-len(b)+1)
    while len(a)>=len(b) and any(a):
        c=a[-1]/b[-1]; s=len(a)-len(b); q[s]=c
        for i in range(len(b)): a[s+i]-=c*b[i]
        a.pop()
    return trim(q)
def signvar(seq):
    s=[x for x in seq if x!=0]; return sum(1 for i in range(len(s)-1) if (s[i]>0)!=(s[i+1]>0))
def nreal(p):
    # distinct real roots of p via Sturm: V(-inf)-V(+inf)
    seq=[p,deriv(p)]
    while len(seq[-1])>1 or seq[-1][0]!=0:
        r=rem(seq[-2],seq[-1]); 
        if len(r)==1 and r[0]==0: break
        seq.append([-x for x in r])
    lead_pos=[q[-1] for q in seq]
    lead_neg=[q[-1]*(-1)**(len(q)-1) for q in seq]
    return signvar(lead_neg)-signvar(lead_pos)
def realrooted(p):
    p=trim([Fr(x) for x in p])
    if len(p)<=2: return True
    g=gcd(p,deriv(p)); q=div(p,g) if len(g)>1 else p
    return nreal(q)==len(q)-1
def lc(p):
    p=trim(list(p)); return all(p[i]*p[i]>=p[i-1]*p[i+1] for i in range(1,len(p)-1))
n=0; badP=0; badZ=0; nlcP=0; negP=0
for line in sys.stdin:
    t=line.split(); iP=t.index('P'); iZ=t.index('Z')
    end=t.index('chi') if 'chi' in t else len(t)
    P=[int(x) for x in t[iP+1:iZ]]; Z=[int(x) for x in t[iZ+1:end]]
    n+=1
    if any(x<0 for x in P): negP+=1; print('NEGP',line.strip())
    if not lc(P): nlcP+=1; print('NONLCP',line.strip())
    if not realrooted(P): badP+=1; print('NONRRP',line.strip())
    if not realrooted(Z): badZ+=1; print('NONRRZ',line.strip())
print('TOTAL',n,'nonRR_P',badP,'nonRR_Z',badZ,'nonLC_P',nlcP,'negP',negP,file=sys.stderr)
