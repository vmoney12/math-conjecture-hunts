import networkx as nx, numpy as np, sys
def R(G):
    e=np.linalg.eigvalsh(nx.laplacian_matrix(G).toarray().astype(float)); return e[-1]/e[1]
def broom(n,t):
    L=n-t-1; G=nx.path_graph(L); c=L; G.add_edge(L-1,c)
    for i in range(t): G.add_edge(c,c+1+i)
    return G
mx={}
for line in open(sys.argv[1]):
    p=line.split(); n=int(p[0][2:]); mx[n]=(float(p[2].split('=')[1]),p[3])
for n in sorted(mx):
    t0=(n-3)//2 if n%2 else (n-4)//2
    vals={t:R(broom(n,t)) for t in range(1,n-2)}
    tb=max(vals,key=vals.get)
    G=nx.from_graph6_bytes(mx[n][1].encode()); degs=sorted((d for _,d in G.degree()),reverse=True)
    print(n,'max over trees %.10f'%mx[n][0],'| conj broom t=%d %.10f'%(t0,vals[t0]),'| best broom t=%d %.10f'%(tb,vals[tb]),
          '| max tree degs',degs[:4],'diam',nx.diameter(G), 'FAIL' if mx[n][0]>vals[t0]+1e-7 else '')
