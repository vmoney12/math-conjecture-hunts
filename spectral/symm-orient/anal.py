import numpy as np, itertools
om=np.exp(1j*np.pi/3)
lines=open('known.txt').read().split('\n')
k=8
def H_of(bits):
    H=np.zeros((k,k),complex); p=0
    for i in range(k):
        for j in range(i+1,k):
            if bits[p]=='1': H[i,j]=om; H[j,i]=np.conj(om)
            else: H[j,i]=om; H[i,j]=np.conj(om)
            p+=1
    return H
recs=[]
for i in range(0,len(lines)-1,2):
    idx,bits=lines[i].split(); w=list(map(int,lines[i+1].split())); recs.append((idx,bits,w))
print(len(recs),'records; distinct tournaments',len(set(r[0] for r in recs)))
for idx,bits,w in recs[:20]:
    H=H_of(bits); W=np.diag(np.sqrt(w)); M=W@H@W
    ev=np.linalg.eigvalsh(M)
    # look for permutation pi preserving weights and phases d with d_u conj(d_v) M[pi u,pi v] = -M[u,v] or -conj(M[u,v])
    found=[]
    for pi in itertools.permutations(range(k)):
        if any(w[pi[u]]!=w[u] for u in range(k)): continue
        for mode in ['neg','negconj']:
            T=-M if mode=='neg' else -M.conj()
            # need d_u d_v^* = T[u,v]/M[pi u,pi v] on all edges (all pairs, tournament)
            d=[None]*k; d[0]=1; ok=True
            for v in range(1,k):
                r=T[0,v]/M[pi[0],pi[v]]; d[v]=np.conj(r)*d[0]  # d0 conj(dv)=r -> dv = conj(r/d0)... d0=1
            for u in range(k):
                for v in range(k):
                    if u==v: continue
                    if abs(d[u]*np.conj(d[v])*M[pi[u],pi[v]]-T[u,v])>1e-9: ok=False;break
                if not ok: break
            if ok: found.append((pi,mode))
    outd=[sum(1 for j in range(k) if j!=i and H[i,j]==om) for i in range(k)]
    print(idx,w,'outdeg',outd,'antiaut',len(found), found[:2])
