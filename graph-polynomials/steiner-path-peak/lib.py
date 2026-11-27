# Jana-Mahato-Sivasubramanian (arXiv 2407.03309) Conj 29/30: 2-Steiner distance matrix of P_n restricted to
# B=(e_1,f_1,e_2,...,f_{n-2},e_{n-1}), e_i={i,i+1}, f_j={j,j+2}. Entry = Steiner distance of the union = max-min on a path.
import sys, flint
def mat(n):
    B=[]
    for i in range(1,n):
        B.append((i,i+1))
        if i<=n-2: B.append((i,i+2))
    N=len(B); M=flint.fmpz_mat(N,N)
    for a in range(N):
        for b in range(N):
            s=B[a]+B[b]; M[a,b]=max(s)-min(s)
    return M,B
