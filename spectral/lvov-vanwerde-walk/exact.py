import random, sys
from sympy import Matrix
n=int(sys.argv[1]); S=int(sys.argv[2]); random.seed(int(sys.argv[3]))
cnt={2:[0,0],3:[0,0],5:[0,0]}
for s in range(S):
    X=[[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i,n):
            b=random.getrandbits(1); X[i][j]=X[j][i]=b
    w=[random.getrandbits(1) for _ in range(n)]; cols=[]
    for k in range(n):
        cols.append(w); w=[sum(X[i][j]*w[j] for j in range(n)) for i in range(n)]
    d=Matrix(n,n,lambda i,k: cols[k][i]).det()
    for p in cnt:
        if d%p: cnt[p][0]+=1
        if d%(p*p): cnt[p][1]+=1
for p in cnt: print("exact n=%d p=%d P(p!|det)=%.4f P(p^2!|det)=%.4f S=%d"%(n,p,cnt[p][0]/S,cnt[p][1]/S,S))
