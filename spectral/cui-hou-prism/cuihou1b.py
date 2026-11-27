# Cui-Hou (EJC 20(2) 2013 P19) conjecture test, step 1:
# For each connected G, over orientations sigma (up to switching): E_S(sigma)=sum|mu|, f(sigma)=2*sum sqrt(mu^2+1)
# (f = skew energy of (P2 x G^sigma)^o). Conjecture => every sigma maximizing E_S also maximizes f over all orientations of P2xG,
# in particular f(sigma) >= f(tau) for every tau.
import sys, subprocess, numpy as np, networkx as nx
n=int(sys.argv[1]); maxbits=int(sys.argv[2]) if len(sys.argv)>2 else 22
out=subprocess.run(['nauty-geng','-cbq',str(n)],capture_output=True,text=True).stdout.split()
worst=None; cnt=0; fails=[]
for g6 in out:
    G=nx.from_graph6_bytes(g6.encode())
    edges=list(G.edges())
    T=nx.bfs_tree(G,0); tree=set(frozenset(e) for e in T.edges())
    nt=[e for e in edges if frozenset(e) not in tree]; k=len(nt)
    if k==0 or k>maxbits: continue
    cnt+=1
    N=1<<k
    S=np.zeros((N,n,n))
    for (u,v) in edges:
        if frozenset((u,v)) in tree:
            S[:,u,v]=1; S[:,v,u]=-1
    bits=((np.arange(N)[:,None]>>np.arange(k)[None,:])&1)*2-1
    for j,(u,v) in enumerate(nt):
        S[:,u,v]=bits[:,j]; S[:,v,u]=-bits[:,j]
    M=np.einsum('kji,kjl->kil',S,S)  # S^T S
    ev=np.clip(np.linalg.eigvalsh(M),0,None)
    E=np.sqrt(ev).sum(1); f=2*np.sqrt(ev+1).sum(1)
    Emax=E.max(); arg=np.where(E>Emax-1e-9)[0]
    fmin_at_Emax=f[arg].min(); fmax=f.max()
    gap=fmax-fmin_at_Emax
    if worst is None or gap>worst[0]: worst=(gap,g6,Emax,fmin_at_Emax,fmax)
    if gap>1e-9:
        i=arg[np.argmin(f[arg])]; t=np.argmax(f)
        fails.append((g6,gap,Emax,f[i],E[t],fmax,int(i),int(t),len(arg)))
print(f"n={n} graphs_tested={cnt} fails={len(fails)} worst_gap={worst}")
for x in sorted(fails,key=lambda x:-x[1])[:15]: print(x)
