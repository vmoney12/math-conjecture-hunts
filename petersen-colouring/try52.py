from pcol import *
import pcol
conv = {'A': {'i1': ('a', 1), 'i2': ('a', 2), 'o1': ('c', 1), 'o2': ('c', 2)},
        'B': {'i1': ('a', 1), 'i2': ('c', 1), 'o1': ('a', 2), 'o2': ('c', 2)},
        'C': {'i1': ('a', 1), 'i2': ('c', 1), 'o1': ('c', 2), 'o2': ('a', 2)}}
base = pcol.W
for name, p in conv.items():
    def Wc(p=p):
        G, _ = base(); return G, dict(p)
    pcol.W = Wc
    for sw in (False, True):
        G = pcol.G52(sw)
        print(name, 'switch', sw, 'bridgeless', not nx.has_bridges(G), 'girth', nx.girth(G) if hasattr(nx,'girth') else '?', 'P-colourable', pcolourable(G), flush=True)
