#!/usr/bin/env python3
"""For each graph6 line (n <= 11), decide whether it has a Petersen minor.
With n = 10 a Petersen minor is a spanning Petersen subgraph; with n = 11 it is one after deleting a vertex
or contracting an edge. Prints graph6 and verdict."""
import sys, networkx as nx
from networkx.algorithms.isomorphism import GraphMatcher
P = nx.petersen_graph()
def has_p_sub(H):
    if H.number_of_nodes() != 10: return False
    return GraphMatcher(H, P).subgraph_is_monomorphic()
def has_p_minor(G):
    n = G.number_of_nodes()
    if n < 10: return False
    if n == 10: return has_p_sub(G)
    if n == 11:
        for v in list(G.nodes()):
            H = G.copy(); H.remove_node(v)
            if has_p_sub(H): return True
        for (u, v) in list(G.edges()):
            H = nx.contracted_nodes(G, u, v, self_loops=False); H = nx.Graph(H)
            if has_p_sub(H): return True
        return False
    raise ValueError('n > 11 not handled')
for line in sys.stdin:
    s = line.strip()
    if not s: continue
    G = nx.from_graph6_bytes(s.encode())
    print(s, G.number_of_nodes(), G.number_of_edges(), 'PETERSEN_MINOR' if has_p_minor(G) else 'NO_PETERSEN_MINOR', flush=True)
