# Closed form of rho(D_alpha(T_{n,r})) from Theorem 2.4 of 1901.07695 vs matrix, for all alpha in [0,1)
import numpy as np, math
def mat_rho(p,a):
    lab=np.repeat(np.arange(len(p)),p)
    D=np.where(lab[:,None]==lab[None,:],2.0,1.0); np.fill_diagonal(D,0)
    return np.linalg.eigvalsh(a*np.diag(D.sum(1))+(1-a)*D)[-1]
worst=0; fails=[]
for n in range(4,31):
    for r in range(3,n):
        d,s=divmod(n,r); p=[d+1]*s+[d]*(r-s)
        for a in np.linspace(0,0.999,61):
            cf=(n+2*d+a*n-3+math.sqrt((n*(1-a)-1)**2+4*s*(1-a)*(d+1)))/2
            m=mat_rho(p,a); e=abs(cf-m)/m
            if e>1e-9: fails.append((n,r,s,round(a,4),cf,m))
            else: worst=max(worst,e)
print("closed form agrees (rel err",worst,") except",len(fails),"cases")
print("all failures have s=0 and alpha>1-1/n:",all(f[2]==0 and f[3]>1-1/f[0] for f in fails))
print("in those cases matrix value equals n+d-2:",all(abs(f[5]-(f[0]+f[0]//f[1]-2))<1e-9 for f in fails))
print(fails[:3])
