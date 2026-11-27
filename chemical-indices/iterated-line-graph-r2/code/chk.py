import networkx as nx, random, subprocess
from fractions import Fraction
def r2(G):
    L2=nx.line_graph(nx.line_graph(G)); return int(nx.wiener_index(L2)), int(nx.wiener_index(G))
def par(G):
    # BFS parent array, 1-indexed, root 0
    order=list(nx.bfs_tree(G,0)); idx={v:i for i,v in enumerate(order)}
    T=nx.bfs_tree(G,0); p=[0]*len(order)
    for v in order[1:]: p[idx[v]]=idx[list(T.predecessors(v))[0]]+1
    return ' '.join(map(str,p))
random.seed(1); bad=0
for t in range(40):
    n=random.randint(5,16); G=nx.random_labeled_tree(n,seed=t) if hasattr(nx,'random_labeled_tree') else nx.random_tree(n,seed=t)
    a,b=r2(G); out=subprocess.run(['./r2','p'],input=par(G)+'\n',capture_output=True,text=True).stdout.split('\n')[-2]
    m=out.split(' min ')[1].split('=')[0]; x,y=map(int,m.split('/'))
    if (x,y)!=(a,b): bad+=1; print('MISMATCH',n,a,b,x,y)
print('random trees mismatches',bad)
# spider T_{7,7,7}
G=nx.Graph(); c=0; k=1
for leg in range(3):
    prev=0
    for i in range(7): G.add_edge(prev,k); prev=k; k+=1
a,b=r2(G); n=G.number_of_nodes(); pn=Fraction((n-3)*(n-2),n*(n+1))
print('T777 n',n,'R2',Fraction(a,b),float(Fraction(a,b)),'path',float(pn),'beats',Fraction(a,b)<pn)
