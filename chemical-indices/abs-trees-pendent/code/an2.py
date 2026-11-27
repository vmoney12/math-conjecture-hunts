import sys,collections
def desc(edges):
    d=collections.Counter()
    for u,v in edges: d[u]+=1; d[v]+=1
    ds=collections.Counter(d.values())
    et=collections.Counter(tuple(sorted((d[u],d[v]))) for u,v in edges)
    return ds,et
def fmt(c,two=False):
    if two: return ' '.join(f"{a}{'.' if max(a,b)>9 else ''}{b}:{c[(a,b)]}" for (a,b) in sorted(c))
    return ' '.join(f"{k}^{c[k]}" for k in sorted(c))
rows=[]
for line in open(sys.argv[1]):
    t=line.split(); p=int(t[1]); n=int(t[3]); E=[tuple(map(int,x.split('-'))) for x in t[7:]]
    rows.append((p,n,float(t[5]),E))
if __name__=='__main__':
    P=int(sys.argv[2])
    for p,n,m,E in rows:
        if p==P and p+3<=n<=3*p-2:
            ds,et=desc(E); print(f"p {p} n {n:3d} j={3*p-2-n:2d} deg[{fmt(ds)}] edges[{fmt(et,True)}]")
