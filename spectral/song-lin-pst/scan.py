# PST classification on small connected mixed graphs (digraph6 from nauty-directg; digon = undirected edge)
import sys, numpy as np, collections
def dec(s):
    s=s.strip(); assert s[0]=='&'; n=ord(s[1])-63; bits=[]
    for ch in s[2:]:
        v=ord(ch)-63; bits+=[(v>>b)&1 for b in range(5,-1,-1)]
    return n,[[bits[i*n+j] for j in range(n)] for i in range(n)]
TOL=1e-8; TMAX=40*np.pi
def pst_time(evals,P,u,v):
    # minimal t in (0,TMAX] with U(t)e_u = gamma e_v, U=exp(-itH); P[k] = projector onto k-th eigenspace
    sup=[]; gam=[]
    for k,th in enumerate(evals):
        a=P[k][:,u]; b=P[k][:,v]
        na=np.linalg.norm(a); nb=np.linalg.norm(b)
        if abs(na-nb)>1e-7: return None
        if na<1e-7: continue
        g=np.vdot(a,b)/na**2
        if abs(abs(g)-1)>1e-7 or np.linalg.norm(b-g*a)>1e-6: return None
        sup.append(th); gam.append(g)
    if len(sup)<2: return None
    th0,g0=sup[-1],gam[-1]; best=None
    for th1,g1 in zip(sup[:-1],gam[:-1]):
        d=th0-th1; phi=(-np.angle(g0/g1))%(2*np.pi)
        k=0
        while True:
            t=(phi+2*np.pi*k)/d; k+=1
            if t>TMAX: break
            if t<1e-9: continue
            ok=all(abs(np.exp(-1j*t*(th-th0))-g/g0)<1e-6 for th,g in zip(sup,gam))
            if ok: best=t if best is None else min(best,t); break
        break   # one difference fixes the lattice of candidate times
    return best
cnt=collections.Counter(); ex=collections.defaultdict(list)
for line in sys.stdin:
    n,a=dec(line)
    # connected underlying graph
    seen={0}; st=[0]
    while st:
        x=st.pop()
        for y in range(n):
            if (a[x][y] or a[y][x]) and y not in seen: seen.add(y); st.append(y)
    if len(seen)<n: continue
    H=np.zeros((n,n),complex)
    for i in range(n):
        for j in range(n):
            if a[i][j] and a[j][i]: H[i,j]=1
            elif a[i][j]: H[i,j]=1j
            elif a[j][i]: H[i,j]=-1j
    w,V=np.linalg.eigh(H)
    # group eigenvalues
    groups=[]; 
    for k,x in enumerate(w):
        if groups and abs(x-groups[-1][0])<1e-7: groups[-1][1].append(k)
        else: groups.append([x,[k]])
    evals=np.array([g[0] for g in groups])
    sym=np.allclose(np.sort(evals),np.sort(-evals),atol=1e-7)
    P=[V[:,g[1]]@V[:,g[1]].conj().T for g in groups]
    for u in range(n):
        for v in range(u+1,n):
            t1=pst_time(evals,P,u,v)
            if t1 is None: continue
            t2=pst_time(evals,P,v,u)
            if t2 is None: kind='only-one-direction'
            elif abs(t1-t2)<1e-7: kind='two-way'
            else: kind='one-way'
            e='none' if H[u,v]==0 else ('undirected' if H[u,v]==1 else 'arc')
            key=(kind,e,sym); cnt[key]+=1
            if len(ex[key])<5: ex[key].append((line.strip(),u,v,round(t1/np.pi,6),None if t2 is None else round(t2/np.pi,6),[round(x,4) for x in evals]))
for k,c in sorted(cnt.items()): print(k,c)
for k in ex:
    for e in ex[k]: print(k,e)
