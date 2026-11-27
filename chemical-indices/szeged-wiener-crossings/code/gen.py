# General "modules on a path" family. Path vertices 0..M. Each module: (type, params, hub position).
# types: ('KC',k) = K_k minus a Hamiltonian cycle (k>=6); ('MP',r,t) = complete multipartite, r parts of size t.
from collections import Counter
import numpy as np
def mod_info(T):
    if T[0]=='KC':
        k=T[1]; return dict(s=k,nu=2,ed={9:k*(k-3)//2-k,4:k},ne=k,me=k*(k-3)//2)
    if T[0]=='MP':
        r,t=T[1],T[2]; return dict(s=r*t,nu=t-1,ed={t*t:r*(r-1)//2*t*t},ne=r*(t*(t-1)//2),me=r*(r-1)//2*t*t)
def exact(M,mods):
    """exact integer coefficients {base: count}"""
    info=[(mod_info(T),p) for T,p in mods]
    N=M+1+sum(I['s'] for I,p in info); c=Counter(); m=M
    for I,p in info:
        for b,v in I['ed'].items(): c[b]+=v
        c[N-I['s']+I['nu']]+=I['s']; m+=I['me']+I['s']; c[2]-=I['ne']
    for j in range(M):
        L=j+1+sum(I['s'] for I,p in info if p<=j); c[L*(N-L)]+=1
    c[1]-=m
    for a in range(len(info)):
        for b in range(a+1,len(info)):
            c[abs(info[a][1]-info[b][1])+2]-=info[a][0]['s']*info[b][0]['s']
    for I,p in info:
        for q in range(M+1):
            if q!=p: c[abs(p-q)+1]-=I['s']
    for d in range(2,M+1): c[d]-=(M+1-d)
    return {k:v for k,v in sorted(c.items()) if v!=0}, N
def build(M,mods):
    import networkx as nx
    G=nx.path_graph([('p',j) for j in range(M+1)])
    for i,(T,p) in enumerate(mods):
        if T[0]=='KC':
            k=T[1]; V=[('m',i,x) for x in range(k)]; 
            for x in range(k):
                for y in range(x+1,k):
                    if (y-x)%k not in (1,k-1): G.add_edge(V[x],V[y])
        else:
            r,t=T[1],T[2]; V=[('m',i,a,b) for a in range(r) for b in range(t)]
            for x in V:
                for y in V:
                    if x<y and x[2]!=y[2]: G.add_edge(x,y)
        for x in V: G.add_edge(x,('p',p))
    return G
if __name__=='__main__':
    from szw import coeffs
    import random
    ok=0
    for trial in range(40):
        M=random.randint(1,8); mods=[]
        for i in range(random.randint(1,3)):
            p=random.randint(0,M)
            if p in [q for _,q in mods]: continue
            mods.append((('KC',random.randint(6,10)) if random.random()<0.5 else ('MP',random.randint(2,4),random.randint(1,3)),p))
        a,_=exact(M,mods); b=coeffs(build(M,mods)); ok+=(a==b)
        if a!=b: print('MISMATCH',M,mods)
    print('ok',ok)
