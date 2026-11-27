import sys, subprocess, numpy as np
def g6(s):
    n=ord(s[0])-63; bits=[]
    for ch in s[1:]:
        v=ord(ch)-63
        for k in range(5,-1,-1): bits.append((v>>k)&1)
    A=np.zeros((n,n)); p=0
    for j in range(1,n):
        for i in range(j):
            if bits[p]: A[i,j]=A[j,i]=1
            p+=1
    return A
def target(n,k):
    r=np.roots([1,-(n+3),3*n,-4*k]); return max(r.real)
n=int(sys.argv[1])
for k in range(1,(n-2)//2+1):
    m=n+k-1
    out=subprocess.run(['nauty-geng','-cfq',str(n),f'{m}:{m}'],capture_output=True,text=True).stdout.split()
    best=[];T=target(n,k)
    for s in out:
        A=g6(s); q=np.linalg.eigvalsh(np.diag(A.sum(1))+A)[-1]
        if q>T-1e-9: best.append((s,q, int(A.sum(1).max())))
    print(f"n={n} k={k} graphs={len(out)} q(G_n^k)={T:.6f} at_or_above={[(b[0],round(b[1],6),b[2]) for b in best]}")
