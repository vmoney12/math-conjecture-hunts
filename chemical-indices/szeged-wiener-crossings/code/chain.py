# Module/chain family: A = K_K minus Hamiltonian cycle, joined to hub a (pos 0) of a path 0..M;
# B = complete multipartite (r parts of size t) joined to path vertex at pos pb.
from collections import Counter
import networkx as nx
def coeffs_chain(K,M,pb,r,t):
    Bs=r*t; N=K+M+1+Bs; c=Counter()
    # Sz part
    c[9]+=K*(K-3)//2-K; c[4]+=K
    c[N-K+2]+=K
    for j in range(M):
        left=K+j+1+(Bs if pb<=j else 0); c[left*(N-left)]+=1
    c[t*t]+=r*(r-1)//2*t*t
    c[N-Bs+t-1]+=Bs
    # W part (unordered pairs)
    m=K*(K-3)//2+K+M+r*(r-1)//2*t*t+Bs
    c[1]-=m
    c[2]-=K+r*(t*(t-1)//2)
    for j in range(M+1):
        if j>=1: c[j+1]-=K   # j=0 is the A-a edge, already counted in m
    c[pb+2]-=K*Bs
    for d in range(2,M+1): c[d]-=(M+1-d)
    for j in range(M+1):
        d=abs(j-pb)+1
        if d>=2: c[d]-=Bs
    return {k:v for k,v in sorted(c.items()) if v!=0}
def build(K,M,pb,r,t):
    G=nx.complete_graph(K)
    for i in range(K): G.remove_edge(i,(i+1)%K)
    for x in range(K): G.add_edge(x,('p',0))
    for j in range(M): G.add_edge(('p',j),('p',j+1))
    B=[('b',i,s) for i in range(r) for s in range(t)]
    for x in B:
        G.add_edge(x,('p',pb))
        for y in B:
            if x<y and x[1]!=y[1]: G.add_edge(x,y)
    return G
if __name__=='__main__':
    from szw import coeffs
    import random
    for trial in range(25):
        K=random.randint(6,14); M=random.randint(1,9); pb=random.randint(0,M); r=random.randint(2,4); t=random.randint(1,4)
        a=coeffs_chain(K,M,pb,r,t); b=coeffs(build(K,M,pb,r,t))
        print(K,M,pb,r,t,'OK' if a==b else ('MISMATCH',a,b))
