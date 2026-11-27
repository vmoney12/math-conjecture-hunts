import sys, numpy as np, networkx as nx, subprocess, itertools
def build(G,u,v,p,q):
    H=G.copy(); n=G.number_of_nodes(); c=n
    prev=u
    for i in range(p): H.add_edge(prev,c); prev=c; c+=1
    prev=v
    for i in range(q): H.add_edge(prev,c); prev=c; c+=1
    return H
def rho(H,a):
    A=nx.to_numpy_array(H); D=np.diag(A.sum(1)); return np.linalg.eigvalsh(a*D+(1-a)*A)[-1]
alphas=[0,0.2,0.4,0.5,0.6,0.8,0.95]
stats={'unbal_larger':0,'bal_larger':0,'tie':0}; ex_bal=[]; ex_unbal=[]
for k in range(4,7):
    out=subprocess.run(['nauty-geng','-cq',str(k)],capture_output=True,text=True).stdout.split()
    for s in out:
        G=nx.from_graph6_bytes(s.encode())
        for u,v in itertools.combinations(G.nodes(),2):
            if G.has_edge(u,v) or G.degree(u)<2 or G.degree(v)<2: continue
            for q in (1,2,3):
                for p in range(q+2,q+6):
                    for a in alphas:
                        r1=rho(build(G,u,v,p,q),a); r2=rho(build(G,u,v,p-1,q+1),a)
                        if r1>r2+1e-10: stats['unbal_larger']+=1; ex_unbal.append((s,u,v,p,q,a))
                        elif r2>r1+1e-10: stats['bal_larger']+=1; ex_bal.append((s,u,v,p,q,a,r1,r2))
                        else: stats['tie']+=1
print(stats); print('balanced-larger examples:',ex_bal[:8])
from collections import Counter
print(Counter((e[0],e[1],e[2]) for e in ex_unbal).most_common(12))
print(Counter(e[5] for e in ex_unbal))
for e in ex_unbal:
    if e[5]==0:
        s,u,v,p,q,a=e; G=nx.from_graph6_bytes(s.encode())
        print('alpha=0 example',s,list(G.edges()),'u,v=',u,v,'p,q=',p,q, rho(build(G,u,v,p,q),0), rho(build(G,u,v,p-1,q+1),0)); 
