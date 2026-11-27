"""Independent check: for a planar cubic graph G, build its planar dual T (a triangulation), compute the chromatic
polynomial of T with chrompart14 (independent-set partitions), and compare P(T,q)/q with the flow polynomial F(G,q)
from flowpoly. Also print the real roots of F in (2.6, 3)."""
import sys, subprocess
import networkx as nx
import sympy as sp

q = sp.symbols('q')


def dual(G):
    ok, emb = nx.check_planarity(G)
    assert ok
    faces = []
    seen = set()
    for u, v in emb.edges():
        if (u, v) in seen:
            continue
        f = emb.traverse_face(u, v, mark_half_edges=seen)
        faces.append(f)
    # face index per directed half-edge
    fid = {}
    for i, f in enumerate(faces):
        for a, b in zip(f, f[1:] + f[:1]):
            fid[(a, b)] = i
    D = nx.MultiGraph()
    D.add_nodes_from(range(len(faces)))
    for u, v in G.edges():
        D.add_edge(fid[(u, v)], fid[(v, u)])
    return D, faces


for g in sys.argv[1:]:
    G = nx.from_graph6_bytes(g.encode())
    D, faces = dual(G)
    simple = nx.Graph(D)
    multi = D.number_of_edges() != simple.number_of_edges()
    loops = nx.number_of_selfloops(D)
    tri = all(len(f) == 3 for f in faces)
    h = nx.to_graph6_bytes(simple, header=False).decode().strip()
    out = subprocess.run(['/home/user/gp/src/chrompart14'], input=h + '\n', capture_output=True, text=True).stdout.split()
    m = int(out[0]); a = [int(x) for x in out[1:]]
    P = 0
    for k in range(1, m + 1):
        ff = 1
        for j in range(k):
            ff *= (q - j)
        P += a[k - 1] * ff
    P = sp.expand(P)
    fo = subprocess.run(['/home/user/gp/src/flowpoly', '2'], input=g + '\n', capture_output=True, text=True).stdout.splitlines()[0]
    c = [int(x) for x in fo.split('poly')[1].split()]
    F = sum(ci * q**i for i, ci in enumerate(c))
    same = sp.expand(P - q * F) == 0
    rr = sorted(sp.N(r, 15) for r in sp.Poly(F, q).real_roots() if 2.6 < sp.N(r) < 3)
    print(g, 'dual: vertices', D.number_of_nodes(), 'faces all quadrilateral-free?', 'multi', multi, 'loops', loops,
          'dual simple triangulation?', (not multi) and loops == 0, 'P(T)=qF(G):', same, 'roots of F in (2.6,3):', rr)
