import sys, networkx as nx
for line in open(sys.argv[1]):
    w=line.split()
    if w[0]=='n': n=int(w[1]); continue
    if w[0]=='k':
        k=int(w[1]); ties=int(w[5]); gs=w[7:]
        T=nx.turan_graph(n,k)
        iso=[nx.is_isomorphic(nx.from_graph6_bytes(g.encode()),T) for g in gs]
        print(n,k,'ties',ties,'turan' if any(iso) and ties==1 else ('TIE-incl-turan' if any(iso) else 'NOT TURAN'), w[3])
