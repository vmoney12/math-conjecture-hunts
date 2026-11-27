import networkx as nx, sys
sys.argv=[sys.argv[0],'12','11']  # make exact.py's loop empty on import
sys.path.insert(0,'code')
from exact import conj, tri
for n in (12,13,20,30):
    open('results/conjectured_n%d.g6'%n,'w').write(nx.to_graph6_bytes(conj(n),header=False).decode())
    open('results/triangle_n%d.g6'%n,'w').write(nx.to_graph6_bytes(tri(n),header=False).decode())
