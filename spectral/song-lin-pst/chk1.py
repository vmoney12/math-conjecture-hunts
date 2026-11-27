import numpy as np, scipy.linalg as sl, sys
sys.argv=['x']; exec(open('scan.py').read().split('cnt=collections')[0])
for s,u,v,t1 in [('&B\\_',0,1,0.3849),('&AO',0,1,0.5),('&CK\\W',2,3,0.566942)]:
    n,a=dec(s); H=np.zeros((n,n),complex)
    for i in range(n):
        for j in range(n):
            if a[i][j] and a[j][i]: H[i,j]=1
            elif a[i][j]: H[i,j]=1j
            elif a[j][i]: H[i,j]=-1j
    print(s,'\n',H)
    w,V=np.linalg.eigh(H); groups=[]
    for k,x in enumerate(w):
        if groups and abs(x-groups[-1][0])<1e-7: groups[-1][1].append(k)
        else: groups.append([x,[k]])
    evals=np.array([g[0] for g in groups]); P=[V[:,g[1]]@V[:,g[1]].conj().T for g in groups]
    tt=pst_time(evals,P,u,v); print('pst time/pi',tt/np.pi)
    U=sl.expm(-1j*tt*H); print(np.round(U,4)); print('|U[v,u]|',abs(U[v,u]))
