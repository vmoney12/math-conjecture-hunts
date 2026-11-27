import sys,networkx as nx
from collections import Counter
def H(n,mu):
    G=nx.star_graph(n-1)  # center 0, leaves 1..n-1
    for j in range(2,2+mu): G.add_edge(1,j)
    return G
CLAIM_MIN={'ESO','ZSO','RES','R32'}; CLAIM_MAX={'SO','EU','RSO','REU'}
mu=n=None
for line in sys.stdin:
    p=line.split()
    if line.startswith('=='):
        mu=int(p[1].split('=')[1]); n=int(p[2].split('=')[1]); continue
    if len(p)<4 or p[1] not in ('MIN','MAX'): continue
    name,kind,val,cnt=p[0],p[1],float(p[2]),int(p[3]); gs=[nx.from_graph6_bytes(g.encode()) for g in p[4:]]
    if kind=='MIN':
        notes=[]
        for G in gs:
            d=Counter(dict(G.degree()).values())
            ok3 = set(d)<= {2,3} and d.get(3,0)==2*(mu-1)
            m22=sum(1 for u,v in G.edges() if G.degree(u)==2 and G.degree(v)==2)
            m33=sum(1 for u,v in G.edges() if G.degree(u)==3 and G.degree(v)==3)
            notes.append((tuple(sorted(d.items())),m22,m33,ok3))
        bad3=[x for x in notes if not x[3]]
        if n>=5 and n>=2*(mu-1):
            t3='ok' if not bad3 else f'THM3-FAIL {bad3[:2]}'
            if 2*(mu-1)<n<5*(mu-1) and mu>=3: t5 = 'ok' if all(x[1]==0 for x in notes) and not bad3 else 'THM5a-FAIL'
            elif n==5*(mu-1): t5 = 'ok' if all(x[1]==0 and x[2]==0 for x in notes) and not bad3 else 'THM5b-FAIL'
            elif n>5*(mu-1): t5 = 'ok' if all(x[2]==0 for x in notes) and not bad3 else 'THM5c-FAIL'
            else: t5='-'
            flag = '***' if name in CLAIM_MIN and (t3!='ok' or t5 not in('ok','-')) else ''
            print(f"mu={mu} n={n} {name} MIN x{cnt} thm3:{t3} thm5:{t5} {flag} e.g. {notes[0][:3]}")
    else:
        Hg=H(n,mu); iso=all(nx.is_isomorphic(G,Hg) for G in gs) and cnt==1
        if n>=mu+2:
            flag='***' if name in CLAIM_MAX and not iso else ''
            print(f"mu={mu} n={n} {name} MAX x{cnt} H_unique={iso} {flag}")
