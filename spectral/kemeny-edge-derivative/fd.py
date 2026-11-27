# finite-difference check of dK formula on random graphs, and of dlambda
import networkx as nx, numpy as np, random, subprocess, sys
random.seed(5)
def K(W):
    d=W.sum(1); Dm=np.diag(d**-0.5); L=np.eye(len(d))-Dm@W@Dm; ev=np.linalg.eigvalsh(L); return sum(1/e for e in ev if e>1e-9)
lines=[]
for _ in range(30):
    n=random.randint(4,9); G=nx.gnp_random_graph(n,0.5)
    if not nx.is_connected(G): continue
    W=nx.to_numpy_array(G); x,y=random.sample(range(n),2)
    h=1e-6; W2=W.copy(); W2[x,y]+=h; W2[y,x]+=h; W1=W.copy(); W1[x,y]-=h if W[x,y]>0 else 0; W1[y,x]=W1[x,y]
    fd=(K(W2)-K(W))/h if W[x,y]==0 else (K(W2)-K(W1))/(2*h)
    lines.append((nx.to_graph6_bytes(G,header=False).decode().strip(),x,y,fd))
open('fd_cases.txt','w').write('\n'.join(f"{g} {x} {y} {fd:.8f}" for g,x,y,fd in lines))
print(len(lines))
