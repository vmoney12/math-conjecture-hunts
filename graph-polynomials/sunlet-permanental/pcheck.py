import itertools, networkx as nx, subprocess
# brute-force permanent check of per(xI-L) for the 6-vertex sunlet at x=0..3, against a C helper run
G=nx.from_graph6_bytes(b"E{O_"); n=6; A=nx.to_numpy_array(G,dtype=int); d=A.sum(1)
def per(M):
    return sum(eval('*'.join(str(M[i][s[i]]) for i in range(len(M)))) for s in itertools.permutations(range(len(M))))
for x in range(4):
    M=[[ (x-d[i]) if i==j else int(A[i][j]) for j in range(n)] for i in range(n)]  # xI-L = xI-D+A
    print("x",x,"per(xI-L) =",per(M))
