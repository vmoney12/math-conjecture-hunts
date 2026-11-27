# exact W_* for all double stars S(a,b) (a+b+2=n) by brute force over signings, and the path; used as the lower bound LB
import itertools,sys
def wstar(n,edges):
    import networkx as nx
    T=nx.Graph(); T.add_edges_from(edges)
    paths=dict(nx.all_pairs_shortest_path(T)); idx={tuple(sorted(e)):i for i,e in enumerate(edges)}
    pe=[[idx[tuple(sorted((p[i],p[i+1])))] for i in range(len(p)-1)] for u in range(n) for v in range(u+1,n) for p in [paths[u][v]]]
    m=len(edges); best=None
    for bits in range(1<<(m-1)):
        s=[1 if (bits>>i)&1 else -1 for i in range(m-1)]+[1]
        w=sum(abs(sum(s[i] for i in P)) for P in pe)
        if best is None or w<best: best=w
    return best
if __name__=="__main__":
  n=int(sys.argv[1]); res=[]
  for a in range(1,n-2):
      b=n-2-a
      if b<a: break
      E=[(0,1)]+[(0,2+i) for i in range(a)]+[(1,2+a+i) for i in range(b)]
      res.append((wstar(n,E),a,b))
  print(n,'double stars',res,'max',max(res))
