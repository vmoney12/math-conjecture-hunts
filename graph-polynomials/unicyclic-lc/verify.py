import sys
from functools import lru_cache
def parse_g6(s):
    s=s.strip(); n=ord(s[0])-63; bits=[]
    for ch in s[1:]:
        v=ord(ch)-63; bits+= [(v>>(5-i))&1 for i in range(6)]
    E=[]; k=0
    for j in range(n):
        for i in range(j):
            if bits[k]: E.append((i,j))
            k+=1
    return n,E
def indep(n,E):
    nb=[0]*n
    for u,v in E: nb[u]|=1<<v; nb[v]|=1<<u
    @lru_cache(None)
    def P(mask):
        if mask==0: return (1,)
        v=(mask&-mask).bit_length()-1
        a=P(mask&~(1<<v)); b=P(mask&~(1<<v)&~nb[v])
        L=max(len(a),len(b)+1); r=[0]*L
        for i,c in enumerate(a): r[i]+=c
        for i,c in enumerate(b): r[i+1]+=c
        return tuple(r)
    return list(P((1<<n)-1))
def connected(n,E):
    adj=[[] for _ in range(n)]
    for u,v in E: adj[u].append(v); adj[v].append(u)
    seen={0}; st=[0]
    while st:
        x=st.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y); st.append(y)
    return len(seen)==n, adj
def cycle(n,adj):
    deg=[len(a) for a in adj]; alive=[True]*n; st=[v for v in range(n) if deg[v]==1]
    while st:
        v=st.pop()
        if not alive[v]: continue
        alive[v]=False
        for w in adj[v]:
            if alive[w]:
                deg[w]-=1
                if deg[w]==1: st.append(w)
    return [v for v in range(n) if alive[v]]
if __name__=='__main__':
    for line in open(sys.argv[1]):
        g=line.split()[0]; n,E=parse_g6(g); ok,adj=connected(n,E); p=indep(n,E)
        bad=[i for i in range(1,len(p)-1) if p[i]**2<p[i-1]*p[i+1]]
        m=p.index(max(p)); uni=all(p[i]<=p[i+1] for i in range(m)) and all(p[i]>=p[i+1] for i in range(m,len(p)-1))
        cyc=cycle(n,adj); degs=sorted((len(a) for a in adj),reverse=True)
        print(g,'n',n,'m',len(E),'conn',ok,'cycle',len(cyc),'alpha',len(p)-1,'nonLC_at',bad,'unimodal',uni,'maxdeg',degs[:4])
        print('   ',p, ' excess a_{k-1}a_{k+1}-a_k^2 =',[p[i-1]*p[i+1]-p[i]**2 for i in bad])
