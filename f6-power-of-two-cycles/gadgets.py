import networkx as nx, itertools, json
def g6(s): return nx.from_graph6_bytes(s.encode())
gads = {}
# H15
H7e = ['va','ab','bw','cv','wd','ac','cu','ud','db']
G = nx.Graph()
for s in 'AB':
    for e in H7e: G.add_edge(e[0]+s, e[1]+s)
G.add_edges_from([('vA','vB'),('wA','z'),('z','wB')])
gads['H15'] = G
for name, s in [('H7', 'FCZTO'), ('G7', 'FCptO')]: gads[name] = g6(s)
info = {}
for name, G in gads.items():
    att = sorted([v for v in G if G.degree(v) == 2], key=str)
    cyc = sorted({len(c) for c in nx.simple_cycles(G)})
    ps = {}
    for a, b in itertools.combinations(att, 2):
        ps[f"{a}-{b}"] = sorted({len(p)-1 for p in nx.all_simple_paths(G, a, b)})
    info[name] = dict(n=G.number_of_nodes(), att=[str(a) for a in att], cycles=cyc, paths=ps)
    print(name, G.number_of_nodes(), "attachments", att, "cycles", cyc)
    for k, v in ps.items(): print("   ", k, v, "interval" if v == list(range(v[0], v[-1]+1)) else "NOT interval")
json.dump(info, open('gadgets.json','w'), indent=1)
