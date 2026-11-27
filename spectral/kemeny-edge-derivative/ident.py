import networkx as nx, numpy as np, sys
def dK_formula(W,x,y):
    n=len(W); d=W.sum(1); s=d**-0.5; L=np.eye(n)-np.outer(s,s)*W
    ev,V=np.linalg.eigh(L); M=sum(np.outer(V[:,i],V[:,i])/ev[i]**2 for i in range(n) if ev[i]>1e-9)
    dA=np.zeros((n,n)); dA[x,y]=dA[y,x]=1; dd=np.zeros(n); dd[x]=dd[y]=1
    dL=-np.outer(s,s)*dA + 0.5*np.outer(s,s)*W*(np.add.outer(dd/d,dd/d))
    return -np.trace(M@dL)
def lollipop(n):  # K3 + path on n-3 vertices attached by a bridge; far edge = last path edge
    G=nx.complete_graph(3); prev=2
    for v in range(3,n): G.add_edge(prev,v); prev=v
    return G,(n-2,n-1)
for n in range(4,11):
    try: lines=open(f'k_{n}.txt').read().split('\n')
    except: continue
    out=[]
    for i,l in enumerate(lines):
        if l.startswith('max dK') or l.startswith('min dK'):
            g,x,y,e=lines[i+1].split(); G=nx.from_graph6_bytes(g.encode()); W=nx.to_numpy_array(G)
            Lg,fe=lollipop(n); P=nx.path_graph(n)
            desc='lollipop L3' if nx.is_isomorphic(G,Lg) else ('path' if nx.is_isomorphic(G,P) else f'other deg={sorted(d for _,d in G.degree())} m={G.number_of_edges()}')
            out.append(f"{l} -> {desc}; pair ({x},{y}) edge={e} degs ({G.degree(int(x))},{G.degree(int(y))}); python {dK_formula(W,int(x),int(y)):.9f}")
    Lg,fe=lollipop(n); WL=nx.to_numpy_array(Lg,nodelist=range(n)); P=nx.path_graph(n); WP=nx.to_numpy_array(P,nodelist=range(n))
    print(n, *out, f"| lollipop far edge {dK_formula(WL,*fe):.9f}, path end non-edge {dK_formula(WP,0,n-1):.9f}", sep='\n  ')
