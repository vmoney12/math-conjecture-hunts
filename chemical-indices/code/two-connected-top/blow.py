# Blow-ups of a cycle: C_k with some vertices replaced by 2 or 3 twins (independent or adjacent). Compare with H22-1 and H13.
import networkx as nx, itertools
def W(G): return int(nx.wiener_index(G))
def h13(n): return (n**3-2*n**2+11*n-18)//8 if n%2 else (n**3-2*n**2+12*n-16)//8
def h22(n): return (n**3-n**2-n+17)//8 if n%2 else (n**3-n**2-2*n+16)//8
def blow(k,sizes,cliq):
    # sizes: dict cycle position -> class size
    cls=[[(i,j) for j in range(sizes.get(i,1))] for i in range(k)]
    G=nx.Graph()
    for i in range(k):
        for a in cls[i]:
            for b in cls[(i+1)%k]: G.add_edge(a,b)
        if cliq.get(i):
            for a,b in itertools.combinations(cls[i],2): G.add_edge(a,b)
    return G
for n in range(13,41):
    out=[]
    k=n-2
    for j in range(1,k//2+1):
        for c1,c2 in [(0,0),(1,0),(1,1)]:
            G=blow(k,{0:2,j:2},{0:c1,j:c2}); out.append((W(G),f'two doubled, dist {j}, twin edges {c1+c2}'))
    for c in (0,1):
        G=blow(k,{0:3},{0:c}); out.append((W(G),f'one tripled, clique {c}'))
    out.sort(reverse=True)
    hi,lo=h22(n)-1,h13(n)
    flag=[x for x in out if x[0]>=lo]
    print(n,'H22-1',hi,'H13',lo,'best blow-ups',out[:2],'AT OR ABOVE H13' if flag else '')
