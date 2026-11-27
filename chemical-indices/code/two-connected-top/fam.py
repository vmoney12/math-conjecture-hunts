# W of C_n plus two chords at cycle distance 2 (two triangles), versus the conjectured 5th, H_{n,1,3}, and the 3rd, H_{n,2,2}.
import networkx as nx, sys
def W(G): return int(nx.wiener_index(G))
def h13(n): return (n**3-2*n**2+11*n-18)//8 if n%2 else (n**3-2*n**2+12*n-16)//8
def h22(n): return (n**3-n**2-n+17)//8 if n%2 else (n**3-n**2-2*n+16)//8
for n in range(11,32):
    best=None
    for k in range(1,n//2+1):
        G=nx.cycle_graph(n); G.add_edge(0,2); G.add_edge(k,(k+2)%n)
        if G.number_of_edges()<n+2: continue
        w=W(G)
        if best is None or w>best[0]: best=(w,k)
    # sanity: formulas
    G=nx.cycle_graph(n); G.add_edge(0,3); assert W(G)==h13(n)
    print(n,'H22',h22(n),'H22-1',h22(n)-1,'H13',h13(n),'two triangles best',best, 'BETWEEN' if h13(n)<best[0]<h22(n)-1 else '')
