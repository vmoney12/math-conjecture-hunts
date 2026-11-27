import sys, math, networkx as nx
from collections import Counter
def mdim(G):
    if max(d for _,d in G.degree())<=2: return 1
    c=Counter()
    for l in G:
        if G.degree(l)!=1: continue
        prev,cur=None,l
        while True:
            nxt=[w for w in G[cur] if w!=prev]
            if G.degree(cur)>=3 or not nxt: break
            prev,cur=cur,nxt[0]
        if G.degree(cur)>=3: c[cur]+=1
    return sum(k-1 for k in c.values())
s5=math.sqrt(5)
res={}
for line in sys.stdin:
    G=nx.from_graph6_bytes(line.strip().encode()); n=G.number_of_nodes(); e=mdim(G)
    D=dict(G.degree())
    abc=sum(math.sqrt((D[u]+D[v]-2)/(D[u]*D[v])) for u,v in G.edges())
    m1=sum(d*d for d in D.values()); m2=sum(D[u]*D[v] for u,v in G.edges())
    chk={'abc_up':math.sqrt(n*n-3*n+2)+(n-2-e)*(4/5-2/s5)-abc,
         'm1_lo':m1-(4*n-7+e),'m1_up':(n+(n-1)*(n-2)+e)-m1,'m2_lo':m2-(4*n+e-9),'m2_up':(n*n-3*n+e+3)-m2}
    for k,v in chk.items():
        key=(k,e)
        if key not in res or v<res[key][0]: res[key]=(v,line.strip())
bad=[(k,v) for k,v in res.items() if v[0]<-1e-9]
print("n",n,"pairs",len(res),"failures",len(bad)); 
for k,v in sorted(bad)[:8]: print("  ",k,round(v[0],5),v[1])
