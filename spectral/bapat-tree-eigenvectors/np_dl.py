# Nath-Paul conjecture (Bapat 1411.0210 Conj 2 with A = D): for a tree, an eigenvector of D^L for its largest
# eigenvalue is Fiedler-type (Case (i) or (ii)). Reads graph6 trees on stdin.
import sys, numpy as np, networkx as nx
sys.argv=['bp.py','3','7','0']
exec(open('bp.py').read().split('nmax=int(sys.argv[1])')[0])
tot=bad=deg=0; stats={}; degok=0
for line in sys.stdin:
    line=line.strip()
    if not line: continue
    T=nx.from_sparse6_bytes(line.encode()) if line.startswith(":") else nx.from_graph6_bytes(line.encode()); n=T.number_of_nodes(); adj=[list(T[v]) for v in range(n)]
    D=nx.floyd_warshall_numpy(T); w,V=np.linalg.eigh(lap(D)); tot+=1
    if w[-1]-w[-2]<1e-8*w[-1]:
        deg+=1
        # degenerate: try a few generic combinations and the basis vectors
        m=int(np.sum(w>w[-1]-1e-8*w[-1])); B=V[:,-m:]; ok=False
        for c in [np.eye(m)[k] for k in range(m)]+[np.random.default_rng(k).normal(size=m) for k in range(20)]:
            if fiedler_type(B@c,adj,n)[0]: ok=True; break
        degok+=ok
        if not ok: print('DEGENERATE-UNRESOLVED',line,m,flush=True)
        continue
    ok,why=fiedler_type(V[:,-1],adj,n); stats[why]=stats.get(why,0)+1
    if not ok:
        bad+=1
        if bad<=5: print('VIOLATION',line,why,np.round(V[:,-1]/abs(V[:,-1]).max(),5).tolist(),flush=True)
print('trees',tot,'simple-lambda_n violations',bad,'degenerate',deg,'(Fiedler-type vector found in eigenspace:',degok,')',stats)
