import numpy as np
from fam import esc
q0=32/27; R=5/27
hits=[]; tested=0
for rho in [1e-2,5e-3,2e-3,1e-3,5e-4,2e-4,1e-4]:
    for psi in np.linspace(0,np.pi,181):
        q=q0+rho*np.exp(1j*psi)
        inside=abs(q-1)<R
        for k,l in [(2,2),(2,3),(3,2),(2,4),(4,2),(3,3)]:
            e=esc(q,k,l,6000); tested+=1
            if e>=0: hits.append((rho,round(psi/np.pi,3),k,l,inside,e))
ins=[h for h in hits if h[4]]
print('tested',tested,'escapes',len(hits),'escapes inside disk',len(ins))
for rho in sorted(set(h[0] for h in hits)):
    ps=[h[1] for h in hits if h[0]==rho]
    print('rho',rho,'escape angles psi/pi in [',min(ps),',',max(ps),'] count',len(ps))
print(ins[:10])
