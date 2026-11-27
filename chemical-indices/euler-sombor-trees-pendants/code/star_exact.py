# Exact check: explicit trees on n=269 vertices with k=251 leaves.
import mpmath as mp, sys
mp.mp.dps=60
def eus_edges(edges):
    deg={}
    for a,b in edges: deg[a]=deg.get(a,0)+1; deg[b]=deg.get(b,0)+1
    tot=mp.mpf(0)
    for a,b in edges:
        x,y=deg[a],deg[b]; tot+=mp.sqrt(x*x+y*y+x*y)
    return tot,deg
def is_tree(edges,n):
    par=list(range(n))
    def find(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    for a,b in edges:
        ra,rb=find(a),find(b)
        if ra==rb: return False
        par[ra]=rb
    return len(edges)==n-1
nxt=[0]
def new(): nxt[0]+=1; return nxt[0]-1
# star-shaped: hub degree 17, no leaves; 13 carriers of degree 16 (15 leaves), 4 of degree 15 (14 leaves)
E=[]; hub=new()
for i in range(17):
    c=new(); E.append((hub,c)); L=15 if i<13 else 14
    for _ in range(L): E.append((c,new()))
n1=nxt[0]
v1,d1=eus_edges(E); k1=sum(1 for v in d1 if d1[v]==1)
print('star-type tree: n',n1,'leaves',k1,'tree',is_tree(E,n1),'EUS',mp.nstr(v1,30))
# balanced (formula) tree: 15 vertices of degree 16 forming a path core, 3 of degree 15 hung as internal leaves
nxt[0]=0; E2=[]; hi=[new() for _ in range(15)]
for i in range(14): E2.append((hi[i],hi[i+1]))
lo=[new() for _ in range(3)]
for j,l in enumerate(lo): E2.append((hi[j],l))
deg={}
for a,b in E2: deg[a]=deg.get(a,0)+1; deg[b]=deg.get(b,0)+1
for v in hi:
    for _ in range(16-deg[v]): E2.append((v,new()))
for v in lo:
    for _ in range(15-deg[v]): E2.append((v,new()))
n2=nxt[0]; v2,d2=eus_edges(E2); k2=sum(1 for v in d2 if d2[v]==1)
print('balanced tree: n',n2,'leaves',k2,'tree',is_tree(E2,n2),'EUS',mp.nstr(v2,30))
f=lambda a,b: mp.sqrt(a*a+b*b+a*b)
F=3*14*f(1,15)+(251-42)*f(1,16)+3*f(15,16)+14*f(16,16)
print('formula value',mp.nstr(F,30))
print('star minus balanced',mp.nstr(v1-v2,30))
open('/home/user/ci/eus/star_269.edges','w').write('\n'.join(f'{a} {b}' for a,b in E)+'\n')
