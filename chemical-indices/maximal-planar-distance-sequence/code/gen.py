# Triangulations (maximal planar graphs) on n+1 vertices from those on n: every triangulation has a vertex of degree
# 3, 4 or 5, and deleting it and retriangulating its link (always possible without a double edge) gives one on n
# vertices. So all are produced by the inverse moves E3 (vertex in a face), E4 (vertex replacing an edge), E5 (vertex
# replacing two consecutive edges at x). Output graph6 (not canonical); pipe through nauty-labelg and sort -u.
import sys, networkx as nx
def g6(G):
    return nx.to_graph6_bytes(G, header=False).decode().strip()
out = sys.stdout
for line in open(sys.argv[1]):
    G = nx.from_graph6_bytes(line.strip().encode()); n = G.number_of_nodes(); v = n
    ok, E = nx.check_planarity(G); assert ok
    faces = set()
    for a, b in E.edges():
        f = tuple(sorted(E.traverse_face(a, b))); assert len(f) == 3; faces.add(f)
    for (a, b, c) in faces:  # E3
        H = G.copy(); H.add_edges_from([(v, a), (v, b), (v, c)]); out.write(g6(H) + '\n')
    for a, c in G.edges():  # E4
        thirds = [x for x in set(G[a]) & set(G[c]) if tuple(sorted((a, c, x))) in faces]
        assert len(thirds) == 2
        H = G.copy(); H.remove_edge(a, c); H.add_edges_from([(v, a), (v, c), (v, thirds[0]), (v, thirds[1])]); out.write(g6(H) + '\n')
    for x in G.nodes():  # E5
        rot = list(E.neighbors_cw_order(x)); d = len(rot)
        if d < 4: continue
        for i in range(d):
            y1, y2, y3, y4 = rot[i], rot[(i + 1) % d], rot[(i + 2) % d], rot[(i + 3) % d]
            H = G.copy(); H.remove_edge(x, y2); H.remove_edge(x, y3)
            H.add_edges_from([(v, x), (v, y1), (v, y2), (v, y3), (v, y4)]); out.write(g6(H) + '\n')
