# Bapat (arXiv 1411.0210) Conjecture 1: T tree, A symmetric nonnegative, a_ij <= a_ik whenever
# j~k in T and d_ij > d_ik (i,j,k distinct). Then some lambda_2 eigenvector of A^L is Fiedler-type.
import sys, numpy as np, networkx as nx, random
rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 1)
def lap(A):
    A=A.copy(); np.fill_diagonal(A,0); return np.diag(A.sum(1))-A
def cond1(A,d,edges,tol=1e-12):
    n=len(A)
    for i in range(n):
        for (j,k) in edges:
            for (x,y) in ((j,k),(k,j)):
                if x!=i and y!=i and d[i][x]>d[i][y] and A[i,x]>A[i,y]+tol: return False
    return True
def fiedler_type(f,adj,n,z=1e-9,tol=1e-10):
    f=f/np.max(np.abs(f))
    nz=[v for v in range(n) if abs(f[v])<z]
    if not nz:
        se=[(x,y) for x in range(n) for y in adj[x] if x<y and f[x]*f[y]<0]
        if len(se)!=1: return False,'signchanges=%d'%len(se)
        x,y=se[0]; u1,u2=(x,y) if f[x]>0 else (y,x)
        for root,other,sgn in ((u1,u2,1),(u2,u1,-1)):
            st=[(root,other)]
            while st:
                p,par=st.pop()
                for c in adj[p]:
                    if c==par: continue
                    if sgn*(f[c]-f[p])< -tol: return False,'nonmono(i)'
                    st.append((c,p))
        return True,'i'
    ch=[u for u in nz if any(abs(f[w])>=z for w in adj[u])]
    if len(ch)!=1: return False,'charverts=%d'%len(ch)
    u=ch[0]
    for c0 in adj[u]:
        s=np.sign(f[c0]) if abs(f[c0])>=z else 0
        st=[(c0,u)]
        while st:
            p,par=st.pop()
            if s==0:
                if abs(f[p])>=z: return False,'nonzero in zero branch'
            for c in adj[p]:
                if c==par: continue
                if s!=0 and s*(f[c]-f[p])< -tol: return False,'nonmono(ii)'
                st.append((c,p))
    return True,'ii'
def rand_subtree(T,n):
    v=int(rng.integers(n)); S={v}; size=int(rng.integers(1,n+1))
    while len(S)<size:
        b=[w for s in S for w in T[s] if w not in S]
        if not b: break
        S.add(b[int(rng.integers(len(b)))])
    return S
def gen(T,n,d,kind):
    D=np.array([[d[i][j] for j in range(n)] for i in range(n)],float)
    if kind==0:
        g=np.cumsum(rng.exponential(1,n+1))[::-1]; g=np.concatenate([g,[0]]); return g[D.astype(int)]
    if kind==1:
        w={tuple(sorted(e)):rng.uniform(0.05,1) for e in T.edges()}
        A=np.ones((n,n))
        for i in range(n):
            P=nx.single_source_shortest_path(T,i)
            for j in range(n):
                pr=1.0
                for a,b in zip(P[j],P[j][1:]): pr*=w[tuple(sorted((a,b)))]
                A[i,j]=pr
        return A
    if kind==2:
        A=np.zeros((n,n))
        for _ in range(int(rng.integers(1,3*n))):
            S=list(rand_subtree(T,n)); v=np.zeros(n); v[S]=1; A+=rng.exponential(1)*np.outer(v,v)
        return A
    if kind==3:
        L=nx.Graph(); 
        for a,b in T.edges(): L.add_edge(a,b,weight=rng.exponential(1))
        W=dict(nx.all_pairs_dijkstra_path_length(L)); s=rng.uniform(0.2,3)
        return np.array([[np.exp(-s*W[i][j]) for j in range(n)] for i in range(n)])
    if kind==4:  # mixture
        A=sum(rng.exponential(1)*gen(T,n,d,k) for k in (0,1,2,3) if rng.random()<0.6)
        return A if not np.isscalar(A) else gen(T,n,d,2)
    if kind==5:  # sparse: adjacency plus a few subtree blocks (allows zeros)
        A=nx.to_numpy_array(T,nodelist=range(n))*rng.exponential(1)
        for _ in range(int(rng.integers(1,4))):
            S=list(rand_subtree(T,n)); v=np.zeros(n); v[S]=1; A+=rng.exponential(0.3)*np.outer(v,v)
        return A
nmax=int(sys.argv[1]); reps=int(sys.argv[3]) if len(sys.argv)>3 else 20
tot=0; bad=0; degen=0; stats={}
for n in range(3,nmax+1):
    for T in nx.nonisomorphic_trees(n):
        T=nx.convert_node_labels_to_integers(T); d=dict(nx.all_pairs_shortest_path_length(T)); adj=[list(T[v]) for v in range(n)]
        for r in range(reps):
            kind=r%6; A=gen(T,n,d,kind); A=(A+A.T)/2
            assert cond1(A,d,list(T.edges()),1e-9)
            w,V=np.linalg.eigh(lap(A)); tot+=1
            if w[2]-w[1]<1e-8*max(1,w[-1]): degen+=1; continue
            ok,why=fiedler_type(V[:,1],adj,n); stats[why]=stats.get(why,0)+1
            if not ok:
                bad+=1
                if bad<=5: print('VIOLATION n=%d kind=%d %s tree=%s'%(n,kind,why,list(T.edges())), np.round(V[:,1]/np.max(np.abs(V[:,1])),6).tolist(), flush=True); np.save('viol_%d.npy'%bad,A)
print('nmax',nmax,'tested',tot,'violations',bad,'degenerate skipped',degen,stats)
