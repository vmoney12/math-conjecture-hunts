# Dumbbells K_s - path - K_t (s, t >= 1; a clique K_s with s >= 3 costs s-2 apex vertices), all splits; W by networkx.
import networkx as nx, sys
def dumb(s,t,c):  # c = internal path vertices between the attachment vertices
    G=nx.Graph(); A=list(range(s)); B=list(range(s,s+t)); P=list(range(s+t,s+t+c))
    for i in A:
        for j in A:
            if i<j: G.add_edge(i,j)
    for i in B:
        for j in B:
            if i<j: G.add_edge(i,j)
    chain=[A[0]]+P+[B[0]]
    for x,y in zip(chain,chain[1:]): G.add_edge(x,y)
    G.add_nodes_from(range(s+t+c)); return G
def ap(s): return max(s-2,0)
def best(n,l):
    out=[]
    for s in range(1,n+1):
        for t in range(1,s+1):
            if ap(s)+ap(t)!=l: continue
            c=n-s-t
            if c<0: continue
            out.append((int(nx.wiener_index(dumb(s,t,c))),s,t,c))
    return sorted(out,reverse=True)
if __name__=='__main__':
    for n in range(int(sys.argv[1]),int(sys.argv[2])+1):
        for l in range(1,7):
            b=best(n,l); print(n,l,b[:3])
