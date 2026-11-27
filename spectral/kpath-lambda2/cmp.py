import sys, numpy as np, networkx as nx
sys.argv=['x','8','2']; exec(open('special.py').read().split('for name,G in')[0])
def l2(G,a):
    A=nx.to_numpy_array(G); return np.sort(np.linalg.eigvalsh(a*np.diag(A.sum(1))+(1-a)*A))[-2]
AL=[0,0.01,0.05,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,0.95,0.99,0.999,1]
print("k=2: is lambda2(fan) < lambda2(weak) at all 16 alphas?")
for n in range(8,19):
    print(n, all(l2(fan(n,2),a) < l2(weak(n,2),a)-1e-9 for a in AL), end='; ')
print()
for k,ns in [(3,range(7,15)),(4,range(8,13))]:
    for n in ns:
        res=[]
        for a in AL:
            m=max(l2(fan(n,k),a),l2(weak(n,k),a)); p=l2(ppow(n,k),a)
            res.append(f"{a}:{p-m:+.3f}")
        print(f"k={k} n={n} lambda2(P_n^k) - max(fan,weak):", ' '.join(res[:8]))
