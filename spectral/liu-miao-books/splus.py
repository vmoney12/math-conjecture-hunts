import numpy as np, sys
m=int(sys.argv[1])
def Splus(m,s):
    t=(m-1)//s; n=s+t; A=np.zeros((n,n))
    for i in range(s):
        for j in range(s,n): A[i,j]=A[j,i]=1
    A[s,s+1]=A[s+1,s]=1; return np.linalg.eigvalsh(A)[-1]
for r in range(1,5):
    c=[(Splus(m,s),s) for s in range(1,r+1) if (m-1)%s==0 and (m-1)//s>=2]
    print(f"m={m} r={r} best S+: rho={max(c)[0]:.9f} s={max(c)[1]}")
