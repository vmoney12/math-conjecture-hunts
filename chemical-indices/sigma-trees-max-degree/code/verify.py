import networkx as nx, glob
# 1) restricted formula vs DP
def FR(n,D):
    best=None
    for a in range(1,n):
        l=(D-2)*a+2; b=n-a-l
        if b<0: break
        v=(D-1)**2*l+2*(D-2)**2*min(a-1,b)
        best=v if best is None or v>best else best
    return best
bad=0; cnt=0
for D in range(3,13):
    for line in open(f'big_{D}.txt'):
        t=line.split(); n=int(t[3]); r=int(t[9])
        cnt+=1
        if FR(n,D)!=r: bad+=1; print("formula mismatch",D,n,FR(n,D),r)
print("restricted formula vs DP:",cnt,"cases,",bad,"mismatches")
# 2) explicit claw construction for D=7, n=7q+3
def claw_tree(q,D=7):
    G=nx.Graph(); hubs=[('h',i) for i in range(q)]
    c='c'; G.add_edge(c,hubs[0]); G.add_edge(c,'s1'); G.add_edge('s1',hubs[1]); G.add_edge(c,'s2'); G.add_edge('s2',hubs[2])
    for i in range(3,q): G.add_edge(hubs[i-1],('t',i)); G.add_edge(('t',i),hubs[i])  # path of hubs 2-3-...-q-1 via subdivisions
    k=0
    for h in hubs:
        while G.degree(h)<D: G.add_edge(h,('leaf',k)); k+=1
    return G
ok=0
for q in range(3,80):
    G=claw_tree(q); n=G.number_of_nodes()
    assert nx.is_tree(G) and n==7*q+3 and max(d for _,d in G.degree())==7
    s=sum((G.degree(u)-G.degree(v))**2 for u,v in G.edges())
    degs=sorted(set(d for _,d in G.degree()))
    assert s==230*q+26 and FR(n,7)==230*q+22, (q,s,FR(n,7))
    ok+=1
print("claw family checked for q=3..79:",ok,"trees; degrees",degs,"; sigma = 230q+26 vs best {1,2,7}-tree 230q+22")
# DP 'all' value equals construction?
dp={int(l.split()[3]):int(l.split()[7]) for l in open('big_7.txt')}
print("DP max equals construction for n=7q+3, 24<=n<=400:", all(dp[7*q+3]==230*q+26 for q in range(3,57)))
