# Conj 4.4 check beyond exhaustive range: conjectured bag vs best bag and a radius-2 competitor, n = 5..30,
# plus the radius identity r(Bag(p,q)) = floor((q+1)/2) used in the exact argument, n <= 200.
import networkx as nx, numpy as np
def lam(G): return max(np.linalg.eigvalsh(nx.to_numpy_array(G)))
def bag(p,q):
    G=nx.complete_graph(p); G.remove_edge(0,1)
    nx.add_path(G,[0]+list(range(p,p+q-2))+[1]); return G
for n in range(5,31):
    p,q=n//2+2,-(-n//2); cb=bag(p,q); cv=lam(cb)*nx.radius(cb)
    best=max((lam(bag(a,n-a+2))*nx.radius(bag(a,n-a+2)),a) for a in range(3,n+1) if n-a+2>=2)
    print(n,'conjectured',(p,q),round(cv,6),'best bag p =',best[1],round(best[0],6),'FAIL' if best[0]>cv+1e-9 else '')
bad=[n for n in range(7,201) if (-(-n//2))%2==0 and not
     (nx.radius(bag(n//2+2,-(-n//2)))==nx.radius(bag(n//2+3,-(-n//2)-1))==(-(-n//2)+1)//2)]
print('radius identity failures, n <= 200:',bad)
