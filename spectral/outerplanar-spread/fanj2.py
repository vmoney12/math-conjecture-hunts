import numpy as np
def spread(n,j):
    N=n-1; L=N-j
    A=np.zeros((n,n)); A[0,1:]=1; A[1:,0]=1
    for i in range(1,L): A[i,i+1]=A[i+1,i]=1
    e=np.linalg.eigvalsh(A); return e[-1]-e[0]
bad=[]
for n in range(6,121):
    vals=[(spread(n,j),j) for j in range(0,n-2)]
    b=max(vals)[1]
    if b!=(n-2)//3: bad.append((n,b,(n-2)//3))
print("n where best j differs from floor((n-2)/3):",bad)
