# Conj 6(ii): mu2^2 >= 4 lam2 + 1.  Violation needs 0<lam2<2 and mu2<3 => d_2<=2 (Li-Pan mu2>=d2)
# => G = hub + pendant paths (lengths a) + cycles through hub (b non-hub vertices) + leaves.
import numpy as np, itertools
def build(paths, cycles, leaves):
    edges=[]; n=1
    for a in paths:
        prev=0
        for i in range(a): edges.append((prev,n)); prev=n; n+=1
    for b in cycles:
        prev=0; first=n
        for i in range(b): edges.append((prev,n)); prev=n; n+=1
        edges.append((prev,0))
    for i in range(leaves): edges.append((0,n)); n+=1
    A=np.zeros((n,n))
    for i,j in edges: A[i,j]=A[j,i]=1
    return A
best=(9,None)
lens=list(range(2,11))
for npaths in range(0,4):
  for paths in itertools.combinations_with_replacement(lens,npaths):
    for ncyc in range(0,3):
      for cycles in itertools.combinations_with_replacement(range(2,11),ncyc):
        for leaves in [0,1,2,3,5,8,13,20]:
          if npaths+ncyc==0: continue
          if npaths+ncyc+leaves<2 and ncyc==0: continue
          A=build(paths,cycles,leaves); L=np.diag(A.sum(1))-A
          a=np.sort(np.linalg.eigvalsh(A))[::-1]; l=np.sort(np.linalg.eigvalsh(L))[::-1]
          v=l[1]**2-4*a[1]-1
          if v<best[0]: best=(v,(paths,cycles,leaves,a[1],l[1]))
print(best)
