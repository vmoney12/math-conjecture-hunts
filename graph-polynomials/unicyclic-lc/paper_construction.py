import sys, itertools
def T3(m,n,closure=True):
    names=['v0','v1','v2','v3']
    E=[('v0','v1'),('v0','v2'),('v0','v3')]
    for i,c in ((1,3),(2,m),(3,n)):
        for j in range(1,c+1):
            a=f'a{i}{j}'; b=f'b{i}{j}'; names+= [a,b]
            E+=[(f'v{i}',a),(a,b)]
    if closure: E.append(('v1','a21'))
    idx={s:k for k,s in enumerate(names)}
    return len(names),[(idx[u],idx[v]) for u,v in E]
def g6(n,E):
    adj=set((min(u,v),max(u,v)) for u,v in E)
    bits=[1 if (i,j) in adj else 0 for j in range(n) for i in range(j)]
    while len(bits)%6: bits.append(0)
    return chr(63+n)+''.join(chr(63+int(''.join(map(str,bits[k:k+6])),2)) for k in range(0,len(bits),6))
def indep(n,E):
    nb=[0]*n
    for u,v in E: nb[u]|=1<<v; nb[v]|=1<<u
    from functools import lru_cache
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
for k,r in ((3,0),(3,1),(4,0)):
    n,E=T3(k,k+r)
    p=indep(n,E)
    bad=[i for i in range(1,len(p)-1) if p[i]*p[i]<p[i-1]*p[i+1]]
    print(f'U_{{{k},{r}}} n={n} edges={len(E)} poly={p} nonLC_at={bad}')
    print(g6(n,E))
    n2,E2=T3(k,k+r,False); p2=indep(n2,E2)
    print('  tree T_3,%d,%d nonLC_at='%(k,k+r),[i for i in range(1,len(p2)-1) if p2[i]**2<p2[i-1]*p2[i+1]])
